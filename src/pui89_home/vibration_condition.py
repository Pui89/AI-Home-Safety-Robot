"""Evidence-bounded comparison of vibration features to supplied baselines."""
import math

_FEATURES={"rms_ac","peak_abs_ac","crest_factor","kurtosis"}
_SUBSYSTEMS={"motor_gearbox","wheel_bearing_fastener"}

def _finite_number(value):
    if isinstance(value,bool) or not isinstance(value,(int,float)): return False
    try: return math.isfinite(float(value))
    except (OverflowError,TypeError,ValueError): return False

def compare_condition_features(*, subsystem, sensor_id, baseline_id, current_id,
                               baseline, current, tolerances, unit,
                               calibration_state):
    """Compare caller-supplied windows; deviation is not a fault diagnosis."""
    denied={"fault_diagnosis_authority":False,"actuation_authority":False}
    if subsystem not in _SUBSYSTEMS or not all(isinstance(v,str) and v.strip()
       for v in (sensor_id,baseline_id,current_id,unit)):
        return {"state":"HOLD","reasons":["subsystem_or_identity_invalid"],**denied}
    if calibration_state!="CURRENT":
        return {"state":"HOLD","reasons":["sensor_calibration_not_current"],**denied}
    if any(not isinstance(x,dict) or set(x)!=_FEATURES for x in (baseline,current,tolerances)):
        return {"state":"HOLD","reasons":["feature_schema_mismatch"],**denied}
    for name in _FEATURES:
        values=(baseline[name],current[name],tolerances[name])
        if any(not _finite_number(v) for v in values):
            return {"state":"HOLD","reasons":[f"invalid_feature:{name}"],**denied}
        if tolerances[name]<0:
            return {"state":"HOLD","reasons":[f"negative_tolerance:{name}"],**denied}
    deviations={name:abs(float(current[name])-float(baseline[name])) for name in sorted(_FEATURES)}
    exceeded=sorted(name for name in _FEATURES if deviations[name]>tolerances[name])
    return {"state":"DEVIATION_REQUIRES_HUMAN_REVIEW" if exceeded else "WITHIN_CONFIGURED_BASELINE_BAND",
            "subsystem":subsystem,"sensor_id":sensor_id,"baseline_id":baseline_id,
            "current_id":current_id,"unit":unit,"deviations":deviations,
            "exceeded_features":exceeded,"evidence_class":"SUPPLIED_FEATURE_COMPARISON_ONLY",
            "diagnostic":"NO_FAULT_DIAGNOSIS_OR_ANOMALY_CERTIFICATION",
            "reasons":["caller_supplied_baseline_and_tolerances_only"],**denied}
