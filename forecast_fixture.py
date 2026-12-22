"""Evaluate one-step forecasts on Metricon's built-in fictional observations."""
import json
from metricon import fixture, validate
from forecast import compare, interval_backtest


def evaluate():
    groups={}
    for row in validate(fixture()):
        key=(row["kind"],row["id"])
        groups.setdefault(key,[]).append(row)
    results=[]
    for (kind,ident),rows in sorted(groups.items()):
        rows.sort(key=lambda r:r["observed_at"])
        # Built-in fixture has one observation per UTC day. Reject gaps rather
        # than treating irregular intervals as equally spaced.
        from metricon import utc
        times=[utc(r["observed_at"]) for r in rows]
        if any((b-a).total_seconds()!=86400 for a,b in zip(times,times[1:])):
            raise ValueError("forecast fixture must have daily observations")
        for metric in sorted(rows[0]["counts"]):
            values=[r["counts"][metric] for r in rows]
            scores=compare(values,window=2)
            bands=interval_backtest(values,"last",window=2,minimum=2)
            results.append(dict(kind=kind,id=ident,metric=metric,scores=scores,
                                interval_targets=len(bands),
                                interval_covered=sum(r["covered"] for r in bands)))
    return dict(mode="fictional_fixture",window=2,entities=len(groups),results=results)


if __name__=="__main__":
    print(json.dumps(evaluate(),indent=2,sort_keys=True))
