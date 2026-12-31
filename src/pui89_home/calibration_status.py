"""Calibration due-date and measured-drift contract checks.

All limits and dates are supplied by controlled calibration records. No
sensor-specific tolerance, interval, or calibration authority is invented.
"""
from __future__ import annotations
from datetime import datetime
import math

def _time(value):
    if not isinstance(value,str) or not value: return None
    try: d=datetime.fromisoformat(value.replace("Z","+00:00"))
    except ValueError: return None
    return d if d.tzinfo is not None and d.utcoffset() is not None else None

def _finite_number(value):
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        return False
    try:
        return math.isfinite(float(value))
    except (OverflowError, TypeError, ValueError):
        return False

def evaluate_calibration_record(record, *, observed_at):
    required={"sensor_id","calibrated_at","due_at","certificate_ref","provider","status"}
    if not isinstance(record,dict) or set(record)!=required:
        return {"state":"HOLD","reasons":["calibration_record_schema_invalid"],"measurement_authority":False}
    now=_time(observed_at); calibrated=_time(record["calibrated_at"]); due=_time(record["due_at"])
    if now is None or calibrated is None or due is None:
        return {"state":"HOLD","reasons":["calibration_timestamp_invalid_or_timezone_missing"],"measurement_authority":False}
    if not all(isinstance(record[k],str) and record[k].strip() for k in ("sensor_id","certificate_ref","provider","status")):
        return {"state":"HOLD","reasons":["calibration_identity_or_certificate_missing"],"measurement_authority":False}
    if calibrated>now or due<calibrated:
        return {"state":"HOLD","reasons":["calibration_date_order_invalid"],"measurement_authority":False}
    if record["status"]!="VERIFIED":
        return {"state":"HOLD","reasons":["calibration_certificate_not_verified"],"measurement_authority":False}
    if now>=due:
        return {"state":"CALIBRATION_DUE","reasons":["calibration_due_or_expired"],"measurement_authority":False}
    return {"state":"CALIBRATION_CURRENT","sensor_id":record["sensor_id"],
            "due_at":record["due_at"],"certificate_ref":record["certificate_ref"],
            "reasons":["recorded_certificate_and_due_date_current_only"],
            "measurement_authority":False}

def compare_calibration_sample(*, measured_value, reference_value, tolerance, unit):
    values=(measured_value,reference_value,tolerance)
    if any(isinstance(x,bool) or not isinstance(x,(int,float)) or not _finite_number(x) for x in values):
        return {"state":"HOLD","reasons":["measurement_or_tolerance_invalid"],"measurement_authority":False}
    if tolerance<0 or not isinstance(unit,str) or not unit.strip():
        return {"state":"HOLD","reasons":["tolerance_or_unit_invalid"],"measurement_authority":False}
    error=abs(float(measured_value)-float(reference_value))
    if not _finite_number(error):
        return {"state":"HOLD","reasons":["computed_measurement_error_out_of_numeric_range"],"measurement_authority":False}
    state="OUT_OF_TOLERANCE" if error>tolerance else "WITHIN_CONFIGURED_TOLERANCE"
    return {"state":state,"absolute_error":error,"tolerance":float(tolerance),
            "unit":unit,"reasons":["compared_against_caller_supplied_reference_and_tolerance"],
            "measurement_authority":False}
