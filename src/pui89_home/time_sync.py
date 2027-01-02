"""Timestamp synchronisation reference checks for AI HOME MFR-071.

This software-only check compares timestamp metadata from distinct sensor
identities. It does not synchronise hardware clocks, establish clock accuracy,
or certify real-time behaviour.
"""
from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime
from math import isfinite
from typing import Sequence

from .observation import SensorObservation, assess_observation


@dataclass(frozen=True)
class TimeSyncAssessment:
    status: str
    reasons: tuple[str, ...]
    measured_skew_seconds: float | None = None
    execution_authority: bool = False


def _parse_timestamp(value: str) -> datetime:
    if not isinstance(value, str) or not value.strip():
        raise ValueError("timestamp_missing")
    try:
        parsed = datetime.fromisoformat(value.strip().replace("Z", "+00:00"))
    except ValueError as exc:
        raise ValueError("timestamp_invalid") from exc
    if parsed.tzinfo is None or parsed.utcoffset() is None:
        raise ValueError("timestamp_timezone_missing")
    return parsed


def assess_timestamp_synchronisation(
    observations: Sequence[SensorObservation],
    *,
    now: datetime,
    max_age_seconds: float,
    maximum_skew_seconds: float,
) -> TimeSyncAssessment:
    """Assess observed timestamp skew; a pass is review-only, never clock proof."""
    if not isinstance(observations, (tuple, list)) or len(observations) < 2:
        return TimeSyncAssessment("HOLD", ("at_least_two_observations_required",))
    if not isinstance(now, datetime) or now.tzinfo is None or now.utcoffset() is None:
        return TimeSyncAssessment("HOLD", ("now_timezone_missing",))
    if (isinstance(maximum_skew_seconds, bool)
            or not isinstance(maximum_skew_seconds, (int, float))):
        return TimeSyncAssessment("HOLD", ("maximum_skew_invalid",))
    try:
        maximum_skew = float(maximum_skew_seconds)
    except (OverflowError, TypeError, ValueError):
        return TimeSyncAssessment("HOLD", ("maximum_skew_invalid",))
    if not isfinite(maximum_skew) or maximum_skew < 0:
        return TimeSyncAssessment("HOLD", ("maximum_skew_invalid",))

    if any(not isinstance(item, SensorObservation) for item in observations):
        return TimeSyncAssessment("HOLD", ("observation_invalid",))
    raw_sensor_ids = [item.sensor_id for item in observations]
    if any(not isinstance(value, str) or not value.strip() for value in raw_sensor_ids):
        return TimeSyncAssessment("HOLD", ("sensor_id_missing_or_invalid",))
    # Treat case/whitespace variants as the same identity; otherwise a caller
    # could accidentally present one sensor twice as two independent clocks.
    sensor_ids = [value.strip().casefold() for value in raw_sensor_ids]
    if len(set(sensor_ids)) != len(sensor_ids):
        return TimeSyncAssessment("HOLD", ("independent_sensor_ids_required",))

    timestamps: list[datetime] = []
    failures: list[str] = []
    for index, item in enumerate(observations):
        assessment = assess_observation(
            item, now=now, max_age_seconds=max_age_seconds
        )
        if assessment.status != "ELIGIBLE_FOR_HUMAN_REVIEW":
            failures.extend(
                f"observation_{index}:{reason}" for reason in assessment.reasons
            )
            continue
        try:
            timestamps.append(_parse_timestamp(item.observed_at))
        except ValueError as exc:
            failures.append(f"observation_{index}:{exc}")

    if failures:
        return TimeSyncAssessment("HOLD", tuple(sorted(set(failures))))
    skew = (max(timestamps) - min(timestamps)).total_seconds()
    if not isfinite(skew):
        return TimeSyncAssessment("HOLD", ("timestamp_skew_invalid",))
    if skew > maximum_skew:
        return TimeSyncAssessment(
            "CLOCK_SKEW_REVIEW_REQUIRED",
            ("timestamp_skew_exceeds_configured_limit",),
            measured_skew_seconds=skew,
        )
    return TimeSyncAssessment(
        "TIMESTAMPS_WITHIN_CONFIGURED_SKEW_FOR_REVIEW",
        ("metadata_skew_only_hardware_clock_accuracy_not_verified",),
        measured_skew_seconds=skew,
    )
