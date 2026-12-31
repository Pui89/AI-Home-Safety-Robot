"""Strict software privacy contracts; no real device data-flow inspection."""
from __future__ import annotations
from dataclasses import dataclass
import json
from typing import Any, Mapping

@dataclass(frozen=True)
class CaptureDecision:
    camera_enabled: bool
    microphone_enabled: bool
    reasons: tuple[str, ...]

_FORBIDDEN = frozenset({"image", "frame", "frames", "audio", "video", "face",
    "face_embedding", "biometric", "resident_name", "person_name", "email",
    "phone", "address", "precise_location", "password", "token", "credential", "secret",
    "location", "coordinates", "gps", "resident_id", "person_id", "user_id",
    "device_owner", "photo", "picture", "biometric_template", "recording",
    "camera_frame", "audio_data", "video_frame", "raw_media", "birth_date",
    "date_of_birth", "national_id", "id_number",
})
_ALLOWED = frozenset({"event_id", "observed_at", "zone", "signal", "severity",
    "evidence_ids", "requires_human_review", "execution_authorized"})

def evaluate_capture_controls(*, owner_permission: bool, manual_shutter_open: bool | None,
    hardware_capture_inhibit_released: bool | None, shutter_sensor_healthy: bool,
    microphone_owner_permission: bool, physical_microphone_mute_released: bool,
    microphone_mute_sensor_healthy: bool) -> CaptureDecision:
    strict = (owner_permission, shutter_sensor_healthy, microphone_owner_permission,
              physical_microphone_mute_released, microphone_mute_sensor_healthy)
    if any(type(x) is not bool for x in strict):
        return CaptureDecision(False, False, ("control_state_type_invalid",))
    if type(manual_shutter_open) is not bool or type(hardware_capture_inhibit_released) is not bool:
        camera, cr = False, ("camera_physical_state_unknown",)
    else:
        camera = owner_permission is True and manual_shutter_open is True and hardware_capture_inhibit_released is True and shutter_sensor_healthy is True
        cr = () if camera else ("camera_permission_or_physical_interlock_not_satisfied",)
    microphone = microphone_owner_permission is True and physical_microphone_mute_released is True and microphone_mute_sensor_healthy is True
    mr = () if microphone else ("microphone_permission_or_physical_mute_not_satisfied",)
    return CaptureDecision(camera, microphone, cr + mr)

def validate_persisted_event(payload: Mapping[str, Any]) -> tuple[bool, str]:
    if not isinstance(payload, Mapping) or not payload:
        return False, "event_payload_required"
    if any(not isinstance(k, str) for k in payload) or set(payload) - _ALLOWED:
        return False, "event_field_not_allowed"
    def inspect(value: Any, depth: int = 0) -> bool:
        if depth > 8: return False
        if isinstance(value, Mapping):
            return all(isinstance(k, str) and k.casefold() not in _FORBIDDEN and inspect(v, depth+1) for k,v in value.items())
        if isinstance(value, (list, tuple)): return len(value) <= 100 and all(inspect(v, depth+1) for v in value)
        if isinstance(value, str): return len(value) <= 1024
        return value is None or type(value) in (bool, int, float)
    if not inspect(payload): return False, "sensitive_or_unbounded_nested_value"
    if payload.get("execution_authorized") is not False: return False, "execution_must_remain_unauthorized"
    if payload.get("requires_human_review") is not True: return False, "human_review_required"
    try:
        encoded = json.dumps(dict(payload), sort_keys=True, allow_nan=False)
    except (TypeError, ValueError):
        return False, "event_payload_not_json_safe"
    if len(encoded.encode("utf-8")) > 8192: return False, "event_payload_too_large"
    return True, "valid_metadata_only"
