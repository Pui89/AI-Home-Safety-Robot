"""Time-aligned, fail-closed environmental snapshot aggregation for AI HOME.

This module combines caller-supplied scalar sensor contracts into a bounded
snapshot. It does not acquire sensors, authenticate provenance, diagnose
hazards, issue alarms, or authorize actuation.
"""
from __future__ import annotations

from datetime import datetime
import math

from pui89_home.environmental_sensor_contracts import (
    assess_internal_condensation_risk,
    validate_environmental_observation,
)

_SUPPORTED = {
    "temperature_c",
    "relative_humidity_pct",
    "water_presence",
    "internal_water_presence",
    "ambient_light_lux",
    "sound_level_dba",
    "air_quality_proxy_index",
}
_DENIED = {
    "sensor_hardware_verified": False,
    "diagnostic_authority": False,
    "certified_alarm_authority": False,
    "actuation_authority": False,
}


def _time(value):
    if not isinstance(value, str) or not value.strip():
        return None
    try:
        parsed = datetime.fromisoformat(value.replace("Z", "+00:00"))
    except ValueError:
        return None
    return parsed if parsed.tzinfo is not None and parsed.utcoffset() is not None else None


def _finite(value):
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        return False
    try:
        return math.isfinite(float(value))
    except (OverflowError, TypeError, ValueError):
        return False


def _hold(reason):
    return {"state": "HOLD", "reasons": [reason], **_DENIED}


def build_environmental_snapshot(
    readings,
    *,
    zone_id,
    now,
    maximum_age_seconds,
    maximum_time_skew_seconds,
    required_kinds,
    condensation_risk_margin_limit_c=None,
):
    """Aggregate one zone's fresh observations within a caller-set time window.

    Each reading is exactly {"zone_id": str, "observation": validated scalar
    observation}. One reading per kind is accepted; duplicates are rejected
    rather than silently selecting a preferred sensor.
    """
    if not isinstance(zone_id, str) or not zone_id.strip():
        return _hold("zone_id_invalid")
    now_value = _time(now)
    if now_value is None:
        return _hold("now_must_be_timezone_aware")
    if not _finite(maximum_age_seconds) or not _finite(maximum_time_skew_seconds):
        return _hold("snapshot_time_limit_invalid")
    age_limit = float(maximum_age_seconds)
    skew_limit = float(maximum_time_skew_seconds)
    if age_limit < 0 or skew_limit < 0:
        return _hold("snapshot_time_limit_out_of_range")
    if not isinstance(required_kinds, (list, tuple)) or not required_kinds:
        return _hold("required_kinds_missing")
    if (any(not isinstance(kind, str) or kind not in _SUPPORTED for kind in required_kinds)
            or len(set(required_kinds)) != len(required_kinds)):
        return _hold("required_kinds_invalid_or_duplicated")
    if not isinstance(readings, (list, tuple)) or not readings or len(readings) > len(_SUPPORTED):
        return _hold("readings_missing_or_exceed_supported_kind_count")

    accepted = {}
    timestamps = []
    for index, entry in enumerate(readings):
        if not isinstance(entry, dict) or set(entry) != {"zone_id", "observation"}:
            return _hold(f"reading_{index}_envelope_invalid")
        if entry["zone_id"] != zone_id:
            return _hold(f"reading_{index}_zone_mismatch")
        observation = entry["observation"]
        if not isinstance(observation, dict):
            return _hold(f"reading_{index}_observation_invalid")
        kind = observation.get("kind")
        if not isinstance(kind, str) or kind not in _SUPPORTED:
            return _hold(f"reading_{index}_kind_unsupported")
        if kind in accepted:
            return _hold(f"duplicate_kind:{kind}")
        validation = validate_environmental_observation(observation, kind)
        if validation["state"] == "HOLD":
            return _hold(f"reading_{index}_contract_rejected")
        observed_at = _time(observation["observed_at"])
        if observed_at is None or observed_at > now_value:
            return _hold(f"reading_{index}_timestamp_invalid_or_future")
        age = (now_value - observed_at).total_seconds()
        if age < 0 or age > age_limit:
            return _hold(f"reading_{index}_stale")
        accepted[kind] = {
            "value": validation.get("value"),
            "unit": validation.get("unit"),
            "state": validation["state"],
            "sensor_id": validation["sensor_id"],
            "observed_at": observation["observed_at"],
            "evidence_ref": validation["evidence_ref"],
        }
        timestamps.append(observed_at)

    missing = sorted(set(required_kinds) - set(accepted))
    if missing:
        return {
            "state": "HOLD",
            "reasons": ["required_environmental_channels_missing"],
            "missing_required_kinds": missing,
            **_DENIED,
        }
    skew = (max(timestamps) - min(timestamps)).total_seconds()
    if skew > skew_limit:
        return _hold("environmental_readings_outside_time_alignment_window")

    condensation = None
    if "temperature_c" in accepted and "relative_humidity_pct" in accepted:
        if condensation_risk_margin_limit_c is None:
            condensation = {
                "state": "NOT_EVALUATED",
                "reason": "caller_must_supply_condensation_margin_limit",
            }
        else:
            refs = sorted({
                accepted["temperature_c"]["evidence_ref"],
                accepted["relative_humidity_pct"]["evidence_ref"],
            })
            condensation = assess_internal_condensation_risk(
                accepted["temperature_c"]["value"],
                accepted["relative_humidity_pct"]["value"],
                risk_margin_limit_c=condensation_risk_margin_limit_c,
                evidence_ref=";".join(refs),
            )
            if condensation["state"] == "HOLD":
                return _hold("condensation_assessment_rejected")

    return {
        "state": "ENVIRONMENTAL_SNAPSHOT_READY_FOR_SOFTWARE_ANALYSIS",
        "zone_id": zone_id,
        "observed_kinds": sorted(accepted),
        "missing_optional_kinds": sorted(_SUPPORTED - set(accepted)),
        "readings": accepted,
        "sample_count": len(accepted),
        "time_span_seconds": skew,
        "oldest_reading_age_seconds": max((now_value - t).total_seconds() for t in timestamps),
        "evidence_refs": sorted(item["evidence_ref"] for item in accepted.values()),
        "condensation_assessment": condensation,
        "reasons": [
            "time_aligned_caller_supplied_observations_only",
            "no_sensor_acquisition_or_authenticated_provenance",
            "not_a_safety_alarm_or_diagnostic",
        ],
        **_DENIED,
    }
