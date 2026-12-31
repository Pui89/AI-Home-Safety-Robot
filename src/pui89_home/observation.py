"""Fail-closed, dependency-free sensor-observation contract for AI HOME.

This module validates data shape, provenance flags and freshness only. It does
not calibrate sensors, authenticate hardware, establish physical truth, or
prove product performance. A valid record is eligible for human review only.
"""
from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime
from math import isfinite
from typing import Any


@dataclass(frozen=True)
class SensorObservation:
    sample_id: str
    sensor_id: str
    source_ref: str
    unit: str
    observed_at: str
    received_at: str
    value: int | float
    uncertainty: int | float
    sensor_healthy: bool
    calibration_valid: bool
    provenance_verified: bool


@dataclass(frozen=True)
class ObservationAssessment:
    status: str
    reasons: tuple[str, ...]
    eligible_for_human_review: bool = False
    execution_authority: bool = False


def _aware_datetime(value: Any, field: str) -> datetime:
    if not isinstance(value, str) or not value.strip():
        raise ValueError(f"{field}_missing")
    try:
        parsed = datetime.fromisoformat(value.strip().replace("Z", "+00:00"))
    except ValueError as exc:
        raise ValueError(f"{field}_invalid") from exc
    if parsed.tzinfo is None or parsed.utcoffset() is None:
        raise ValueError(f"{field}_timezone_missing")
    return parsed


def _finite_numeric(value: Any) -> bool:
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        return False
    try:
        return isfinite(float(value))
    except (OverflowError, TypeError, ValueError):
        return False


def assess_observation(
    observation: SensorObservation,
    *,
    now: datetime,
    max_age_seconds: float,
) -> ObservationAssessment:
    """Assess a sensor record; never convert a valid record into a safety PASS."""
    if not isinstance(observation, SensorObservation):
        return ObservationAssessment("HOLD", ("invalid_observation_type",))
    if not isinstance(now, datetime) or now.tzinfo is None or now.utcoffset() is None:
        return ObservationAssessment("HOLD", ("now_timezone_missing",))
    if (isinstance(max_age_seconds, bool)
            or not isinstance(max_age_seconds, (int, float))
            or not _finite_numeric(max_age_seconds) or max_age_seconds < 0):
        return ObservationAssessment("HOLD", ("max_age_invalid",))

    reasons: list[str] = []
    for field in ("sample_id", "sensor_id", "source_ref", "unit"):
        value = getattr(observation, field)
        if not isinstance(value, str) or not value.strip():
            reasons.append(f"{field}_missing")

    try:
        observed = _aware_datetime(observation.observed_at, "observed_at")
    except ValueError as exc:
        reasons.append(str(exc))
        observed = None
    try:
        received = _aware_datetime(observation.received_at, "received_at")
    except ValueError as exc:
        reasons.append(str(exc))
        received = None

    if observed is not None and received is not None:
        if received < observed:
            reasons.append("received_before_observed")
        if received > now:
            reasons.append("receipt_from_future")
        if observed > now:
            reasons.append("observation_from_future")
        elif (now - observed).total_seconds() > max_age_seconds:
            reasons.append("observation_stale")

    if not _finite_numeric(observation.value):
        reasons.append("value_not_finite_numeric")
    if not _finite_numeric(observation.uncertainty) or observation.uncertainty < 0:
        reasons.append("uncertainty_invalid")

    for field in ("sensor_healthy", "calibration_valid", "provenance_verified"):
        if getattr(observation, field) is not True:
            reasons.append(f"{field}_not_verified")

    if reasons:
        return ObservationAssessment("HOLD", tuple(sorted(set(reasons))))
    return ObservationAssessment(
        "ELIGIBLE_FOR_HUMAN_REVIEW",
        ("schema_freshness_and_declared_evidence_checks_passed",),
        eligible_for_human_review=True,
        execution_authority=False,
    )
