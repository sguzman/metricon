"""Offline editorial planning for fictional channels. No network or publishing."""
import argparse
import hashlib
import json
import math
import statistics
from datetime import timedelta
from pathlib import Path

from metricon import COHORTS, fixture, utc, validate

SUB_BOUNDS = (1_000, 10_000, 100_000, 1_000_000, 10_000_000)
VIEW_BOUNDS = (100_000, 1_000_000, 10_000_000, 100_000_000, 1_000_000_000)
COOLDOWN_DAYS = 7


def tier(value, bounds):
    if value is None:
        return None
    if type(value) is not int or value < 0:
        raise ValueError("expected nonnegative integer or null")
    return sum(value >= b for b in bounds)


def milestone_events(values, bounds):
    """Confirm upward milestones on two successive known observations.
    Start at the first known level. Missing values break confirmation.
    """
    baseline = pending = None
    events = []
    for date, value in values:
        level = tier(value, bounds)
        if level is None:
            pending = None
        elif baseline is None:
            baseline = level
        elif level <= baseline:
            pending = None
        elif pending is None:
            pending = level
        else:
            confirmed = min(level, pending)
            if confirmed > baseline:
                events.append(dict(date=date, from_level=baseline, to_level=confirmed))
                baseline = confirmed
            pending = level if level > baseline else None
    return events


def fixture_catalog(doc):
    """Editorial relevance is manually supplied fictional metadata, never inferred."""
    channels = sorted({r["id"]: r["cohort"] for r in validate(doc)
                       if r["kind"] == "channel"}.items())
    return {ident: dict(cohort=cohort, relevance=1 + i % 5)
            for i, (ident, cohort) in enumerate(channels)}


def snapshot(doc, as_of):
    end = utc(as_of)
    histories = {}
    for r in validate(doc):
        if r["kind"] == "channel" and utc(r["observed_at"]) <= end:
            histories.setdefault(r["id"], []).append(r)
    result = {}
    for ident, rows in histories.items():
        rows.sort(key=lambda r: utc(r["observed_at"]))
        last = rows[-1]
        current = utc(last["observed_at"])
        fresh = current == end
        previous = rows[-2] if len(rows) > 1 else None
        comparable = (fresh and previous is not None
                      and current - utc(previous["observed_at"]) == timedelta(days=1))
        a = previous["counts"]["views"] if previous else None
        b = last["counts"]["views"]
        delta = b-a if comparable and a is not None and b is not None and b >= a else None
        result[ident] = dict(cohort=last["cohort"], fresh=fresh,
                             subscribers=last["counts"]["subscribers"] if fresh else None,
                             lifetime_views=b if fresh else None, daily_views=delta,
                             history=[(r["observed_at"], r["counts"]["subscribers"]) for r in rows])
    return result


def boards(channels, metric, cohort=None, subscriber_tier=None):
    if metric not in ("subscribers", "lifetime_views", "daily_views"):
        raise ValueError("unknown leaderboard metric")
    eligible = [(ident, row[metric]) for ident, row in channels.items()
                if row["fresh"] and row[metric] is not None
                and (cohort is None or row["cohort"] == cohort)
                and (subscriber_tier is None or tier(row["subscribers"], SUB_BOUNDS) == subscriber_tier)]
    eligible.sort(key=lambda item: (-item[1], item[0]))
    result = []
    rank = 0
    previous = None
    for i, (ident, value) in enumerate(eligible, 1):
        if value != previous:
            rank = i
        result.append(dict(channel=ident, value=value, rank=rank))
        previous = value
    return result


def compare_communities(channels):
    result = []
    for cohort in COHORTS:
        rows = [r for r in channels.values() if r["cohort"] == cohort and r["fresh"]]
        values = [r["daily_views"] for r in rows if r["daily_views"] is not None]
        result.append(dict(cohort=cohort, observed=len(rows), eligible=len(values),
                           median_daily_views=statistics.median(values) if values else None))
    return result


def rotate(catalog, channels, last_featured, as_of, per_community=1):
    """Deterministic weighted sampling without replacement for editorial candidates.
    The caller records a feature only after it is actually used.
    """
    if type(per_community) is not int or per_community < 1:
        raise ValueError("positive slot count required")
    now = utc(as_of)
    day = now.date().isoformat()
    picks = {}
    for cohort in COHORTS:
        pool = []
        for ident, meta in catalog.items():
            row = channels.get(ident)
            if not row or not row["fresh"] or row["cohort"] != cohort or meta["cohort"] != cohort:
                continue
            relevance = meta["relevance"]
            if type(relevance) is not int or not 1 <= relevance <= 5:
                raise ValueError("relevance must be 1–5")
            last = last_featured.get(ident)
            age = (now - utc(last)).total_seconds() / 86400 if last else None
            if age is not None and age < 0:
                raise ValueError("future feature date")
            if age is not None and age < COOLDOWN_DAYS:
                continue
            weight = relevance * (3 if age is None else 1 + min(age, 30)/30)
            bits = hashlib.sha256(f"{day}|{cohort}|{ident}".encode()).digest()
            u = (int.from_bytes(bits[:8], "big") + 1) / (2**64 + 1)
            pool.append((-math.log(u)/weight, ident))
        picks[cohort] = [ident for _, ident in sorted(pool)[:per_community]]
    return picks


def report(doc, as_of, last_featured=None):
    channels = snapshot(doc, as_of)
    catalog = fixture_catalog(doc)
    return dict(mode="fictional_fixture", as_of=as_of, publication_enabled=False,
                rotation_candidates=rotate(catalog, channels, last_featured or {}, as_of),
                communities=compare_communities(channels),
                leaderboards={c: {m: boards(channels, m, c)
                                  for m in ("subscribers", "lifetime_views", "daily_views")}
                              for c in COHORTS},
                subscriber_levels={i: dict(level=tier(r["subscribers"], SUB_BOUNDS),
                    milestones=milestone_events(r["history"], SUB_BOUNDS))
                    for i, r in channels.items()},
                lifetime_view_tiers={i: tier(r["lifetime_views"], VIEW_BOUNDS)
                                     for i, r in channels.items()})


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--as-of", default="2026-01-04T00:00:00Z")
    parser.add_argument("--ledger", type=Path)
    args = parser.parse_args()
    ledger = json.loads(args.ledger.read_text()) if args.ledger else {}
    print(json.dumps(report(fixture(), args.as_of, ledger), indent=2, sort_keys=True))
