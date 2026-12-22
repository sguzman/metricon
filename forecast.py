"""Offline, one-step forecasts of fictional count levels. No network or live data."""
import math


def validate_series(values):
    if not isinstance(values, (list, tuple)):
        raise ValueError("expected a sequence")
    if any(v is not None and (type(v) not in (int, float) or not math.isfinite(v) or v < 0)
           for v in values):
        raise ValueError("expected nonnegative finite counts or missing values")


def predict(history, method="last", window=3):
    """Forecast the next equally spaced observation using only past values."""
    validate_series(history)
    if method not in ("last", "mean", "trend") or type(window) is not int or window < 2:
        raise ValueError("invalid method or window")
    tail=list(history[-window:])
    if not tail or tail[-1] is None:
        return None
    if method == "last":
        return float(tail[-1])
    # Missing samples break continuity. Never bridge a gap with invented data.
    if len(tail) < window or any(v is None for v in tail):
        return None
    mean=sum(tail)/window
    if method == "mean":
        return mean
    xmean=(window-1)/2
    slope=sum((i-xmean)*(v-mean) for i,v in enumerate(tail))/sum((i-xmean)**2 for i in range(window))
    return max(0.0, mean+slope*(window-xmean))


def backtest(values, method="last", window=3):
    """Walk forward one step; missing targets and unavailable forecasts are skipped."""
    validate_series(values)
    predict([], method, window)  # validate parameters even for an empty series
    rows=[]
    for i in range(1,len(values)):
        estimate=predict(values[:i],method,window)
        if estimate is not None and values[i] is not None:
            rows.append(dict(index=i, forecast=estimate, actual=values[i],
                             error=values[i]-estimate))
    return rows


def interval(history, method="last", window=3, coverage=.8, minimum=5):
    """Empirical symmetric interval calibrated on past rolling absolute errors.
    Coverage is nominal; it must be checked on held-out observations.
    """
    if not 0 < coverage < 1 or type(minimum) is not int or minimum < 1:
        raise ValueError("invalid interval settings")
    point=predict(history,method,window)
    errors=sorted(abs(r["error"]) for r in backtest(history,method,window))
    if point is None or len(errors)<minimum:
        return None
    radius=errors[min(len(errors)-1,math.ceil(coverage*len(errors))-1)]
    return dict(point=point, lower=max(0.,point-radius), upper=point+radius,
                calibration_n=len(errors), nominal_coverage=coverage)


def compare(values, window=3):
    """Compare methods on identical eligible target indices."""
    results={m:{r["index"]:r for r in backtest(values,m,window)} for m in ("last","mean","trend")}
    common=sorted(set.intersection(*(set(r) for r in results.values())))
    return {m:dict(n=len(common),mae=(sum(abs(rows[i]["error"]) for i in common)/len(common)
                                    if common else None)) for m,rows in results.items()}


def interval_backtest(values, method="last", window=3, coverage=.8, minimum=5):
    """Evaluate intervals on unseen targets, calibrating at each origin."""
    validate_series(values)
    interval([],method,window,coverage,minimum)  # validate settings
    rows=[]
    for i in range(1,len(values)):
        band=interval(values[:i],method,window,coverage,minimum)
        if band is not None and values[i] is not None:
            rows.append(dict(index=i, covered=band["lower"] <= values[i] <= band["upper"],
                             width=band["upper"]-band["lower"]))
    return rows
