"""Offline editorial planning for fictional channels. No network or publishing."""
import argparse
import hashlib
import html
import json
import math
import statistics
from datetime import datetime, timedelta, timezone
from pathlib import Path

from metricon import COHORTS, fixture, utc, validate

# Subscriber levels and view bands are independent editorial measures.
SUB_BOUNDS = (100, 250, 500, 1_000, 2_500, 5_000, 10_000, 25_000, 50_000,
              100_000, 250_000, 500_000, 1_000_000, 2_500_000, 5_000_000,
              10_000_000, 25_000_000, 50_000_000, 100_000_000)
VIEW_BOUNDS = (1_000, 10_000, 100_000, 1_000_000, 10_000_000, 100_000_000,
               1_000_000_000, 10_000_000_000)
COOLDOWN_DAYS = 7


def season_fixture():
    """A synthetic 60-channel season for exercising the full watchlist size."""
    rows = []
    start = datetime(2026, 1, 1, tzinfo=timezone.utc)
    for day in range(4):
        stamp = (start + timedelta(days=day)).isoformat().replace("+00:00", "Z")
        for c, cohort in enumerate(COHORTS):
            for n in range(20):
                base = SUB_BOUNDS[n] * 95 // 100 if n < len(SUB_BOUNDS) else 120_000_000
                subs = None if n == 19 else base + day * max(1, base * 3 // 100)
                view_base = 10 ** (2 + (n * 7 + c) % 9)
                views = view_base + day * max(1, view_base // 100)
                rows.append(dict(kind="channel", id=f"fiction-channel-{c}-{n}",
                                 cohort=cohort, observed_at=stamp,
                                 counts=dict(subscribers=subs, views=views, videos=10+n+day)))
    return dict(schema_version=1, mode="fictional_fixture", observations=rows)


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


def rotate(catalog, channels, last_featured, as_of, per_community=1, feature_counts=None):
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
            count = (feature_counts or {}).get(ident, 0 if age is None else 1)
            if type(count) is not int or count < 0 or (count == 0) != (age is None):
                raise ValueError("feature count and last-featured timestamp disagree")
            pool.append((count, -math.log(u)/weight, ident))
        picks[cohort] = [ident for _, _, ident in sorted(pool)[:per_community]]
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
                lifetime_view_bands={i: tier(r["lifetime_views"], VIEW_BOUNDS)
                                     for i, r in channels.items()},
                channel_counts={i: dict(subscribers=r["subscribers"], lifetime_views=r["lifetime_views"])
                                for i, r in channels.items()})


def html_preview(result):
    """A self-contained, accessible review page for the fictional report."""
    def esc(value):
        return html.escape(str(value), quote=True)

    labels = ("Gaming and creative challenges", "Science, technology and education",
              "Animation and independent storytelling")
    parts = ['<!doctype html><html lang="en"><meta charset="utf-8">',
             '<meta name="viewport" content="width=device-width,initial-scale=1">',
             '<title>Metricon fictional programming</title>',
             '<style>body{background:#101826;color:#f5f3eb;font:16px system-ui;'
             'max-width:900px;margin:auto;padding:24px}section{background:#1b2838;'
             'padding:18px;margin:16px 0;border-radius:10px}h2{color:#43d9cf}'
             'table{border-collapse:collapse;width:100%}td,th{text-align:left;'
             'padding:6px;border-bottom:1px solid #425266}small{color:#a6b4c7}</style>',
             '<h1>Community programming</h1><p>FICTIONAL DATA · ' + esc(result["as_of"]) + '</p>',
             '<p>Selected watchlists only. Counts do not represent unique viewers.</p>']
    for label, comparison in zip(labels, result["communities"]):
        cohort = comparison["cohort"]
        parts.append('<section><h2>' + esc(label) + '</h2><p>' +
                     esc(comparison["eligible"]) + ' eligible of ' +
                     esc(comparison["observed"]) + ' observed channels · median daily views added ' +
                     esc(comparison["median_daily_views"]) + '</p><p>Rotation candidate: ' +
                     esc(", ".join(result["rotation_candidates"][cohort]) or "No eligible slot") + '</p>')
        for metric, title in (("subscribers", "Subscribers"), ("lifetime_views", "Lifetime views"),
                              ("daily_views", "24-hour view growth")):
            parts.append('<h3>' + title + '</h3><table><thead><tr><th>Rank</th>'
                         '<th>Fictional channel</th><th>Count</th></tr></thead><tbody>')
            for row in result["leaderboards"][cohort][metric][:5]:
                parts.append('<tr><td>' + esc(row["rank"]) + '</td><td>' +
                             esc(row["channel"]) + '</td><td>' + esc(f'{row["value"]:,}') + '</td></tr>')
            parts.append('</tbody></table>')
        parts.append('</section>')
    parts.append('<section><h2>Confirmed subscriber milestones</h2><ul>')
    for ident, level in result["subscriber_levels"].items():
        for event in level["milestones"]:
            parts.append('<li>' + esc(ident) + ' · level ' + esc(event["from_level"]) +
                         ' → ' + esc(event["to_level"]) + ' · ' + esc(event["date"]) + '</li>')
    parts.append('</ul></section><section><h2>Independent channel measures</h2>'
                 '<table><thead><tr><th>Channel</th><th>Subscribers</th><th>Subscriber level</th>'
                 '<th>Lifetime views</th><th>View band</th></tr></thead><tbody>')
    for ident, counts in result["channel_counts"].items():
        def display(value):
            return "Unknown" if value is None else f"{value:,}"
        parts.append('<tr><td>' + esc(ident) + '</td><td>' + esc(display(counts["subscribers"])) +
                     '</td><td>' + esc(display(result["subscriber_levels"][ident]["level"])) +
                     '</td><td>' + esc(display(counts["lifetime_views"])) +
                     '</td><td>' + esc(display(result["lifetime_view_bands"][ident])) + '</td></tr>')
    parts.append('</tbody></table></section></html>')
    return "".join(parts)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--as-of", default="2026-01-04T00:00:00Z")
    parser.add_argument("--ledger", type=Path)
    parser.add_argument("--season", action="store_true", help="use the 60-channel fictional season")
    parser.add_argument("--html", action="store_true", help="print a standalone review page")
    args = parser.parse_args()
    ledger = json.loads(args.ledger.read_text()) if args.ledger else {}
    result = report(season_fixture() if args.season else fixture(), args.as_of, ledger)
    print(html_preview(result) if args.html else json.dumps(result, indent=2, sort_keys=True))
