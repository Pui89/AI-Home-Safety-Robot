"""Fail-closed metadata and acquisition contract for AI HOME vibration windows.

This module validates a caller-supplied sample window before feature extraction.
It does not acquire or calibrate sensors, infer mechanical faults, establish
ambient coverage, issue alarms, or authorize actuation.
"""
from __future__ import annotations

from datetime import datetime
import math

from pui89_home.vibration_features import extract_vibration_features

_REQUIRED = {
    "schema_version", "sensor_id", "mounting_location", "zone_id", "axis",
    "measurement_mode", "timestamp", "sample_rate_hz", "unit",
    "sensor_state", "calibration_state", "clipped", "evidence_ref", "samples",
}
_MODES = {"ROBOT_SELF", "AMBIENT_FIXED_NODE"}
_AXES = {"x", "y", "z"}
_UNITS = {"m/s^2", "g"}
_DENIED = {"sensor_hardware_verified": False, "fault_diagnosis_authority": False,
           "certified_alarm_authority": False, "actuation_authority": False}


def _finite(value):
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        return False
    try:
        return math.isfinite(float(value))
    except (OverflowError, TypeError, ValueError):
        return False


def _aware_time(value):
    if not isinstance(value, str) or not value.strip():
        return None
    try:
        parsed = datetime.fromisoformat(value.replace("Z", "+00:00"))
    except ValueError:
        return None
    if parsed.tzinfo is None or parsed.utcoffset() is None:
        return None
    return parsed


def _hold(reason):
    return {"state": "HOLD", "reasons": [reason], **_DENIED}


def analyze_vibration_record(record, *, now, maximum_age_seconds,
                             maximum_window_duration_seconds,
                             maximum_sample_count=65536):
    """Validate one typed vibration window and extract descriptive features.

    ROBOT_SELF and AMBIENT_FIXED_NODE are kept as separate measurement modes;
    callers must not merge their baselines. Freshness and maximum window
    duration are explicit caller policy inputs, not inferred thresholds.
    """
    if not isinstance(record, dict) or set(record) != _REQUIRED:
        return _hold("record_schema_invalid")
    text_fields = ("schema_version", "sensor_id", "mounting_location", "zone_id",
                  "axis", "measurement_mode", "timestamp", "unit",
                  "sensor_state", "calibration_state", "evidence_ref")
    if any(not isinstance(record[key], str) or not record[key].strip() for key in text_fields):
        return _hold("record_identity_or_metadata_missing")
    if record["schema_version"] != "pui89.ai-home.vibration-window.v1":
        return _hold("schema_version_unsupported")
    if record["axis"] not in _AXES or record["measurement_mode"] not in _MODES:
        return _hold("axis_or_measurement_mode_invalid")
    if record["unit"] not in _UNITS:
        return _hold("acceleration_unit_unsupported")
    if record["sensor_state"] != "HEALTHY":
        return _hold("sensor_not_healthy")
    if record["calibration_state"] != "CURRENT":
        return _hold("calibration_not_current")
    if not isinstance(record["clipped"], bool):
        return _hold("clipping_state_invalid")
    if record["clipped"]:
        return _hold("acquisition_clipping_detected")

    now_value = _aware_time(now)
    observed_at = _aware_time(record["timestamp"])
    if now_value is None or observed_at is None:
        return _hold("timestamp_or_reference_clock_not_timezone_aware")
    age = (now_value - observed_at).total_seconds()
    if age < 0:
        return _hold("observation_timestamp_in_future")
    if not _finite(maximum_age_seconds) or float(maximum_age_seconds) < 0:
        return _hold("maximum_age_limit_invalid")
    if age > float(maximum_age_seconds):
        return _hold("observation_stale")
    if (not _finite(maximum_window_duration_seconds)
            or float(maximum_window_duration_seconds) <= 0):
        return _hold("maximum_window_duration_invalid")
    if (isinstance(maximum_sample_count, bool) or not isinstance(maximum_sample_count, int)
            or maximum_sample_count < 8 or maximum_sample_count > 1_000_000):
        return _hold("maximum_sample_count_invalid")
    if not _finite(record["sample_rate_hz"]) or float(record["sample_rate_hz"]) <= 0:
        return _hold("sample_rate_invalid")
    samples = record["samples"]
    if not isinstance(samples, (list, tuple)):
        return _hold("sample_window_invalid")
    if len(samples) < 8 or len(samples) > maximum_sample_count:
        return _hold("sample_count_outside_configured_bounds")
    if len(samples) & (len(samples) - 1):
        return _hold("sample_count_must_be_power_of_two")
    if any(not _finite(value) for value in samples):
        return _hold("sample_value_invalid_or_nonfinite")
    duration = (len(samples) - 1) / float(record["sample_rate_hz"])
    if not math.isfinite(duration) or duration > float(maximum_window_duration_seconds):
        return _hold("sample_window_duration_exceeds_configured_limit")

    features = extract_vibration_features(
        samples,
        sample_rate_hz=record["sample_rate_hz"],
        calibration_state=record["calibration_state"],
        evidence_ref=record["evidence_ref"],
    )
    feature_values = features.get("features") if isinstance(features, dict) else None
    expected_features = {"rms_ac", "peak_abs_ac", "crest_factor", "kurtosis"}
    if (not isinstance(features, dict)
            or features.get("state") != "FEATURES_EXTRACTED_NOT_DIAGNOSIS"
            or not isinstance(feature_values, dict)
            or set(feature_values) != expected_features
            or any(not _finite(value) for value in feature_values.values())
            or any(feature_values[key] < 0 for key in ("rms_ac", "peak_abs_ac", "crest_factor"))):
        return _hold("feature_extraction_not_valid")
    return {
        "state": "VIBRATION_RECORD_ACCEPTED_FOR_SOFTWARE_ANALYSIS",
        "schema_version": record["schema_version"],
        "sensor_id": record["sensor_id"],
        "mounting_location": record["mounting_location"],
        "zone_id": record["zone_id"],
        "axis": record["axis"],
        "measurement_mode": record["measurement_mode"],
        "timestamp": record["timestamp"],
        "sample_age_seconds": age,
        "sample_rate_hz": float(record["sample_rate_hz"]),
        "sample_count": len(samples),
        "window_duration_seconds": duration,
        "unit": record["unit"],
        "features": feature_values,
        "evidence_ref": record["evidence_ref"],
        "evidence_class": "CALLER_SUPPLIED_CALIBRATED_SAMPLE_WINDOW_ONLY",
        "reasons": [
            "measurement_mode_is_not_interchangeable_with_other_modes",
            "no_sensor_acquisition_calibration_or_mounting_validation",
            "features_are_not_fault_diagnosis_or_safety_alarm",
        ],
        **_DENIED,
    }
