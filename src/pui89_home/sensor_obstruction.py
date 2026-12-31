"""Sensor obstruction/contamination state classifier using supplied telemetry only."""
import math

def _finite_number(value):
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        return False
    try:
        return math.isfinite(float(value))
    except (OverflowError, TypeError, ValueError):
        return False

def evaluate_sensor_obstruction(*, sensor_id, self_test_ok, obstruction_detected,
                                contamination_detected, signal_quality,
                                minimum_signal_quality):
    """Classify sensor-provided health indicators; no sensor is physically polled."""
    denied={"sensor_recovery_authority":False,"actuation_authority":False}
    if not isinstance(sensor_id,str) or not sensor_id.strip():
        return {"state":"HOLD","reasons":["sensor_identity_missing"],**denied}
    flags=(self_test_ok,obstruction_detected,contamination_detected)
    if any(not isinstance(v,bool) for v in flags):
        return {"state":"HOLD","reasons":["sensor_health_flag_unknown_or_invalid"],**denied}
    nums=(signal_quality,minimum_signal_quality)
    if any(isinstance(v,bool) or not isinstance(v,(int,float)) or not _finite_number(v) or not 0<=v<=1 for v in nums):
        return {"state":"HOLD","reasons":["signal_quality_or_configured_limit_invalid"],**denied}
    if not self_test_ok:
        state="SENSOR_FAULT"; reasons=["sensor_self_test_failed"]
    elif obstruction_detected:
        state="OBSTRUCTED"; reasons=["sensor_reported_obstruction"]
    elif contamination_detected:
        state="CONTAMINATION_SERVICE_REQUIRED"; reasons=["sensor_reported_contamination"]
    elif signal_quality<minimum_signal_quality:
        state="SIGNAL_QUALITY_LOW"; reasons=["signal_quality_below_configured_limit"]
    else:
        state="NO_OBSTRUCTION_INDICATED"; reasons=["supplied_health_flags_within_configured_limits_only"]
    return {"state":state,"sensor_id":sensor_id,"signal_quality":float(signal_quality),
            "minimum_signal_quality":float(minimum_signal_quality),"reasons":reasons,**denied}
