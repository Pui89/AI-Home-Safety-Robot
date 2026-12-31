"""Deterministic AI HOME functional core.

Software reference only: no physical sensor drivers, camera hardware, actuators,
phone transport, certified alarm or emergency-service integration is provided.
"""
from __future__ import annotations
from dataclasses import dataclass
from datetime import datetime, timezone
from enum import Enum
from hashlib import sha256
import json
import math
from pathlib import Path
from typing import Any, Iterable, Mapping


class FunctionalStatus(str, Enum):
    INSUFFICIENT_EVIDENCE = "INSUFFICIENT_EVIDENCE"
    REVIEW_REQUIRED = "REVIEW_REQUIRED"
    OBSERVED_NO_CONFIGURED_EVENT = "OBSERVED_NO_CONFIGURED_EVENT"


class CameraStatus(str, Enum):
    DISABLED = "CAMERA_DISABLED"
    ENABLED_FOR_LOCAL_TRANSIENT_PROCESSING = "CAMERA_ENABLED_FOR_LOCAL_TRANSIENT_PROCESSING"


@dataclass(frozen=True)
class Observation:
    observation_id: str
    sensor_id: str
    signal_name: str
    value: float | bool
    unit: str
    observed_at: str
    received_at: str
    zone: str
    source_type: str
    sensor_model: str
    manufacturer: str
    health_state: str = "healthy"
    calibrated: bool = False
    uncertainty: float | None = None


@dataclass(frozen=True)
class Finding:
    finding_id: str
    signal_name: str
    zone: str
    status: str
    severity: str
    observation_ids: tuple[str, ...]
    sensor_ids: tuple[str, ...]
    corroborated: bool
    explanation: str
    human_review_required: bool = True
    execution_authorized: bool = False


@dataclass(frozen=True)
class Evaluation:
    status: FunctionalStatus
    findings: tuple[Finding, ...]
    rejected_observations: tuple[str, ...]
    limitations: tuple[str, ...]


_ALLOWED_UNITS = {
    "temperature_c": "°C", "relative_humidity_pct": "%RH",
    "water_leak": "boolean", "smoke_alarm": "boolean",
    "co_alarm": "boolean", "gas_alarm": "boolean",
    "vibration_rms": "m/s²", "battery_voltage_v": "V",
    "battery_temperature_c": "°C", "presence": "boolean", "motion": "boolean",
}
_BOOLEAN_SIGNALS = {
    "water_leak", "smoke_alarm", "co_alarm", "gas_alarm", "presence", "motion"
}
_ALARM_SIGNALS = {"smoke_alarm", "co_alarm", "gas_alarm"}


def _finite_number(value: object) -> bool:
    """Return False, rather than raising, for unrepresentably large integers."""
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        return False
    try:
        return math.isfinite(float(value))
    except (OverflowError, TypeError, ValueError):
        return False


def _parse_time(value: str) -> datetime:
    if not isinstance(value, str) or not value.strip():
        raise ValueError("timestamp_required")
    try:
        parsed = datetime.fromisoformat(value.replace("Z", "+00:00"))
    except ValueError as exc:
        raise ValueError("timestamp_invalid") from exc
    if parsed.tzinfo is None or parsed.utcoffset() is None:
        raise ValueError("timestamp_timezone_required")
    return parsed.astimezone(timezone.utc)


