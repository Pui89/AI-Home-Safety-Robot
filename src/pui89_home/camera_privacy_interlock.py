"""Software-only per-camera privacy precheck for AI HOME.

This module cannot close a physical shutter or electrically inhibit a camera.
It checks supplied per-camera states but never authorizes frame capture or
frame-path access; independent physical/electrical verification remains required.
"""
from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class CameraPrivacyInputs:
    camera_id: str
    shutter_state: str
    hardware_capture_inhibit_asserted: bool | None
    startup_complete: bool
    sensor_state: str
    owner_capture_permission: bool
    remote_open_command: bool = False


@dataclass(frozen=True)
class CameraPrivacyAssessment:
    camera_id: str
    state: str
    capture_allowed: bool
    frame_path_allowed: bool
    reasons: tuple[str, ...]


def evaluate_camera_privacy(inputs: CameraPrivacyInputs) -> CameraPrivacyAssessment:
    """Return a software precheck; capture and frame-path authority always remain denied."""
    denied = (False, False)
    if not isinstance(inputs, CameraPrivacyInputs):
        return CameraPrivacyAssessment("UNKNOWN", "HOLD", *denied, ("invalid_camera_privacy_input",))

    camera_id = inputs.camera_id if isinstance(inputs.camera_id, str) and inputs.camera_id.strip() else "UNKNOWN"
    if camera_id == "UNKNOWN":
        return CameraPrivacyAssessment(camera_id, "HOLD", *denied, ("camera_id_missing",))

    if not isinstance(inputs.remote_open_command, bool):
        return CameraPrivacyAssessment(camera_id, "HOLD", *denied, ("remote_command_state_unknown",))
    if inputs.remote_open_command:
        return CameraPrivacyAssessment(camera_id, "REMOTE_COMMAND_REJECTED", *denied, ("remote_open_prohibited",))

    if not isinstance(inputs.shutter_state, str) or inputs.shutter_state not in ("OPEN", "CLOSED", "UNKNOWN", "FAULT"):
        return CameraPrivacyAssessment(camera_id, "HOLD", *denied, ("invalid_shutter_state",))
    if not isinstance(inputs.hardware_capture_inhibit_asserted, bool):
        return CameraPrivacyAssessment(camera_id, "HOLD", *denied, ("hardware_inhibit_state_unknown",))
    if not isinstance(inputs.startup_complete, bool) or not isinstance(inputs.owner_capture_permission, bool):
        return CameraPrivacyAssessment(camera_id, "HOLD", *denied, ("permission_or_startup_state_unknown",))
    if not isinstance(inputs.sensor_state, str):
        return CameraPrivacyAssessment(camera_id, "HOLD", *denied, ("shutter_or_inhibit_sensor_state_invalid",))

    if inputs.shutter_state != "OPEN":
        return CameraPrivacyAssessment(camera_id, inputs.shutter_state, *denied, ("shutter_not_confirmed_open",))
    if inputs.hardware_capture_inhibit_asserted:
        return CameraPrivacyAssessment(camera_id, "HARDWARE_INHIBIT_ACTIVE", *denied, ("hardware_capture_inhibit_asserted",))
    if inputs.sensor_state != "HEALTHY":
        return CameraPrivacyAssessment(camera_id, "HOLD", *denied, ("shutter_or_inhibit_sensor_not_healthy",))
    if not inputs.startup_complete:
        return CameraPrivacyAssessment(camera_id, "HOLD", *denied, ("startup_not_complete",))
    if not inputs.owner_capture_permission:
        return CameraPrivacyAssessment(camera_id, "OWNER_PERMISSION_REQUIRED", *denied, ("owner_capture_permission_missing",))

    return CameraPrivacyAssessment(
        camera_id,
        "POLICY_PRECHECK_COMPLETE_HARDWARE_VERIFICATION_REQUIRED",
        False,
        False,
        (
            "software_preconditions_met_only_capture_remains_denied",
            "independent_hardware_inhibit_and_frame_path_not_verified",
        ),
    )


def validate_camera_privacy_inventory(records):
    """Check one-to-one camera/shutter/inhibit identifiers; never proves hardware."""
    if not isinstance(records, (list, tuple)) or not records:
        return {"state": "HOLD", "reason": "camera_inventory_missing", "camera_count": 0,
                "hardware_verified": False}
    normalized = []
    for record in records:
        if not isinstance(record, dict):
            return {"state": "HOLD", "reason": "invalid_inventory_record",
                    "camera_count": len(records), "hardware_verified": False}
        values = tuple(record.get(key) for key in ("camera_id", "shutter_id", "inhibit_id"))
        if any(not isinstance(value, str) or not value.strip() for value in values):
            return {"state": "HOLD", "reason": "camera_shutter_inhibit_id_missing",
                    "camera_count": len(records), "hardware_verified": False}
        normalized.append(tuple(value.strip().casefold() for value in values))
    for column, label in enumerate(("camera_id", "shutter_id", "inhibit_id")):
        values = [record[column] for record in normalized]
        if len(set(values)) != len(values):
            return {"state": "HOLD", "reason": f"duplicate_{label}",
                    "camera_count": len(records), "hardware_verified": False}
    return {
        "state": "INVENTORY_CONTRACT_COMPLETE",
        "reason": "unique_one_to_one_ids_only_hardware_not_verified",
        "camera_count": len(normalized),
        "hardware_verified": False,
    }
