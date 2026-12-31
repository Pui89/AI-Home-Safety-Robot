"""Deterministic orchestration of snapshot, runtime, trend and persistence.

Software-only advisory pipeline. Inputs, quality scores, sensor-health states,
histories and thresholds are caller-supplied. No sensor I/O, learned baseline,
diagnostic/alarm authority or actuator interface.
"""
from __future__ import annotations

from datetime import datetime

from pui89_home.environmental_runtime_bridge import assess_snapshot_for_local_runtime
from pui89_home.environmental_trend import evaluate_environmental_trend
from pui89_home.persistent_event_assessment import evaluate_persistent_deviation

_DENIED = {
    "sensor_hardware_verified": False,
    "diagnostic_authority": False,
    "certified_alarm_authority": False,
    "actuation_authority": False,
}


def _hold(reason):
    return {"state": "HOLD", "reasons": [reason], "trend_results": {},
            "event_results": {}, **_DENIED}


def _parse_time(value):
    if not isinstance(value, str) or not value.strip():
        raise ValueError("timestamp_invalid")
    try:
        parsed = datetime.fromisoformat(value.replace("Z", "+00:00"))
    except ValueError as exc:
        raise ValueError("timestamp_invalid") from exc
    if parsed.tzinfo is None or parsed.utcoffset() is None:
        raise ValueError("timestamp_must_be_timezone_aware")
    return parsed


def _history_with_latest(history, latest, *, schema, metric, unit, zone_id):
    if not isinstance(history, (list, tuple)) or not history or len(history) >= 10000:
        raise ValueError("history_missing_or_exceeds_limit")
    points = []
    previous_timestamp = None
    # Parse once and require caller history to be strictly chronological. The
    # trend evaluator sorts input, while the persistence evaluator requires
    # order; rejecting disorder here keeps both analyses on the same timeline.
    latest_timestamp = _parse_time(latest["timestamp"])
    for row in history:
        if not isinstance(row, dict) or set(row) != schema:
            raise ValueError("history_schema_invalid")
        if (row.get("metric"), row.get("unit"), row.get("zone_id")) != (metric, unit, zone_id):
            raise ValueError("history_scope_mismatch")
        observed_timestamp = _parse_time(row["timestamp"])
        if previous_timestamp is not None and observed_timestamp <= previous_timestamp:
            raise ValueError("history_timestamps_not_strictly_increasing")
        if observed_timestamp >= latest_timestamp:
            raise ValueError("history_not_strictly_before_current_snapshot")
        points.append(dict(row))
        previous_timestamp = observed_timestamp
    points.append(latest)
    return points