def validate_observation(observation: Observation, *, now: str,
                         max_age_seconds: float = 120.0,
                         allowed_future_skew_seconds: float = 5.0) -> tuple[bool, str]:
    """Validate provenance, units, numeric safety, time and health; fail closed."""
    if not isinstance(observation, Observation):
        return False, "observation_type_invalid"
    for policy_value in (max_age_seconds, allowed_future_skew_seconds):
        if (isinstance(policy_value, bool) or not isinstance(policy_value, (int, float))
                or not _finite_number(policy_value) or policy_value < 0):
            return False, "observation_validation_policy_invalid"
    required = (observation.observation_id, observation.sensor_id,
                observation.signal_name, observation.zone, observation.source_type)
    if any(not isinstance(v, str) or not v.strip() for v in required):
        return False, "required_identity_field_missing"
    if observation.signal_name not in _ALLOWED_UNITS:
        return False, "signal_not_supported"
    if observation.unit != _ALLOWED_UNITS[observation.signal_name]:
        return False, "unit_mismatch"
    if observation.source_type not in {"physical", "simulation", "software"}:
        return False, "source_type_invalid"
    if observation.source_type == "physical" and not (
        isinstance(observation.sensor_model, str) and observation.sensor_model.strip()
        and isinstance(observation.manufacturer, str) and observation.manufacturer.strip()
    ):
        return False, "physical_sensor_provenance_missing"
    if observation.health_state != "healthy":
        return False, "sensor_not_healthy"
    if not isinstance(observation.calibrated, bool):
        return False, "calibration_state_invalid"
    if observation.source_type == "physical" and not observation.calibrated:
        return False, "physical_sensor_not_calibrated"
    if observation.signal_name in _BOOLEAN_SIGNALS:
        if not isinstance(observation.value, bool):
            return False, "boolean_signal_requires_boolean"
    else:
        if isinstance(observation.value, bool) or not isinstance(observation.value, (int, float)):
            return False, "numeric_signal_requires_number"
        if not _finite_number(observation.value):
            return False, "numeric_value_not_finite"
        if observation.signal_name == "relative_humidity_pct" and not 0 <= observation.value <= 100:
            return False, "humidity_out_of_range"
        if observation.signal_name in {"temperature_c", "battery_temperature_c"} and not -40 <= observation.value <= 125:
            return False, "temperature_out_of_plausibility_range"
    if observation.uncertainty is not None and (
        isinstance(observation.uncertainty, bool)
        or not isinstance(observation.uncertainty, (int, float))
        or not _finite_number(observation.uncertainty)
        or not 0 <= observation.uncertainty <= 1
    ):
        return False, "uncertainty_invalid"
    try:
        observed, received, current = (
            _parse_time(observation.observed_at),
            _parse_time(observation.received_at),
            _parse_time(now),
        )
    except ValueError as exc:
        return False, str(exc)
    if observed > current and (observed-current).total_seconds() > allowed_future_skew_seconds:
        return False, "observation_from_future"
    if received > current and (received-current).total_seconds() > allowed_future_skew_seconds:
        return False, "receive_time_from_future"
    if (current-observed).total_seconds() > max_age_seconds:
        return False, "observation_stale"
    if received < observed and (observed-received).total_seconds() > allowed_future_skew_seconds:
        return False, "receive_time_precedes_observation"
    return True, "valid"


def evaluate_observations(
    observations: Iterable[Observation], *, now: str,
    configured_thresholds: Mapping[str, float] | None = None,
    max_age_seconds: float = 120.0,
    corroboration_window_seconds: float = 10.0,
) -> Evaluation:
    """Create advisory findings; absence of a finding is never proof of safety.

    Numeric thresholds run only when explicitly supplied by reviewed config.
    Smoke/CO/gas values are device alerts, never certified alarm determinations.
    """
    if configured_thresholds is not None and not isinstance(configured_thresholds, Mapping):
        raise ValueError("configured_thresholds_must_be_mapping")
    if (isinstance(corroboration_window_seconds, bool)
            or not isinstance(corroboration_window_seconds, (int, float))
            or not _finite_number(corroboration_window_seconds)
            or corroboration_window_seconds < 0):
        raise ValueError("corroboration_window_must_be_nonnegative_finite")
    thresholds = dict(configured_thresholds or {})
    for key, threshold in thresholds.items():
        if key not in {"temperature_c", "relative_humidity_pct", "vibration_rms", "battery_temperature_c"}:
            raise ValueError(f"unsupported_threshold_signal:{key}")
        if isinstance(threshold, bool) or not isinstance(threshold, (int, float)) or not _finite_number(threshold):
            raise ValueError(f"invalid_threshold:{key}")
    valid, rejected, reasons = [], [], []
    for item in observations:
        ok, reason = validate_observation(item, now=now, max_age_seconds=max_age_seconds)
        if ok:
            valid.append(item)
        else:
            rejected.append(getattr(item, "observation_id", "<invalid>"))
            reasons.append(reason)
    candidates = []
    for item in valid:
        triggered = (item.value is True if item.signal_name in _BOOLEAN_SIGNALS
                     else item.signal_name in thresholds and float(item.value) >= float(thresholds[item.signal_name]))
        if triggered:
            candidates.append(item)
    groups: dict[tuple[str, str], list[Observation]] = {}
    for item in candidates:
        groups.setdefault((item.signal_name, item.zone), []).append(item)
    findings = []
    for (signal, zone), items in groups.items():
        times = [_parse_time(x.observed_at) for x in items]
        corroborated = any(
            items[i].sensor_id != items[j].sensor_id
            and abs((times[i]-times[j]).total_seconds()) <= corroboration_window_seconds
            for i in range(len(items)) for j in range(i+1, len(items))
        )
        findings.append(Finding(
            finding_id=f"{signal}:{zone}:{','.join(sorted(x.observation_id for x in items))}",
            signal_name=signal, zone=zone, status="POSSIBLE_EVENT_REQUIRES_HUMAN_CHECK",
            severity="URGENT_ADVISORY" if signal in _ALARM_SIGNALS else "ADVISORY",
            observation_ids=tuple(x.observation_id for x in items),
            sensor_ids=tuple(x.sensor_id for x in items), corroborated=corroborated,
            explanation=("Independent sensors corroborate the configured signal; cause is not established."
                         if corroborated else "A configured sensor signal was triggered; independent confirmation is absent."),
        ))
    if findings:
        status = FunctionalStatus.REVIEW_REQUIRED
    elif not valid or rejected:
        status = FunctionalStatus.INSUFFICIENT_EVIDENCE
    else:
        status = FunctionalStatus.OBSERVED_NO_CONFIGURED_EVENT
        reasons.append("No configured event was observed; this is not a safe-state determination.")
    limitations = [
        "Software reference only; no physical sensor driver or live hardware integration.",
        "No result is a diagnosis, certified alarm determination or guarantee that a hazard is absent.",
        "All findings require human verification; no actuator or emergency-system action is authorized.",
    ]
    if rejected:
        limitations.append("One or more observations were rejected; inspect rejected_observations.")
    return Evaluation(status, tuple(findings), tuple(rejected), tuple(dict.fromkeys(reasons + limitations)))


