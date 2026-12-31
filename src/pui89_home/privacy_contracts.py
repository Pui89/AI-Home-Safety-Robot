"""Strict software privacy contracts; no real device data-flow inspection."""
from __future__ import annotations

from dataclasses import dataclass
import json
import math
import re
import unicodedata
from typing import Any, Mapping


@dataclass(frozen=True)
class CaptureDecision:
    camera_enabled: bool
    microphone_enabled: bool
    reasons: tuple[str, ...]


_FORBIDDEN = frozenset({
    "image", "frame", "frames", "audio", "video", "face", "faceembedding",
    "biometric", "residentname", "personname", "email", "phone", "address",
    "preciselocation", "password", "token", "credential", "secret", "location",
    "coordinates", "gps", "residentid", "personid", "userid", "deviceowner",
    "photo", "picture", "biometrictemplate", "recording", "cameraframe",
    "audiodata", "videoframe", "rawmedia", "birthdate", "dateofbirth",
    "nationalid", "idnumber", "phone", "phonenumber", "emailaddress", "latitude",
    "longitude", "ipaddress", "macaddress", "serialnumber",
})
_ALLOWED = frozenset({
    "event_id", "observed_at", "zone", "signal", "severity", "evidence_ids",
    "requires_human_review", "execution_authorized",
})
_IDENTIFIER = re.compile(r"^[A-Za-z0-9][A-Za-z0-9_.:-]{0,127}$")
_EMAIL = re.compile(r"(?i)(?<![A-Z0-9._%+-])[A-Z0-9._%+-]+@[A-Z0-9.-]+[.][A-Z]{2,}(?![A-Z0-9.-])")


def _normalise_key(key: str) -> str:
    # NFKC + casefold + separator removal catches e-mail, EMAIL, and full-width aliases.
    return "".join(ch for ch in unicodedata.normalize("NFKC", key).casefold() if ch.isalnum())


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
        camera = (owner_permission is True and manual_shutter_open is True
                  and hardware_capture_inhibit_released is True and shutter_sensor_healthy is True)
        cr = () if camera else ("camera_permission_or_physical_interlock_not_satisfied",)
    microphone = (microphone_owner_permission is True
                  and physical_microphone_mute_released is True
                  and microphone_mute_sensor_healthy is True)
    mr = () if microphone else ("microphone_permission_or_physical_mute_not_satisfied",)
    return CaptureDecision(camera, microphone, cr + mr)


def validate_persisted_event(payload: Mapping[str, Any]) -> tuple[bool, str]:
    """Accept only flat, bounded event metadata; evidence IDs must be plain strings."""
    if not isinstance(payload, Mapping) or not payload:
        return False, "event_payload_required"
    if any(not isinstance(k, str) for k in payload):
        return False, "event_field_not_allowed"
    if set(payload) - _ALLOWED:
        return False, "event_field_not_allowed"
    for key in payload:
        if _normalise_key(key) in _FORBIDDEN:
            return False, "sensitive_or_unbounded_nested_value"

    if not isinstance(payload.get("event_id"), str) or not _IDENTIFIER.fullmatch(payload["event_id"]):
        return False, "event_id_invalid"
    for field in ("observed_at", "zone", "signal", "severity"):
        if field in payload:
            value = payload[field]
            if not isinstance(value, str) or not value or len(value) > 128:
                return False, f"{field}_invalid"
            if field != "observed_at" and not _IDENTIFIER.fullmatch(value):
                return False, f"{field}_invalid"
            if _EMAIL.search(value):
                return False, "sensitive_or_unbounded_nested_value"
    if "evidence_ids" in payload:
        values = payload["evidence_ids"]
        if (not isinstance(values, (list, tuple)) or len(values) > 100
                or any(not isinstance(v, str) or not _IDENTIFIER.fullmatch(v) for v in values)):
            return False, "sensitive_or_unbounded_nested_value"
    if payload.get("execution_authorized") is not False:
        return False, "execution_must_remain_unauthorized"
    if payload.get("requires_human_review") is not True:
        return False, "human_review_required"
    try:
        encoded = json.dumps(dict(payload), sort_keys=True, allow_nan=False)
    except (TypeError, ValueError):
        return False, "event_payload_not_json_safe"
    if len(encoded.encode("utf-8")) > 8192:
        return False, "event_payload_too_large"
    return True, "valid_metadata_only"
