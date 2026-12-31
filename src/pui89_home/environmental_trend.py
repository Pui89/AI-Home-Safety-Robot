"""Time-series trend analysis for supplied environmental sensor observations."""
from __future__ import annotations
from datetime import datetime
import math

def _finite_number(value):
    if isinstance(value,bool) or not isinstance(value,(int,float)): return False
    try: return math.isfinite(float(value))
    except (OverflowError,TypeError,ValueError): return False

def _time(value):
    if not isinstance(value,str) or not value: return None
    try: d=datetime.fromisoformat(value.replace("Z","+00:00"))
    except ValueError: return None
    return d if d.tzinfo is not None and d.utcoffset() is not None else None

def evaluate_environmental_trend(observations, *, metric, unit, zone_id,
                                 minimum_samples, minimum_duration_seconds,
                                 maximum_gap_seconds, maximum_absolute_slope_per_hour,
                                 minimum_quality):
    """Calculate least-squares slope; only compares against supplied limits."""
    denied={"diagnostic_authority":False,"certified_alarm_authority":False}
    if not all(isinstance(x,str) and x.strip() for x in (metric,unit,zone_id)):
        return {"state":"HOLD","reasons":["metric_unit_or_zone_invalid"],**denied}
    if isinstance(minimum_samples,bool) or not isinstance(minimum_samples,int) or minimum_samples<3:
        return {"state":"HOLD","reasons":["minimum_sample_count_invalid"],**denied}
    limits=(minimum_duration_seconds,maximum_gap_seconds,maximum_absolute_slope_per_hour,minimum_quality)
    if any(not _finite_number(v) for v in limits):
        return {"state":"HOLD","reasons":["trend_limit_invalid"],**denied}
    duration,gap,limit,quality=map(float,limits)
    if duration<=0 or gap<=0 or limit<0 or not 0<=quality<=1:
        return {"state":"HOLD","reasons":["trend_limit_out_of_range"],**denied}
    if not isinstance(observations,(list,tuple)) or len(observations)<minimum_samples:
        return {"state":"HOLD","reasons":["insufficient_observations"],**denied}
    points=[]
    for item in observations:
        if not isinstance(item,dict) or set(item)!={"timestamp","metric","unit","zone_id","value","quality","evidence_ref"}:
            return {"state":"HOLD","reasons":["observation_schema_invalid"],**denied}
        t=_time(item["timestamp"]); value=item["value"]; q=item["quality"]
        if (t is None or item["metric"]!=metric or item["unit"]!=unit or item["zone_id"]!=zone_id
            or not _finite_number(value)
            or not _finite_number(q)
            or not 0<=q<=1 or q<quality or not isinstance(item["evidence_ref"],str) or not item["evidence_ref"].strip()):
            return {"state":"HOLD","reasons":["observation_invalid_or_low_quality"],**denied}
        points.append((t,float(value),item["evidence_ref"]))
    points.sort(key=lambda x:x[0])
    if any(points[i][0]>=points[i+1][0] for i in range(len(points)-1)):
        return {"state":"HOLD","reasons":["duplicate_or_non_monotonic_timestamps"],**denied}
    gaps=[(points[i+1][0]-points[i][0]).total_seconds() for i in range(len(points)-1)]
    duration_actual=(points[-1][0]-points[0][0]).total_seconds()
    if duration_actual<duration or max(gaps)>gap:
        return {"state":"HOLD","reasons":["observation_window_or_gap_insufficient"],**denied}
    x=[(p[0]-points[0][0]).total_seconds()/3600 for p in points]
    y=[p[1] for p in points]
    try:
        xmean=math.fsum(x)/len(x); ymean=math.fsum(y)/len(y)
        x_terms=[(v-xmean)**2 for v in x]
        numerator_terms=[(x[i]-xmean)*(y[i]-ymean) for i in range(len(x))]
        denominator=math.fsum(x_terms)
        numerator=math.fsum(numerator_terms)
        slope=numerator/denominator if denominator>0 else float("nan")
    except (OverflowError, ValueError, ZeroDivisionError):
        return {"state":"HOLD","reasons":["trend_computation_out_of_numeric_range"],**denied}
    if not all(_finite_number(v) for v in (xmean,ymean,denominator,numerator,slope)) or not all(_finite_number(v) for v in x_terms+numerator_terms):
        return {"state":"HOLD","reasons":["trend_computation_out_of_numeric_range"],**denied}
    if denominator<=0: return {"state":"HOLD","reasons":["trend_time_variance_zero"],**denied}
    state="TREND_LIMIT_EXCEEDED" if abs(slope)>limit else "WITHIN_CONFIGURED_TREND_LIMIT"
    return {"state":state,"metric":metric,"unit":unit,"zone_id":zone_id,
            "slope_per_hour":slope,"configured_absolute_limit_per_hour":limit,
            "sample_count":len(points),"duration_seconds":duration_actual,
            "evidence_refs":[p[2] for p in points],
            "reasons":["synthetic_or_supplied_observation_trend_only_not_a_safety_alarm"],**denied}
