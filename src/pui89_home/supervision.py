"""Dependency-free sensor and subsystem supervision reference logic.

Outputs are advisory software states only. This module does not read hardware,
calibrate sensors, drive a watchdog pin, stop motors, isolate power or certify
any alarm or safety function.
"""
from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime
from math import isfinite
from typing import Sequence

from .observation import SensorObservation, assess_observation


@dataclass(frozen=True)
class SupervisionAssessment:
    status: str
    reasons: tuple[str, ...]
    measured_value: float | None = None
    execution_authority: bool = False


def _parse_aware(value: str, field: str) -> datetime:
    if not isinstance(value, str) or not value.strip():
        raise ValueError(f"{field}_missing")
    try:
        parsed = datetime.fromisoformat(value.strip().replace("Z", "+00:00"))
    except ValueError as exc:
        raise ValueError(f"{field}_invalid") from exc
    if parsed.tzinfo is None or parsed.utcoffset() is None:
        raise ValueError(f"{field}_timezone_missing")
    return parsed


def _finite_number(value: float, field: str) -> float:
    """Convert a real numeric input without discarding its sign."""
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise ValueError(f"{field}_invalid")
    try:
        result = float(value)
    except (OverflowError, TypeError, ValueError) as exc:
        raise ValueError(f"{field}_invalid") from exc
    if not isfinite(result):
        raise ValueError(f"{field}_invalid")
    return result


def _finite_nonnegative(value: float, field: str) -> float:
    result = _finite_number(value, field)
    if result < 0:
        raise ValueError(f"{field}_invalid")
    return result


def assess_sensor_agreement(
    observations: Sequence[SensorObservation],
    *,
    now: datetime,
    max_age_seconds: float,
    maximum_absolute_difference: float,
) -> SupervisionAssessment:
    """Compare independent same-unit readings; agreement is not truth."""
    if not isinstance(observations, (tuple, list)) or len(observations) < 2:
        return SupervisionAssessment("HOLD", ("at_least_two_observations_required",))
    try:
        tolerance = _finite_nonnegative(maximum_absolute_difference, "maximum_absolute_difference")
    except ValueError as exc:
        return SupervisionAssessment("HOLD", (str(exc),))

    if any(not isinstance(item, SensorObservation) for item in observations):
        return SupervisionAssessment("HOLD", ("sensor_units_mismatch_or_invalid",))
    if any(not isinstance(item.unit, str) or not item.unit.strip() for item in observations):
        return SupervisionAssessment("HOLD", ("sensor_units_mismatch_or_invalid",))
    units = {item.unit for item in observations}
    sensor_ids = [item.sensor_id for item in observations]
    if len(units) != 1:
        return SupervisionAssessment("HOLD", ("sensor_units_mismatch_or_invalid",))
    if any(not isinstance(sensor_id, str) or not sensor_id.strip() for sensor_id in sensor_ids):
        return SupervisionAssessment("HOLD", ("sensor_id_missing_or_invalid",))
    if len(set(sensor_ids)) != len(sensor_ids):
        return SupervisionAssessment("HOLD", ("independent_sensor_ids_required",))

    failures: list[str] = []
    values: list[float] = []
    for index, item in enumerate(observations):
        assessment = assess_observation(item, now=now, max_age_seconds=max_age_seconds)
        if assessment.status != "ELIGIBLE_FOR_HUMAN_REVIEW":
            failures.extend(f"observation_{index}:{reason}" for reason in assessment.reasons)
        else:
            try:
                values.append(float(item.value))
            except (OverflowError, ValueError):
                failures.append(f"observation_{index}:value_invalid")
    if failures:
        return SupervisionAssessment("HOLD", tuple(sorted(set(failures))))
    spread = max(values) - min(values)
    if not isfinite(spread):
        return SupervisionAssessment("HOLD", ("reading_spread_invalid",))
    if spread > tolerance:
        return SupervisionAssessment(
            "SENSOR_DISAGREEMENT_REVIEW_REQUIRED",
            ("reading_spread_exceeds_configured_tolerance",),
            measured_value=spread,
        )
    return SupervisionAssessment(
        "SENSOR_AGREEMENT_FOR_HUMAN_REVIEW",
        ("readings_within_configured_tolerance_not_independent_truth",),
        measured_value=spread,
    )


