"""Evidence-linked editorial drafts for fictional fixtures only."""
import argparse
import hashlib
import json
from datetime import timedelta
from pathlib import Path

from metricon import COHORTS, analyze, utc

LABELS = {
    COHORTS[0]: "Creative gaming",
    COHORTS[1]: "Science and technology",
    COHORTS[2]: "Independent animation",
}
SERIES = ("pulse", "breakout", "atlas")
THRESHOLDS = dict(min_cohort_members=3, pulse_gap=200, pulse_ratio=1.5,
                  breakout_delta=150, breakout_percent=15, atlas_spread=100)

def canonical(doc):
    return json.dumps(doc, sort_keys=True, separators=(",", ":"), allow_nan=False)

def digest(doc):
    return hashlib.sha256(canonical(doc).encode()).hexdigest()

def generate(observations, report, series):
    if series not in SERIES:
        raise ValueError("unknown series")
    # A supplied report is not trusted: reproduce it from the exact source.
    expected = analyze(observations, report["as_of"], report["stale_hours"])
    if canonical(expected) != canonical(report):
        raise ValueError("analysis does not match observations")
    end = utc(report["as_of"])
    start = end - timedelta(days=1)
    manifest = dict(schema_version=1, mode="fictional_fixture", series=series,
                    as_of=report["as_of"], observations_sha256=digest(observations),
                    analysis_sha256=digest(report), status="skip", reason=None,
                    human_review_required=True, publication_enabled=False,
                    title=None, segments=[], evidence=[])

    def skip(reason):
        manifest["reason"] = reason
        return manifest

    def eligible(row):
        metric = row["metrics"]["views"]
        return (metric["status"] == "ok" and not row["stale"]
                and row["previous_at"] is not None
                and utc(row["observed_at"]) == end
                and utc(row["previous_at"]) == start
                and metric["elapsed_hours"] == 24)

    indexed = list(enumerate(report["entities"]))
    groups = {c: [(i,r) for i,r in indexed if r["kind"]=="channel" and r["cohort"]==c]
              for c in COHORTS}

    def cohort_ready(c):
        # Include known fictional entities even if first seen after as_of.
        known = {r["id"] for r in observations["observations"]
                 if r["kind"]=="channel" and r["cohort"]==c
                 and utc(r["observed_at"])<=end}
        members = groups[c]
        return (len(members)>=THRESHOLDS["min_cohort_members"]
                and {r["id"] for _,r in members}==known
                and all(eligible(r) for _,r in members))

    def evidence(i, r):
        eid = "e-" + r["id"]
        if not any(e["id"]==eid for e in manifest["evidence"]):
            m = r["metrics"]["views"]
            manifest["evidence"].append(dict(id=eid, entity_id=r["id"],
                pointer=f"/entities/{i}/metrics/views", previous_at=r["previous_at"],
                observed_at=r["observed_at"], previous=m["previous"], value=m["value"],
                delta=m["delta"], percent=m["percent"], unit="views"))
        return eid

    def segment(role, narration, refs=(), visual="text"):
        manifest["segments"].append(dict(role=role, narration=narration,
            evidence_ids=list(refs), visual=visual))

    def open_story(title):
        manifest.update(status="draft", title=title, reason=None)
        segment("disclosure", "This is a fictional Metricon demonstration, not a report about actual YouTube creators.", visual="disclosure")

    def close_story():
        segment("limitations", "These are changes in reported view counts, not unique viewers or audience size. The fictional watchlist is not representative of YouTube. No forecast or causal claim is made.", visual="source_card")
        return manifest

    if series=="pulse":
        if not all(cohort_ready(c) for c in COHORTS):
            return skip("incomplete common-window cohort evidence")
        means = {c:sum(r["metrics"]["views"]["delta"] for _,r in groups[c])/len(groups[c]) for c in COHORTS}
        order = sorted(COHORTS,key=lambda c:(-means[c],c))
        high,low=order[0],order[-1]
        if (means[high]-means[low]<THRESHOLDS["pulse_gap"]
                or means[low]<=0 or means[high]/means[low]<THRESHOLDS["pulse_ratio"]):
            return skip("cohort contrast below materiality threshold")
        open_story("The Pulse: three communities, different activity levels")
        segment("lead", "Which of our three fictional watchlists recorded the most view-count growth in the same day?", visual="title")
        for c in order:
            refs=[evidence(i,r) for i,r in groups[c]]
            segment("cohort", f"{LABELS[c]} recorded an average increase of {means[c]:,.0f} views per channel across {len(refs)} fictional channels in the 24-hour window.",refs,"cohort_bar")
        refs=[e["id"] for e in manifest["evidence"]]
        segment("context",f"The difference between the highest and lowest watchlist averages is {means[high]-means[low]:,.0f} views per channel. This is a comparison of selected channels, not a ranking of entire communities.",refs,"comparison")
        return close_story()

    if series=="breakout":
        candidates=[(i,r) for i,r in indexed if r["kind"]=="video" and eligible(r)
                    and r["metrics"]["views"]["delta"]>=THRESHOLDS["breakout_delta"]
                    and r["metrics"]["views"]["percent"] is not None
                    and r["metrics"]["views"]["percent"]>=THRESHOLDS["breakout_percent"]]
        if not candidates:
            return skip("no video meets both growth thresholds")
        i,r=sorted(candidates,key=lambda ir:(-ir[1]["metrics"]["views"]["percent"],-ir[1]["metrics"]["views"]["delta"],ir[1]["id"]))[0]
        m=r["metrics"]["views"]; ref=evidence(i,r)
        open_story("Breakout Watch: a fictional video crosses the growth screen")
        segment("lead","A small fictional video caught our attention. Here is the arithmetic behind the selection.",visual="title")
        segment("story",f"{r['id']} moved from {m['previous']:,} to {m['value']:,} views in 24 hours, an increase of {m['delta']:,} or {m['percent']:.1f} percent.",[ref],"before_after")
        segment("context","Absolute change and percentage change tell different stories. A modest number of new views can produce a large percentage when the starting count is small. Crossing our screen does not establish unusual growth relative to this video's own history.",[ref],"baseline")
        return close_story()

    c=COHORTS[2]
    if not cohort_ready(c):
        return skip("incomplete animation watchlist evidence")
    ordered=sorted(groups[c],key=lambda ir:(ir[1]["metrics"]["views"]["delta"],ir[1]["id"]))
    lo,hi=ordered[0][1]["metrics"]["views"]["delta"],ordered[-1][1]["metrics"]["views"]["delta"]
    if hi-lo<THRESHOLDS["atlas_spread"]:
        return skip("within-cohort spread below materiality threshold")
    open_story("Cultural Atlas: inside the fictional animation watchlist")
    segment("lead","A community average can conceal how individual channels differ. Today we look inside the fictional animation watchlist.",visual="title")
    refs=[evidence(i,r) for i,r in ordered]
    segment("distribution",f"Across {len(ordered)} fictional animation channels, daily view-count increases ranged from {lo:,} to {hi:,}, a spread of {hi-lo:,} views.",refs,"range")
    for i,r in ordered:
        segment("member",f"{r['id']} recorded {r['metrics']['views']['delta']:,} additional views.",[evidence(i,r)],"member_bar")
    segment("context","This is a small manually selected watchlist. A range describes variation in this group; it does not explain creative styles, recommendation behavior or the wider animation scene.",refs,"coverage")
    return close_story()

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("observations",type=Path)
    p.add_argument("analysis",type=Path)
    p.add_argument("--series",choices=SERIES,required=True)
    a=p.parse_args()
    try:
        result=generate(json.loads(a.observations.read_text()),json.loads(a.analysis.read_text()),a.series)
        print(json.dumps(result,indent=2,sort_keys=True,allow_nan=False))
    except (ValueError,TypeError,KeyError,AttributeError,OSError) as exc:
        p.exit(2,f"error: {exc}\n")

if __name__=="__main__":
    main()
