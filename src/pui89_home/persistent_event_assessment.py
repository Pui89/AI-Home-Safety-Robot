"""Persistence-qualified environmental event assessment for AI HOME.

Consumes explicit caller-supplied, evidence-linked observations only. It does
not acquire sensors, learn thresholds, diagnose hazards, issue certified alarms,
or authorize robot/electrical actuation.
"""
from __future__ import annotations

from datetime import datetime
import math


_REQUIRED_OBSERVATION_KEYS = {
    "timestamp", "metric", "unit", "zone_id", "value", "quality",
    "sensor_id", "sensor_state", "calibration_state", "evidence_ref",
}


def _finite_number(value):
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
    return {
        "state": "HOLD",
        "reasons": [reason],
        "diagnostic_authority": False,
        "certified_alarm_authority": False,
        "actuation_authority": False,
    }


def evaluate_persistent_deviation(
    observations,
    *,
    metric,
    unit,
    zone_id,
    direction,
    threshold,
    minimum_consecutive,
    minimum_duration_seconds,
    maximum_gap_seconds,
    maximum_age_seconds,
    minimum_quality,
    now,
):
    """Require a fresh, quality-qualified consecutive run before raising a candidate.

    direction is 'above' or 'below'. Thresholds are caller-configured; this
    function does not infer normal ranges or learn a baseline from observations.
    The latest consecutive run is evaluated, so old excursions do not keep an
    event active after the signal returns inside the configured threshold.
    """
    if any(not isinstance(value, str) or not value.strip()
           for value in (metric, unit, zone_id)):
        return _hold("metric_unit_or_zone_invalid")
    if direction not in {"above", "below"}:
        return _hold("direction_invalid")
    if not _finite_number(threshold):
        return _hold("threshold_invalid")
    if (isinstance(minimum_consecutive, bool)
            or not isinstance(minimum_consecutive, int)
            or not 2 <= minimum_consecutive <= 1000):
        return _hold("minimum_consecutive_invalid")

    limits = (minimum_duration_seconds, maximum_gap_seconds,
              maximum_age_seconds, minimum_quality)
    if any(not _finite_number(value) for value in limits):
        return _hold("assessment_limit_invalid")
    duration, gap_limit, age_limit, quality_limit = map(float, limits)
    if duration < 0 or gap_limit <= 0 or age_limit < 0 or not 0 <= quality_limit <= 1:
        return _hold("assessment_limit_out_of_range")

    now_value = _aware_time(now)
    if now_value is None:
        return _hold("now_must_be_timezone_aware")
    if not isinstance(observations, (list, tuple)) or not observations:
        return _hold("observations_missing")
    if len(observations) > 10000:
        return _hold("observation_window_exceeds_limit")

    points = []
    previous_time = None
    for index, observation in enumerate(observations):
        if not isinstance(observation, dict) or set(observation) != _REQUIRED_OBSERVATION_KEYS:
            return _hold(f"observation_{index}_schema_invalid")
        if any(not isinstance(observation[key], str) or not observation[key].strip()
               for key in ("metric", "unit", "zone_id", "sensor_id",
                           "sensor_state", "calibration_state", "evidence_ref")):
            return _hold(f"observation_{index}_metadata_invalid")
        if (observation["metric"], observation["unit"], observation["zone_id"]) != (
                metric, unit, zone_id):
            return _hold(f"observation_{index}_scope_mismatch")
        observed_at = _aware_time(observation["timestamp"])
        if observed_at is None:
            return _hold(f"observation_{index}_timestamp_invalid")
        if previous_time is not None and observed_at <= previous_time:
            return _hold("timestamps_not_strictly_increasing")
        if observed_at > now_value:
            return _hold(f"observation_{index}_from_future")
        value = observation["value"]
        quality = observation["quality"]
        if not _finite_number(value) or not _finite_number(quality):
            return _hold(f"observation_{index}_numeric_value_invalid")
        value = float(value)
        quality = float(quality)
        if not 0 <= quality <= 1 or quality < quality_limit:
            return _hold(f"observation_{index}_quality_below_minimum")
        if observation["sensor_state"] != "HEALTHY":
            return _hold(f"observation_{index}_sensor_not_healthy")
        if observation["calibration_state"] != "CURRENT":
            return _hold(f"observation_{index}_calibration_not_current")
        points.append({
            "timestamp": observed_at,
            "value": value,
            "evidence_ref": observation["evidence_ref"],
            "sensor_id": observation["sensor_id"],
        })
        previous_time = observed_at

    newest_age = (now_value - points[-1]["timestamp"]).total_seconds()
    if newest_age < 0 or newest_age > age_limit:
        return _hold("latest_observation_stale_or_future")

    def exceeds(value):
        return value >= float(threshold) if direction == "above" else value <= float(threshold)

    if not exceeds(points[-1]["value"]):
        return {
            "state": "WITHIN_CONFIGURED_THRESHOLD_NOT_SAFETY",
            "reasons": ["latest_observation_does_not_exceed_configured_threshold"],
            "latest_value": points[-1]["value"],
            "threshold": float(threshold),
            "direction": direction,
            "sample_count": len(points),
            "diagnostic_authority": False,
            "certified_alarm_authority": False,
            "actuation_authority": False,
        }

    run_start = len(points) - 1
    while run_start > 0 and exceeds(points[run_start - 1]["value"]):
        run_start -= 1
    run = points[run_start:]
    run_gaps = [
        (run[index]["timestamp"] - run[index - 1]["timestamp"]).total_seconds()
        for index in range(1, len(run))
    ]
    if any(gap > gap_limit for gap in run_gaps):
        return _hold("latest_deviation_run_contains_excessive_gap")

    run_duration = (run[-1]["timestamp"] - run[0]["timestamp"]).total_seconds()
    common = {
        "direction": direction,
        "threshold": float(threshold),
        "latest_value": points[-1]["value"],
        "consecutive_count": len(run),
        "required_consecutive": minimum_consecutive,
        "duration_seconds": run_duration,
        "required_duration_seconds": duration,
        "evidence_refs": [point["evidence_ref"] for point in run],
        "sensor_ids": sorted({point["sensor_id"] for point in run}),
        "diagnostic_authority": False,
        "certified_alarm_authority": False,
        "actuation_authority": False,
    }
    if len(run) < minimum_consecutive or run_duration < duration:
        return {
            "state": "PENDING_CONFIRMATION",
            "reasons": ["persistent_deviation_confirmation_not_yet_met"],
            **common,
        }
    return {
        "state": "PERSISTENT_DEVIATION_CANDIDATE",
        "reasons": ["configured_threshold_persisted_in_qualified_observations"],
        "assessment_scope": "INFORMATIONAL_CANDIDATE_NOT_DIAGNOSIS_OR_CERTIFIED_ALARM",
        **common,
    }
