"""Fail-closed contracts for supplied environmental sensor observations.

These functions validate software inputs only. They do not acquire sensors,
establish calibration, prove placement/coverage, or create alarm authority.
"""
from __future__ import annotations

from datetime import datetime
import math

_RANGES = {
    "temperature_c": (-40.0, 125.0, "degC"),
    "relative_humidity_pct": (0.0, 100.0, "%RH"),
    "ambient_light_lux": (0.0, 200000.0, "lux"),
    "sound_level_dba": (0.0, 140.0, "dBA"),
    "air_quality_proxy_index": (0.0, 500.0, "index"),
}
_DENIED = {
    "sensor_hardware_verified": False,
    "alarm_authority": False,
    "actuation_authority": False,
}


def _aware_timestamp(value):
    if not isinstance(value, str) or not value.strip():
        return False
    try:
        parsed = datetime.fromisoformat(value.replace("Z", "+00:00"))
    except ValueError:
        return False
    return parsed.tzinfo is not None and parsed.utcoffset() is not None


def _finite_number(value):
    """Return False for non-numeric, non-finite, or unrepresentably large values."""
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        return False
    try:
        return math.isfinite(float(value))
    except (OverflowError, TypeError, ValueError):
        return False


def validate_environmental_observation(observation, expected_kind):
    """Validate one evidence-linked, calibrated, quality-good scalar observation."""
    if expected_kind not in {*_RANGES, "water_presence", "internal_water_presence"}:
        return {"state": "HOLD", "reasons": ["unsupported_observation_kind"], **_DENIED}
    required = {
        "sensor_id", "kind", "value", "unit", "observed_at",
        "quality", "calibration_state", "evidence_ref",
    }
    if not isinstance(observation, dict) or set(observation) != required:
        return {"state": "HOLD", "reasons": ["observation_schema_invalid"], **_DENIED}
    if observation["kind"] != expected_kind:
        return {"state": "HOLD", "reasons": ["observation_kind_mismatch"], **_DENIED}
    if any(not isinstance(observation[k], str) or not observation[k].strip()
           for k in ("sensor_id", "unit", "quality", "calibration_state", "evidence_ref")):
        return {"state": "HOLD", "reasons": ["identity_quality_calibration_or_evidence_missing"], **_DENIED}
    if not _aware_timestamp(observation["observed_at"]):
        return {"state": "HOLD", "reasons": ["timestamp_missing_or_timezone_naive"], **_DENIED}
    if observation["quality"] != "GOOD" or observation["calibration_state"] != "CURRENT":
        return {"state": "HOLD", "reasons": ["observation_quality_or_calibration_not_current"], **_DENIED}
    if expected_kind in {"water_presence", "internal_water_presence"}:
        if observation["unit"] != "boolean" or not isinstance(observation["value"], bool):
            return {"state": "HOLD", "reasons": ["water_presence_must_be_boolean"], **_DENIED}
        state = ("WATER_PRESENCE_REPORTED" if observation["value"]
                 else "NO_WATER_PRESENCE_REPORTED")
    else:
        low, high, unit = _RANGES[expected_kind]
        value = observation["value"]
        if not _finite_number(value):
            return {"state": "HOLD", "reasons": ["measurement_not_finite_numeric"], **_DENIED}
        if observation["unit"] != unit:
            return {"state": "HOLD", "reasons": ["measurement_unit_mismatch"], **_DENIED}
        if not low <= value <= high:
            return {"state": "HOLD", "reasons": ["measurement_outside_declared_input_range"], **_DENIED}
        state = "OBSERVATION_ACCEPTED_FOR_SOFTWARE_ANALYSIS"
        if expected_kind == "air_quality_proxy_index":
            state = "AIR_QUALITY_PROXY_ACCEPTED_NOT_GAS_SAFETY"
    return {
        "state": state,
        "sensor_id": observation["sensor_id"],
        "kind": expected_kind,
        "value": observation["value"],
        "unit": observation["unit"],
        "observed_at": observation["observed_at"],
        "evidence_ref": observation["evidence_ref"],
        "reasons": ["supplied_observation_only_no_sensor_or_coverage_verification"],
        **_DENIED,
    }


def assess_internal_condensation_risk(temperature_c, relative_humidity_pct,
                                      *, risk_margin_limit_c, evidence_ref):
    """Calculate dew-point margin from supplied values; threshold is caller-controlled."""
    values = (temperature_c, relative_humidity_pct, risk_margin_limit_c)
    if any(not _finite_number(value) for value in values):
        return {"state": "HOLD", "reasons": ["temperature_humidity_or_limit_invalid"], **_DENIED}
    if not -40.0 <= temperature_c <= 125.0 or not 0.0 < relative_humidity_pct <= 100.0:
        return {"state": "HOLD", "reasons": ["temperature_or_humidity_out_of_range"], **_DENIED}
    if risk_margin_limit_c < 0 or not isinstance(evidence_ref, str) or not evidence_ref.strip():
        return {"state": "HOLD", "reasons": ["risk_limit_or_evidence_invalid"], **_DENIED}
    # Magnus approximation; result is analytical only, not an enclosure rating.
    a, b = 17.62, 243.12
    gamma = math.log(relative_humidity_pct / 100.0) + a * temperature_c / (b + temperature_c)
    dew_point = b * gamma / (a - gamma)
    margin = temperature_c - dew_point
    return {
        "state": "CONDENSATION_RISK_CANDIDATE" if margin <= risk_margin_limit_c
                 else "CONDENSATION_MARGIN_ABOVE_CONFIGURED_LIMIT",
        "dew_point_c": round(dew_point, 4),
        "temperature_dew_point_margin_c": round(margin, 4),
        "configured_risk_margin_limit_c": float(risk_margin_limit_c),
        "evidence_ref": evidence_ref,
        "reasons": ["calculation_from_supplied_values_only_no_internal_sensor_or_chamber_validation"],
        **_DENIED,
    }


def evaluate_microphone_privacy_policy(*, local_manual_enable, physical_mute_released,
                                       independent_hardware_inhibit_tested, evidence_ref):
    """Report policy readiness only; never enable or authorize an audio capture path."""
    supplied = (local_manual_enable, physical_mute_released, independent_hardware_inhibit_tested)
    if any(not isinstance(v, bool) for v in supplied):
        return {"state": "HOLD", "reasons": ["privacy_control_state_unknown_or_invalid"],
                "audio_capture_authority": False, "hardware_privacy_verified": False}
    if not isinstance(evidence_ref, str) or not evidence_ref.strip():
        return {"state": "HOLD", "reasons": ["privacy_evidence_missing"],
                "audio_capture_authority": False, "hardware_privacy_verified": False}
    if not all(supplied):
        return {"state": "AUDIO_CAPTURE_DENIED",
                "reasons": ["local_enable_or_independent_hardware_privacy_precondition_not_met"],
                "audio_capture_authority": False, "hardware_privacy_verified": False}
    return {"state": "POLICY_READY_FOR_INDEPENDENT_HARDWARE_REVIEW",
            "reasons": ["supplied_boolean_states_are_not_hardware_test_evidence"],
            "audio_capture_authority": False, "hardware_privacy_verified": False,
            "evidence_ref": evidence_ref}
