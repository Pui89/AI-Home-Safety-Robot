"""Fail-closed validation for timestamped AI HOME sensor observations.

This is an input-contract layer, not a device driver, sensor-fusion system,
safety-rated function, or proof that a physical sensor is trustworthy.
"""
from __future__ import annotations

from dataclasses import dataclass
from enum import Enum
from math import isfinite
from typing import Optional


class ObservationDisposition(str, Enum):
    ACCEPT = "ACCEPT"
    HOLD = "HOLD"


@dataclass(frozen=True)
class SensorObservation:
    source_id: str
    sequence: int
    timestamp_s: float
    frame_id: str
    x_m: float
    y_m: float
    z_m: float
    confidence: float
    valid: bool = True


@dataclass(frozen=True)
class ValidationResult:
    disposition: ObservationDisposition
    reason: str
    source_id: Optional[str] = None
    accepted_sequence: Optional[int] = None
    actuator_authority: bool = False

    @property
    def accepted(self) -> bool:
        return self.disposition is ObservationDisposition.ACCEPT


class SensorEventValidator:
    """Validate source, schema, freshness, ordering and bounded coordinates.

    The caller must provide an explicit allow-list of commissioned source IDs
    and coordinate frames. Unknown sources/frames fail closed. This validator
    keeps only each source's last accepted sequence/timestamp in memory.
    """

    def __init__(
        self,
        allowed_sources: set[str],
        allowed_frames: set[str],
        *,
        max_age_s: float = 0.5,
        future_tolerance_s: float = 0.05,
        coordinate_limit_m: float = 100.0,
    ) -> None:
        if not allowed_sources or any(not isinstance(x, str) or not x.strip() for x in allowed_sources):
            raise ValueError("allowed_sources must contain non-empty IDs")
        if not allowed_frames or any(not isinstance(x, str) or not x.strip() for x in allowed_frames):
            raise ValueError("allowed_frames must contain non-empty IDs")
        for name, value in (("max_age_s", max_age_s), ("future_tolerance_s", future_tolerance_s),
                            ("coordinate_limit_m", coordinate_limit_m)):
            if isinstance(value, bool) or not isinstance(value, (int, float)) or not isfinite(value):
                raise ValueError(f"{name} must be finite")
        if max_age_s <= 0 or future_tolerance_s < 0 or coordinate_limit_m <= 0:
            raise ValueError("invalid validator limits")
        self.allowed_sources = frozenset(allowed_sources)
        self.allowed_frames = frozenset(allowed_frames)
        self.max_age_s = float(max_age_s)
        self.future_tolerance_s = float(future_tolerance_s)
        self.coordinate_limit_m = float(coordinate_limit_m)
        self._last: dict[str, tuple[int, float]] = {}

    @staticmethod
    def _finite_number(value: object) -> bool:
        return (not isinstance(value, bool) and isinstance(value, (int, float))
                and isfinite(value))

    def validate(self, observation: SensorObservation, *, now_s: float) -> ValidationResult:
        def hold(reason: str, source: Optional[str] = None) -> ValidationResult:
            return ValidationResult(ObservationDisposition.HOLD, reason, source)

        if not self._finite_number(now_s) or now_s < 0:
            return hold("INVALID_REFERENCE_TIME")
        if not isinstance(observation, SensorObservation):
            return hold("INVALID_OBSERVATION_TYPE")
        if not isinstance(observation.source_id, str) or not observation.source_id.strip():
            return hold("INVALID_SOURCE_ID")
        source = observation.source_id
        if source not in self.allowed_sources:
            return hold("UNKNOWN_SOURCE")
        if type(observation.sequence) is not int or observation.sequence < 0:
            return hold("INVALID_SEQUENCE", source)
        if not self._finite_number(observation.timestamp_s) or observation.timestamp_s < 0:
            return hold("INVALID_TIMESTAMP", source)
        if not isinstance(observation.frame_id, str) or observation.frame_id not in self.allowed_frames:
            return hold("UNKNOWN_COORDINATE_FRAME", source)
        coordinates = (observation.x_m, observation.y_m, observation.z_m)
        if any(not self._finite_number(v) for v in coordinates):
            return hold("INVALID_COORDINATE", source)
        if any(abs(v) > self.coordinate_limit_m for v in coordinates):
            return hold("COORDINATE_OUT_OF_BOUNDS", source)
        if not self._finite_number(observation.confidence) or not 0 <= observation.confidence <= 1:
            return hold("INVALID_CONFIDENCE", source)
        if type(observation.valid) is not bool or not observation.valid:
            return hold("SOURCE_REPORTED_INVALID", source)
        age = now_s - observation.timestamp_s
        if age > self.max_age_s:
            return hold("STALE_OBSERVATION", source)
        if age < -self.future_tolerance_s:
            return hold("FUTURE_TIMESTAMP", source)

        previous = self._last.get(source)
        if previous is not None:
            last_sequence, last_timestamp = previous
            if observation.sequence <= last_sequence:
                return hold("REPLAYED_OR_OUT_OF_ORDER_SEQUENCE", source)
            if observation.timestamp_s < last_timestamp:
                return hold("OUT_OF_ORDER_TIMESTAMP", source)

        self._last[source] = (observation.sequence, float(observation.timestamp_s))
        return ValidationResult(
            ObservationDisposition.ACCEPT, "CONTRACT_VALIDATED",
            source, observation.sequence, False,
        )

    def reset_source(self, source_id: str) -> None:
        """Clear in-memory ordering state only during a controlled re-commission."""
        if source_id not in self.allowed_sources:
            raise ValueError("cannot reset an unknown source")
        self._last.pop(source_id, None)

    def snapshot(self) -> dict[str, tuple[int, float]]:
        """Return a copy of accepted ordering state; no raw observations retained."""
        return dict(self._last)
