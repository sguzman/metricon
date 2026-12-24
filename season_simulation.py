"""Simulate fictional editorial coverage over a six-week season."""
import argparse
import json
from datetime import timedelta

from metricon import COHORTS, utc
from programming import fixture_catalog, rotate, season_fixture, snapshot


def season(days=42):
    if type(days) is not int or not 2 <= days <= 365:
        raise ValueError("days must be between 2 and 365")
    source = season_fixture()
    first = [r for r in source["observations"] if r["observed_at"] == "2026-01-01T00:00:00Z"]
    start = utc("2026-01-01T00:00:00Z")
    rows = []
    for day in range(days):
        stamp = (start + timedelta(days=day)).isoformat().replace("+00:00", "Z")
        for i, row in enumerate(first):
            counts = row["counts"]
            subs = counts["subscribers"]
            if subs is not None:
                subs = subs + day * max(1, subs * (1 + i % 4) // 1000)
                if day == 23 and i % 9 == 0:
                    subs = subs * 9 // 10
            views = counts["views"] + day * max(1, counts["views"] * (1 + i % 3) // 100)
            if day == 24 and i % 11 == 0:
                views = max(0, views - counts["views"] // 2)
            rows.append(dict(kind="channel", id=row["id"], cohort=row["cohort"],
                             observed_at=stamp, counts=dict(subscribers=subs, views=views,
                                                            videos=counts["videos"] + day // 3)))
    return dict(schema_version=1, mode="fictional_fixture", observations=rows)


def simulate(days=42):
    doc = season(days)
    catalog = fixture_catalog(doc)
    start = utc("2026-01-01T00:00:00Z")
    last, history, violations = {}, [], []
    counts = {ident: 0 for ident in catalog}
    for day in range(days):
        stamp = (start + timedelta(days=day)).isoformat().replace("+00:00", "Z")
        picks = rotate(catalog, snapshot(doc, stamp), last, stamp, feature_counts=counts)
        chosen = [ident for group in picks.values() for ident in group]
        for ident in chosen:
            if ident in last and (utc(stamp) - utc(last[ident])).days < 7:
                violations.append(dict(channel=ident, date=stamp))
            last[ident] = stamp
            counts[ident] += 1
        history.append(dict(date=stamp, candidates=picks))
    communities = {}
    for cohort in COHORTS:
        members = [ident for ident, meta in catalog.items() if meta["cohort"] == cohort]
        communities[cohort] = dict(channels=len(members),
            featured=sum(counts[i] > 0 for i in members),
            min_features=min(counts[i] for i in members),
            max_features=max(counts[i] for i in members))
    return dict(mode="fictional_fixture", days=days, publication_enabled=False,
                assumption="Every candidate is used; real editorial decisions may differ.",
                communities=communities, cooldown_violations=violations,
                feature_counts=counts, history=history)


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--days", type=int, default=42)
    args = p.parse_args()
    print(json.dumps(simulate(args.days), indent=2, sort_keys=True))
