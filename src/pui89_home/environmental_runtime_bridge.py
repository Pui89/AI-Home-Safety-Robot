"""Bridge validated environmental snapshots into the local observation runtime.

Quality scores are explicit caller inputs; categorical GOOD is never silently
converted into a numeric confidence. This module is software-only and cannot
authenticate a sensor, prove calibration, diagnose a hazard, alarm, or actuate.
"""
from __future__ import annotations

import math

from pui89_home.local_observation_runtime import Observation, assess_observation


_DENIED = {
    "sensor_hardware_verified": False,
    "diagnostic_authority": False,
    "certified_alarm_authority": False,
    "actuation_authority": False,
}


def _finite(value):
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        return False
    try:
        return math.isfinite(float(value))
    except (OverflowError, TypeError, ValueError):
        return False


def assess_snapshot_for_local_runtime(
    snapshot,
    *,
    quality_scores,
    sensor_states,
    now,
    maximum_age_seconds,
    independence_groups=None,
    minimum_quality=0.5,
):
    """Convert an accepted snapshot to runtime Observations and assess each one.

    quality_scores must explicitly map every observed kind to a numeric [0, 1]
    score supplied by the caller. The sensor contract's categorical GOOD flag
    is not interpreted as a confidence score.
    """
    if not isinstance(snapshot, dict) or snapshot.get("state") != (
        "ENVIRONMENTAL_SNAPSHOT_READY_FOR_SOFTWARE_ANALYSIS"
    ):
        return {
            "state": "HOLD",
            "reasons": ["snapshot_not_ready_for_software_analysis"],
            "observations": [],
            "assessments": [],
            **_DENIED,
        }
    if snapshot.get("sensor_hardware_verified") is not False:
        return {
            "state": "HOLD",
            "reasons": ["snapshot_hardware_boundary_invalid"],
            "observations": [],
            "assessments": [],
            **_DENIED,
        }
    readings = snapshot.get("readings")
    if not isinstance(readings, dict) or not readings:
        return {
            "state": "HOLD",
            "reasons": ["snapshot_readings_missing"],
            "observations": [],
            "assessments": [],
            **_DENIED,
        }
    if not isinstance(quality_scores, dict) or set(quality_scores) != set(readings):
        return {
            "state": "HOLD",
            "reasons": ["explicit_quality_scores_missing_or_scope_mismatch"],
            "observations": [],
            "assessments": [],
            **_DENIED,
        }
    if not isinstance(sensor_states, dict) or set(sensor_states) != set(readings):
        return {
            "state": "HOLD",
            "reasons": ["explicit_sensor_health_states_missing_or_scope_mismatch"],
            "observations": [],
            "assessments": [],
            **_DENIED,
        }
    if any(state != "HEALTHY" for state in sensor_states.values()):
        return {
            "state": "HOLD",
            "reasons": ["one_or_more_sensor_health_states_not_healthy"],
            "observations": [],
            "assessments": [],
            **_DENIED,
        }
    if independence_groups is None:
        independence_groups = {}
    if not isinstance(independence_groups, dict) or not set(independence_groups).issubset(readings):
        return {
            "state": "HOLD",
            "reasons": ["independence_group_mapping_invalid"],
            "observations": [],
            "assessments": [],
            **_DENIED,
        }
    if (not _finite(minimum_quality) or not 0 <= float(minimum_quality) <= 1
            or not _finite(maximum_age_seconds) or float(maximum_age_seconds) < 0):
        return {
            "state": "HOLD",
            "reasons": ["runtime_assessment_limits_invalid"],
            "observations": [],
            "assessments": [],
            **_DENIED,
        }

    observations = []
    assessments = []
    for kind in sorted(readings):
        item = readings[kind]
        score = quality_scores[kind]
        if not isinstance(item, dict) or not _finite(score) or not 0 <= float(score) <= 1:
            return {
                "state": "HOLD",
                "reasons": [f"channel_{kind}_runtime_input_invalid"],
                "observations": [],
                "assessments": [],
                **_DENIED,
            }
        required = {"value", "unit", "state", "sensor_id", "observed_at", "evidence_ref"}
        if set(item) != required or item.get("state") not in {
            "OBSERVATION_ACCEPTED_FOR_SOFTWARE_ANALYSIS",
            "AIR_QUALITY_PROXY_ACCEPTED_NOT_GAS_SAFETY",
            "WATER_PRESENCE_REPORTED",
            "NO_WATER_PRESENCE_REPORTED",
        }:
            return {
                "state": "HOLD",
                "reasons": [f"channel_{kind}_snapshot_contract_invalid"],
                "observations": [],
                "assessments": [],
                **_DENIED,
            }
        value = item["value"]
        if isinstance(value, bool):
            value = float(value)
        if not _finite(value):
            return {
                "state": "HOLD",
                "reasons": [f"channel_{kind}_value_invalid_for_runtime"],
                "observations": [],
                "assessments": [],
                **_DENIED,
            }
        source_id = item["sensor_id"]
        evidence_ref = item["evidence_ref"]
        timestamp = item["observed_at"]
        zone_id = snapshot.get("zone_id")
        if any(not isinstance(v, str) or not v.strip()
               for v in (source_id, evidence_ref, timestamp, zone_id)):
            return {
                "state": "HOLD",
                "reasons": [f"channel_{kind}_metadata_invalid"],
                "observations": [],
                "assessments": [],
                **_DENIED,
            }
        observation = Observation(
            observation_id=f"{kind}:{evidence_ref}",
            source_id=source_id,
            metric=kind,
            value=float(value),
            unit=item["unit"],
            timestamp=timestamp,
            zone_id=zone_id,
            quality=float(score),
            sensor_state=sensor_states[kind],
            calibration_state="CURRENT",
            provenance_ref=evidence_ref,
            independence_group=independence_groups.get(kind, ""),
        )
        assessment = assess_observation(
            observation,
            now=now,
            max_age_seconds=maximum_age_seconds,
            min_quality=minimum_quality,
        )
        observations.append(observation)
        assessments.append({
            "metric": kind,
            "source_id": source_id,
            "state": assessment.state,
            "reasons": list(assessment.reasons),
            "age_seconds": assessment.age_seconds,
            "evidence_ref": evidence_ref,
        })

    ready = all(item["state"] == "VALID" for item in assessments)
    return {
        "state": "LOCAL_RUNTIME_OBSERVATIONS_VALID" if ready else "HOLD",
        "zone_id": snapshot["zone_id"],
        "observation_count": len(observations),
        "observations": observations,
        "assessments": assessments,
        "reasons": [
            "explicit_caller_quality_scores_required",
            "snapshot_contract_is_not_sensor_hardware_verification",
            "runtime_assessment_is_not_diagnosis_alarm_or_actuation",
        ],
        **_DENIED,
    }