def evaluate_camera_privacy(*, owner_permission: bool, manual_shutter_open: bool | None,
                            hardware_capture_inhibit_released: bool | None,
                            state_sensor_healthy: bool, microphone_enabled: bool = False) -> dict[str, Any]:
    """Fail-closed camera permission; microphone state remains independent."""
    enabled = (owner_permission is True and manual_shutter_open is True
               and hardware_capture_inhibit_released is True and state_sensor_healthy is True)
    reasons = []
    if owner_permission is not True: reasons.append("owner_permission_absent_or_invalid")
    if manual_shutter_open is not True: reasons.append("manual_shutter_not_confirmed_open")
    if hardware_capture_inhibit_released is not True: reasons.append("hardware_capture_inhibit_not_confirmed_released")
    if state_sensor_healthy is not True: reasons.append("shutter_state_sensor_unhealthy")
    if type(microphone_enabled) is not bool:
        reasons.append("microphone_control_state_invalid")
    microphone_is_enabled = microphone_enabled is True
    return {
        "camera_status": (CameraStatus.ENABLED_FOR_LOCAL_TRANSIENT_PROCESSING.value
                          if enabled else CameraStatus.DISABLED.value),
        "camera_enabled": enabled, "microphone_enabled": microphone_is_enabled,
        "microphone_is_separate_control": True, "reasons": tuple(reasons),
        "remote_or_software_shutter_actuation_allowed": False,
        "persistent_recording_allowed_by_this_module": False,
    }


def build_human_alert(finding: Finding, *, observed_at: str) -> dict[str, Any]:
    """Build bilingual notification content; does not deliver a phone notification."""
    if not isinstance(finding, Finding):
        raise TypeError("finding_required")
    return {
        "alert_id": finding.finding_id, "observed_at": observed_at,
        "zone": finding.zone, "signal": finding.signal_name, "severity": finding.severity,
        "requires_human_review": True, "execution_authorized": False,
        "evidence_ids": list(finding.observation_ids),
        "message_en": f"Possible {finding.signal_name.replace('_', ' ')} event in {finding.zone}. Please check the area; the cause is not confirmed.",
        "message_th": f"พบสัญญาณที่อาจเกี่ยวข้องกับ {finding.signal_name} ในบริเวณ {finding.zone} โปรดตรวจสอบพื้นที่ ทั้งนี้ยังยืนยันสาเหตุไม่ได้",
        "delivery_status": "NOT_SENT_NO_NOTIFICATION_TRANSPORT_CONFIGURED",
    }


def append_event_record(path: str | Path, record: Mapping[str, Any]) -> dict[str, str]:
    """Append metadata-only JSONL event using the shared recursive privacy/integrity gate.

    Not encrypted storage. The shared event-history validator rejects nested
    media, identity, location and credential fields before any bytes are written.
    """
    from .event_history import append_verified_event

    result = append_verified_event(path, record)
    return {
        "record_hash": str(result["record_hash"]),
        "previous_hash": str(result["previous_hash"]),
    }