def evaluate_environmental_intelligence(
    snapshot,
    *,
    quality_scores,
    sensor_states,
    now,
    maximum_age_seconds,
    minimum_quality,
    trend_history,
    trend_limits,
    event_history,
    event_rules,
    independence_groups=None,
):
    """Evaluate a fresh snapshot and append it to caller-supplied histories.

    trend_limits[kind] requires exactly: minimum_samples,
    minimum_duration_seconds, maximum_gap_seconds,
    maximum_absolute_slope_per_hour, minimum_quality.
    event_rules[kind] requires exactly: direction, threshold,
    minimum_consecutive, minimum_duration_seconds, maximum_gap_seconds,
    maximum_age_seconds, minimum_quality.
    History rows follow the exact schemas of the underlying evaluators.
    No thresholds or quality scores are inferred.
    """
    runtime = assess_snapshot_for_local_runtime(
        snapshot,
        quality_scores=quality_scores,
        sensor_states=sensor_states,
        now=now,
        maximum_age_seconds=maximum_age_seconds,
        minimum_quality=minimum_quality,
        independence_groups=independence_groups,
    )
    if not isinstance(runtime, dict) or runtime.get("state") != "LOCAL_RUNTIME_OBSERVATIONS_VALID":
        reasons = runtime.get("reasons", []) if isinstance(runtime, dict) else ["runtime_result_invalid"]
        return {
            "state": "HOLD",
            "reasons": ["local_runtime_observation_gate_not_valid", *reasons],
            "runtime": runtime,
            "trend_results": {},
            "event_results": {},
            **_DENIED,
        }
    if not isinstance(trend_history, dict) or not isinstance(trend_limits, dict):
        return _hold("trend_history_or_limits_mapping_invalid")
    if not isinstance(event_history, dict) or not isinstance(event_rules, dict):
        return _hold("event_history_or_rules_mapping_invalid")
    if set(trend_history) != set(trend_limits):
        return _hold("trend_history_and_limit_scopes_differ")
    if set(event_history) != set(event_rules):
        return _hold("event_history_and_rule_scopes_differ")
    if not trend_limits and not event_rules:
        return _hold("no_environmental_analysis_configured")

    latest_by_kind = {item.metric: item for item in runtime["observations"]}
    if not set(trend_limits).issubset(latest_by_kind) or not set(event_rules).issubset(latest_by_kind):
        return _hold("analysis_scope_not_present_in_current_snapshot")

    trend_results = {}
    event_results = {}
    trend_schema = {"timestamp", "metric", "unit", "zone_id", "value", "quality", "evidence_ref"}
    event_schema = {
        "timestamp", "metric", "unit", "zone_id", "value", "quality",
        "sensor_id", "sensor_state", "calibration_state", "evidence_ref",
    }
    for kind, limits in trend_limits.items():
        latest = latest_by_kind[kind]
        if not isinstance(limits, dict) or set(limits) != {
            "minimum_samples", "minimum_duration_seconds", "maximum_gap_seconds",
            "maximum_absolute_slope_per_hour", "minimum_quality",
        }:
            trend_results[kind] = {"state": "HOLD", "reasons": ["trend_configuration_schema_invalid"]}
            continue
        current = {
            "timestamp": latest.timestamp, "metric": latest.metric, "unit": latest.unit,
            "zone_id": latest.zone_id, "value": latest.value, "quality": latest.quality,
            "evidence_ref": latest.provenance_ref,
        }
        try:
            points = _history_with_latest(
                trend_history[kind], current, schema=trend_schema,
                metric=kind, unit=latest.unit, zone_id=latest.zone_id,
            )
            trend_results[kind] = evaluate_environmental_trend(
                points, metric=kind, unit=latest.unit, zone_id=latest.zone_id, **limits
            )
        except (KeyError, TypeError, ValueError):
            trend_results[kind] = {
                "state": "HOLD", "reasons": ["trend_history_invalid_or_not_before_snapshot"]
            }

    for kind, rules in event_rules.items():
        latest = latest_by_kind[kind]
        if not isinstance(rules, dict) or set(rules) != {
            "direction", "threshold", "minimum_consecutive", "minimum_duration_seconds",
            "maximum_gap_seconds", "maximum_age_seconds", "minimum_quality",
        }:
            event_results[kind] = {"state": "HOLD", "reasons": ["event_configuration_schema_invalid"]}
            continue
        current = {
            "timestamp": latest.timestamp, "metric": latest.metric, "unit": latest.unit,
            "zone_id": latest.zone_id, "value": latest.value, "quality": latest.quality,
            "sensor_id": latest.source_id, "sensor_state": latest.sensor_state,
            "calibration_state": latest.calibration_state, "evidence_ref": latest.provenance_ref,
        }
        try:
            points = _history_with_latest(
                event_history[kind], current, schema=event_schema,
                metric=kind, unit=latest.unit, zone_id=latest.zone_id,
            )
            event_results[kind] = evaluate_persistent_deviation(
                points, metric=kind, unit=latest.unit, zone_id=latest.zone_id, now=now, **rules
            )
        except (KeyError, TypeError, ValueError):
            event_results[kind] = {
                "state": "HOLD", "reasons": ["event_history_invalid_or_not_before_snapshot"]
            }

    analyses = list(trend_results.values()) + list(event_results.values())
    allowed_trend_states = {"TREND_LIMIT_EXCEEDED", "WITHIN_CONFIGURED_TREND_LIMIT"}
    allowed_event_states = {
        "WITHIN_CONFIGURED_THRESHOLD_NOT_SAFETY",
        "PENDING_CONFIRMATION",
        "PERSISTENT_DEVIATION_CANDIDATE",
    }
    complete = bool(analyses) and all(
        isinstance(item, dict)
        and item.get("state") in (
            allowed_trend_states if key in trend_results else allowed_event_states
        )
        for key, item in (
            [(key, value) for key, value in trend_results.items()]
            + [(key, value) for key, value in event_results.items()]
        )
    )
    return {
        "state": "ENVIRONMENTAL_INTELLIGENCE_EVALUATED" if complete else "PARTIAL_HOLD_ANALYSIS_INCOMPLETE",
        "zone_id": snapshot["zone_id"],
        "runtime": runtime,
        "trend_results": trend_results,
        "event_results": event_results,
        "reasons": [
            "current_snapshot_appended_to_explicit_caller_history",
            "all_limits_and_quality_scores_are_caller_configured",
            "trend_and_persistence_results_are_informational_not_safety_decisions",
        ],
        **_DENIED,
    }
