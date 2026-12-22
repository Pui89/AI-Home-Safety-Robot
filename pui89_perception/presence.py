"""Deterministic, vendor-neutral indoor presence evidence fusion.

No hardware I/O, network access, identity inference, or actuator authority.
Inputs are normalized observations from separately reviewed adapters.
"""

from __future__ import annotations

from dataclasses import asdict, dataclass
from datetime import datetime, timezone
from enum import Enum
from typing import Any


class Modality(str, Enum):
    MMWAVE = "mmwave"
    PIR = "pir"


class ConnectionState(str, Enum):
    CONNECTED = "connected"
    DISCONNECTED = "disconnected"


class PresenceState(str, Enum):
    PRESENT_EVIDENCE = "PRESENT_EVIDENCE"
    NO_PRESENCE_EVIDENCE = "NO_PRESENCE_EVIDENCE"
    UNCERTAIN = "UNCERTAIN"
    SENSOR_DEGRADED = "SENSOR_DEGRADED"
    SENSOR_OFFLINE = "SENSOR_OFFLINE"


@dataclass(frozen=True)
class SensorObservation:
    sensor_id: str
    zone_id: str
    modality: Modality
    observed_at: str
    received_at: str
    connection_state: ConnectionState
    # True/False/None only when the adapter documents this signal's meaning.
    presence_signal: bool | None = None
    # PIR motion and radar motion are kept distinct from presence.
    motion_signal: bool | None = None
    # Must be True only after the exact radar model's stationary-presence
    # capability has been verified for its firmware and intended use.
    stationary_presence_capability_verified: bool = False
    source_type: str = "simulated"
    manufacturer: str = "UNKNOWN"
    model: str = "UNKNOWN"
    firmware_revision: str = "UNKNOWN"


@dataclass(frozen=True)
class SensorAssessment:
    sensor_id: str
    modality: str
    status: str
    age_seconds: float | None
    evidence: str
    reason: str


@dataclass(frozen=True)
class PresenceResult:
    zone_id: str
    state: PresenceState
    reason: str
    assessments: tuple[SensorAssessment, ...]
    evidence_sources: tuple[str, ...]
    uncertainty: tuple[str, ...]
    evaluated_at: str
    execution_authority: bool = False

    def to_dict(self) -> dict[str, Any]:
        result = asdict(self)
        result["state"] = self.state.value
        return result


def _parse_aware(value: str, field: str) -> datetime:
    if not isinstance(value, str) or not value.strip():
        raise ValueError(f"{field} must be a non-empty ISO-8601 timestamp")
    try:
        parsed = datetime.fromisoformat(value.replace("Z", "+00:00"))
    except ValueError as exc:
        raise ValueError(f"{field} must be a valid ISO-8601 timestamp") from exc
    if parsed.tzinfo is None or parsed.utcoffset() is None:
        raise ValueError(f"{field} must include a timezone")
    return parsed.astimezone(timezone.utc)