def assess_calibration_status(
    *,
    last_calibrated_at: str,
    calibration_due_at: str,
    now: datetime,
) -> SupervisionAssessment:
    """Report due status from controlled dates; never performs calibration."""
    if not isinstance(now, datetime) or now.tzinfo is None or now.utcoffset() is None:
        return SupervisionAssessment("HOLD", ("now_timezone_missing",))
    try:
        last = _parse_aware(last_calibrated_at, "last_calibrated_at")
        due = _parse_aware(calibration_due_at, "calibration_due_at")
    except ValueError as exc:
        return SupervisionAssessment("HOLD", (str(exc),))
    if due <= last:
        return SupervisionAssessment("HOLD", ("calibration_due_not_after_last_calibration",))
    if last > now:
        return SupervisionAssessment("HOLD", ("last_calibration_from_future",))
    if now >= due:
        return SupervisionAssessment("CALIBRATION_DUE", ("calibration_due_or_overdue",))
    return SupervisionAssessment(
        "CALIBRATION_CURRENT_FOR_REVIEW",
        ("date_window_current_no_calibration_accuracy_claim",),
    )


def assess_heartbeat(
    *,
    last_heartbeat_at: str,
    now: datetime,
    maximum_age_seconds: float,
) -> SupervisionAssessment:
    """Assess a timestamped heartbeat record; does not verify a hardware watchdog."""
    if not isinstance(now, datetime) or now.tzinfo is None or now.utcoffset() is None:
        return SupervisionAssessment("HOLD", ("now_timezone_missing",))
    try:
        maximum_age = _finite_nonnegative(maximum_age_seconds, "maximum_age_seconds")
        last = _parse_aware(last_heartbeat_at, "last_heartbeat_at")
    except ValueError as exc:
        return SupervisionAssessment("HOLD", (str(exc),))
    if last > now:
        return SupervisionAssessment("HOLD", ("heartbeat_from_future",))
    age = (now - last).total_seconds()
    if age > maximum_age:
        return SupervisionAssessment("SAFE_HOLD_REQUIRED", ("heartbeat_stale",), measured_value=age)
    return SupervisionAssessment(
        "HEARTBEAT_FRESH_NOT_WATCHDOG_VERIFIED",
        ("timestamp_freshness_only_hardware_watchdog_not_verified",),
        measured_value=age,
    )


def assess_environmental_change(
    *,
    baseline_value: float,
    current_value: float,
    threshold: float,
) -> SupervisionAssessment:
    """Apply an explicitly supplied threshold to two finite values; no diagnosis."""
    try:
        if isinstance(baseline_value, bool) or isinstance(current_value, bool):
            raise ValueError("environmental_value_invalid")
        baseline = _finite_number(baseline_value, "baseline_value")
        current = _finite_number(current_value, "current_value")
        limit = _finite_nonnegative(threshold, "threshold")
    except (ValueError, TypeError) as exc:
        return SupervisionAssessment("HOLD", (str(exc),))
    difference = abs(current - baseline)
    if not isfinite(difference):
        return SupervisionAssessment("HOLD", ("environmental_difference_invalid",))
    if difference >= limit:
        return SupervisionAssessment(
            "CHANGE_REVIEW_REQUIRED",
            ("configured_change_threshold_reached_informational_only",),
            measured_value=difference,
        )
    return SupervisionAssessment(
        "NO_CONFIGURED_CHANGE_TRIGGER",
        ("below_configured_threshold_not_a_safety_clearance",),
        measured_value=difference,
    )


REQUIRED_SOFTWARE_STARTUP_CHECKS = frozenset({
    "configuration", "clock", "software_integrity", "storage",
    "sensor_inventory", "privacy_interface",
    "safety_interlock_interface", "power_interface",
})


def assess_startup_self_check(checks: dict[str, bool]) -> SupervisionAssessment:
    """Validate the complete declared software checklist; never grants device readiness."""
    if not isinstance(checks, dict) or not checks:
        return SupervisionAssessment("HOLD", ("self_check_results_missing",))
    failures = [
        f"self_check_missing:{name}"
        for name in sorted(REQUIRED_SOFTWARE_STARTUP_CHECKS - {
            name for name in checks if isinstance(name, str)
        })
    ]
    for name, result in checks.items():
        if not isinstance(name, str) or not name.strip():
            failures.append("self_check_name_invalid")
            continue
        if name not in REQUIRED_SOFTWARE_STARTUP_CHECKS:
            failures.append(f"self_check_unknown:{name}")
        if result is not True:
            failures.append(f"self_check_not_passed:{name}")
    if failures:
        return SupervisionAssessment("HOLD", tuple(sorted(set(failures))))
    return SupervisionAssessment(
        "SOFTWARE_SELF_CHECK_COMPLETE_HARDWARE_AUTHORITY_REQUIRED",
        ("software_checks_only_no_device_ready_or_motion_authority",),
    )
