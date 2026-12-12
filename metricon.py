"""Offline fictional observations only; no network adapters."""
import argparse
import json
from datetime import datetime, timedelta, timezone
from pathlib import Path

COHORTS = ("gaming_creative_challenges", "science_technology_education", "animation_independent_storytelling")
METRICS = {"channel": ("views", "subscribers", "videos"), "video": ("views", "likes")}

def utc(value):
    if not isinstance(value, str) or not value.endswith("Z"):
        raise ValueError("expected UTC timestamp ending Z")
    return datetime.fromisoformat(value[:-1] + "+00:00")

def fixture():
    rows = []
    start = datetime(2026, 1, 1, tzinfo=timezone.utc)
    for day in range(4):
        for i, cohort in enumerate(COHORTS):
            for j in range(3):
                channel = f"fiction-channel-{i}-{j}"
                stamp = (start + timedelta(days=day)).isoformat().replace("+00:00", "Z")
                rows.append(dict(kind="channel", id=channel, cohort=cohort, observed_at=stamp,
                    counts=dict(views=10000*(j+1)+day*(100+i*400+j*60), subscribers=None if j==2 else 1000+j*500+day*(i+1)*10, videos=20+j+day)))
                rows.append(dict(kind="video", id=f"fiction-video-{i}-{j}", channel_id=channel, cohort=cohort, observed_at=stamp,
                    counts=dict(views=500+j*200+day*(50+i*80+j*10), likes=30+day*5)))
    return dict(schema_version=1, mode="fictional_fixture", observations=rows)

def validate(doc):
    if doc.get("schema_version") != 1 or doc.get("mode") != "fictional_fixture":
        raise ValueError("only fictional fixture schema v1 is accepted")
    rows = doc.get("observations")
    if not isinstance(rows,list) or not rows:
        raise ValueError("observations must be nonempty")
    seen, entities = set(), {}
    for r in rows:
        kind, ident, cohort = r.get("kind"), r.get("id"), r.get("cohort")
        if kind not in METRICS or not isinstance(ident,str) or not ident.startswith(f"fiction-{kind}-") or cohort not in COHORTS:
            raise ValueError("invalid fictional entity")
        ts = utc(r.get("observed_at"))
        key = (kind, ident, ts)
        if key in seen: raise ValueError("duplicate observation")
        seen.add(key)
        parent = r.get("channel_id") if kind == "video" else None
        identity = (cohort,parent)
        if (kind,ident) in entities and entities[kind,ident] != identity:
            raise ValueError("entity identity changed")
        entities[kind,ident] = identity
        counts = r.get("counts")
        if not isinstance(counts,dict) or set(counts)!=set(METRICS[kind]):
            raise ValueError("missing or unexpected metric; use null for missing values")
        if any(v is not None and (type(v) is not int or v<0) for v in counts.values()):
            raise ValueError("counts must be nonnegative integers or null")
    for (kind,ident),(cohort,parent) in entities.items():
        if kind=="video" and entities.get(("channel",parent)) != (cohort,None):
            raise ValueError("unknown or mismatched parent")
    if sum(k=="channel" for k,_ in entities)>60 or sum(k=="video" for k,_ in entities)>300:
        raise ValueError("pilot entity limit exceeded")
    return rows

def analyze(doc, as_of, stale_hours=36):
    rows = validate(doc)
    now = utc(as_of)
    if type(stale_hours) is not int or stale_hours<=0: raise ValueError("invalid staleness threshold")
    groups = {}
    for row in rows:
        ts = utc(row["observed_at"])
        if ts > now: continue
        groups.setdefault((row["kind"],row["id"]),[]).append((ts,row))
    result = []
    for (kind,ident), history in sorted(groups.items()):
        history.sort(key=lambda x:x[0])
        t, latest = history[-1]
        stale = (now-t).total_seconds() > stale_hours*3600
        previous = history[-2] if len(history)>1 else None
        metrics = {}
        for metric,value in latest["counts"].items():
            prior = previous[1]["counts"][metric] if previous else None
            hours = (t-previous[0]).total_seconds()/3600 if previous else None
            delta = value-prior if value is not None and prior is not None else None
            status = ("stale" if stale else "missing" if value is None or (previous and prior is None) else "no_baseline" if not previous else "decrease" if delta<0 else "ok")
            metrics[metric] = dict(value=value, previous=prior, elapsed_hours=hours, delta=delta, status=status,
                per_day=delta*24/hours if status=="ok" else None,
                percent=delta*100/prior if status=="ok" and prior>0 else None)
        result.append(dict(kind=kind,id=ident,cohort=latest["cohort"],observed_at=latest["observed_at"],previous_at=previous[1]["observed_at"] if previous else None,stale=stale,metrics=metrics))
    cohorts=[]
    for cohort in COHORTS:
        members=[r for r in result if r["kind"]=="channel" and r["cohort"]==cohort]
        eligible=[r["metrics"]["views"]["per_day"] for r in members if r["metrics"]["views"]["status"]=="ok"]
        cohorts.append(dict(cohort=cohort,observed_channels=len(members),eligible_channels=len(eligible),
            mean_channel_view_delta_per_day=sum(eligible)/len(eligible) if eligible else None))
    return dict(schema_version=1,mode="fictional_fixture",as_of=as_of,stale_hours=stale_hours,entities=result,cohorts=cohorts,
        caveat="Fictional sample; views are not unique people. No platform-wide inference.")

def main():
    p=argparse.ArgumentParser(description=__doc__)
    sub=p.add_subparsers(dest="command",required=True)
    sub.add_parser("fixture")
    v=sub.add_parser("validate");v.add_argument("input",type=Path)
    a=sub.add_parser("analyze");a.add_argument("input",type=Path);a.add_argument("--as-of",required=True);a.add_argument("--stale-hours",type=int,default=36)
    args=p.parse_args()
    try:
        if args.command=="fixture": out=fixture()
        else:
            doc=json.loads(args.input.read_text())
            out={"valid":True,"observations":len(validate(doc))} if args.command=="validate" else analyze(doc,args.as_of,args.stale_hours)
        print(json.dumps(out,indent=2,sort_keys=True,allow_nan=False))
    except (ValueError,TypeError,KeyError,AttributeError,OSError) as exc:
        p.exit(2,f"error: {exc}\n")

if __name__=="__main__": main()