def evaluate_presence(
    observations: tuple[SensorObservation, ...] | list[SensorObservation],
    *,
    now: str,
    required_modalities: tuple[Modality, ...] = (Modality.MMWAVE, Modality.PIR),
    stale_after_seconds: float = 5.0,
    future_clock_skew_seconds: float = 2.0,
    coverage_verified: bool = False,
) -> PresenceResult:
    """Fuse one evaluation batch for exactly one zone.

    A positive valid signal may produce PRESENT_EVIDENCE. A negative/quiet
    batch produces NO_PRESENCE_EVIDENCE only when all required modalities
    are connected, fresh, valid, and zone coverage has been independently
    verified. This never means the home is confirmed empty.
    """
    from math import isfinite

    if not isfinite(stale_after_seconds) or stale_after_seconds < 0:
        raise ValueError("stale_after_seconds must be finite and non-negative")
    if not isfinite(future_clock_skew_seconds) or future_clock_skew_seconds < 0:
        raise ValueError("future_clock_skew_seconds must be finite and non-negative")
    if not required_modalities:
        raise ValueError("required_modalities must not be empty")

    evaluated = _parse_aware(now, "now")
    if not observations:
        return PresenceResult(
            zone_id="UNKNOWN", state=PresenceState.SENSOR_OFFLINE,
            reason="No sensor observations were supplied.",
            assessments=(), evidence_sources=(),
            uncertainty=("no_sensor_observations",), evaluated_at=evaluated.isoformat(),
        )

    zones = {item.zone_id for item in observations}
    if len(zones) != 1 or not next(iter(zones)):
        raise ValueError("all observations must belong to exactly one non-empty zone")
    zone_id = next(iter(zones))

    seen: set[tuple[str, Modality]] = set()
    assessments: list[SensorAssessment] = []
    positive_sources: list[str] = []
    uncertainty: list[str] = []
    healthy_modalities: set[Modality] = set()
    quiet_modalities: set[Modality] = set()
    nonquiet_modalities: set[Modality] = set()
    offline_count = 0
    degraded_count = 0

    for item in observations:
        if not item.sensor_id or not item.zone_id:
            raise ValueError("sensor_id and zone_id must be non-empty")
        key = (item.sensor_id, item.modality)
        if key in seen:
            raise ValueError(f"duplicate observation for sensor {item.sensor_id}")
        seen.add(key)

        observed = _parse_aware(item.observed_at, "observed_at")
        received = _parse_aware(item.received_at, "received_at")
        age = (evaluated - observed).total_seconds()
        if age < -future_clock_skew_seconds:
            status, evidence, reason = "invalid", "unknown", "Observation timestamp is too far in the future."
            degraded_count += 1
            uncertainty.append(f"future_timestamp:{item.sensor_id}")
        elif received > evaluated:
            status, evidence, reason = "invalid", "unknown", "Receipt timestamp is in the future."
            degraded_count += 1
            uncertainty.append(f"future_receipt:{item.sensor_id}")
        elif item.connection_state != ConnectionState.CONNECTED:
            status, evidence, reason = "offline", "unknown", "Sensor is disconnected."
            offline_count += 1
            uncertainty.append(f"sensor_offline:{item.sensor_id}")
        elif age > stale_after_seconds:
            status, evidence, reason = "stale", "unknown", "Observation exceeded freshness limit."
            degraded_count += 1
            uncertainty.append(f"stale:{item.sensor_id}")
        elif ((item.presence_signal is not None and type(item.presence_signal) is not bool)
                or (item.motion_signal is not None and type(item.motion_signal) is not bool)):
            status, evidence, reason = "invalid", "unknown", "Signal must be true, false or null."
            degraded_count += 1
            uncertainty.append(f"invalid_signal:{item.sensor_id}")
        else:
            status, evidence, reason = "connected", "quiet", "Fresh observation accepted."
            healthy_modalities.add(item.modality)
            if item.modality == Modality.MMWAVE:
                if item.presence_signal is True and item.stationary_presence_capability_verified:
                    evidence, reason = "presence", "Verified radar presence signal is active."
                    positive_sources.append(item.sensor_id)
                elif item.motion_signal is True:
                    evidence, reason = "motion", "Radar motion signal is active."
                    positive_sources.append(item.sensor_id)
                elif item.presence_signal is True:
                    evidence, reason = "unknown", "Radar presence semantics/capability are not verified."
                    degraded_count += 1
                    uncertainty.append(f"radar_presence_unverified:{item.sensor_id}")
                    nonquiet_modalities.add(item.modality)
                elif item.presence_signal is False or item.motion_signal is False:
                    quiet_modalities.add(item.modality)
            elif item.modality == Modality.PIR:
                if item.motion_signal is True or item.presence_signal is True:
                    evidence, reason = "motion", "PIR activity signal is active."
                    positive_sources.append(item.sensor_id)
                elif item.motion_signal is False or item.presence_signal is False:
                    quiet_modalities.add(item.modality)
            assessments.append(SensorAssessment(
                item.sensor_id, item.modality.value, status, max(0.0, age), evidence, reason
            ))
            continue

        assessments.append(SensorAssessment(
            item.sensor_id, item.modality.value, status, max(0.0, age), evidence, reason
        ))

    if positive_sources:
        state = PresenceState.PRESENT_EVIDENCE
        reason = "At least one fresh, accepted sensor supplied positive presence or motion evidence; identity and intent are unknown."
    elif offline_count and offline_count == len(observations):
        state = PresenceState.SENSOR_OFFLINE
        reason = "All supplied sensors are disconnected; presence cannot be evaluated."
    elif offline_count or degraded_count:
        state = PresenceState.SENSOR_DEGRADED
        reason = "One or more required observations are offline, stale or invalid; absence cannot be inferred."
    elif not set(required_modalities).issubset(healthy_modalities):
        state = PresenceState.UNCERTAIN
        missing = sorted(m.value for m in set(required_modalities) - healthy_modalities)
        uncertainty.extend(f"required_modality_missing:{m}" for m in missing)
        reason = "Required sensor modalities are missing; presence coverage is incomplete."
    elif (not set(required_modalities).issubset(quiet_modalities)
          or bool(set(required_modalities) & nonquiet_modalities)):
        state = PresenceState.UNCERTAIN
        reason = "No positive evidence was observed, but one or more modalities did not provide an explicit quiet signal."
        uncertainty.append("quiet_evidence_incomplete")
    elif not coverage_verified:
        state = PresenceState.UNCERTAIN
        reason = "Sensors are quiet, but zone coverage has not been independently verified."
        uncertainty.append("zone_coverage_unverified")
    else:
        state = PresenceState.NO_PRESENCE_EVIDENCE
        reason = "All required modalities are fresh and quiet in a verified zone; this is not proof that the zone is empty."

    return PresenceResult(
        zone_id=zone_id, state=state, reason=reason,
        assessments=tuple(assessments), evidence_sources=tuple(sorted(set(positive_sources))),
        uncertainty=tuple(sorted(set(uncertainty))), evaluated_at=evaluated.isoformat(),
    )
