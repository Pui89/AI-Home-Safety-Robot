"""Fail-closed software contract for per-camera privacy capture eligibility.

This module is an advisory software boundary only. It does not read a physical
shutter, measure an electrical inhibit, control camera power, or prove that
frames cannot be captured. Independent hardware capture inhibition remains
mandatory and must be verified on the physical device.
"""
from __future__ import annotations

from dataclasses import dataclass
from typing import Iterable


@dataclass(frozen=True)
class CameraPrivacyBinding:
    camera_id: str
    shutter_id: str
    capture_inhibit_id: str


@dataclass(frozen=True)
class CameraCaptureAssessment:
    status: str
    reasons: tuple[str, ...]
    software_capture_eligible: bool = False
    hardware_safety_verified: bool = False


def validate_camera_privacy_bindings(
    bindings: Iterable[CameraPrivacyBinding],
) -> tuple[str, ...]:
    """Validate a one-to-one declared mapping; never authenticate hardware."""
    try:
        rows = tuple(bindings)
    except (TypeError, ValueError):
        return ("bindings_invalid",)

    if not rows:
        return ("bindings_empty",)

    reasons: list[str] = []
    seen_cameras: set[str] = set()
    seen_shutters: set[str] = set()
    seen_inhibits: set[str] = set()

    for index, row in enumerate(rows):
        if not isinstance(row, CameraPrivacyBinding):
            reasons.append(f"binding_{index}_invalid_type")
            continue
        for field in ("camera_id", "shutter_id", "capture_inhibit_id"):
            value = getattr(row, field)
            if not isinstance(value, str) or not value.strip():
                reasons.append(f"binding_{index}_{field}_missing")

        if not all(
            isinstance(getattr(row, field), str)
            and bool(getattr(row, field).strip())
            for field in ("camera_id", "shutter_id", "capture_inhibit_id")
        ):
            continue

        if row.camera_id in seen_cameras:
            reasons.append("camera_id_not_unique")
        if row.shutter_id in seen_shutters:
            reasons.append("shutter_id_not_unique")
        if row.capture_inhibit_id in seen_inhibits:
            reasons.append("capture_inhibit_id_not_unique")

        seen_cameras.add(row.camera_id)
        seen_shutters.add(row.shutter_id)
        seen_inhibits.add(row.capture_inhibit_id)

    return tuple(sorted(set(reasons)))


def assess_camera_capture_eligibility(
    *,
    camera_id: str,
    shutter_state: str,
    hardware_inhibit_active: bool,
    bindings: Iterable[CameraPrivacyBinding],
) -> CameraCaptureAssessment:
    """Return software eligibility only; never assert physical safety or authority."""
    try:
        rows = tuple(bindings)
    except (TypeError, ValueError):
        rows = ()
        reasons = ["bindings_invalid"]
    else:
        reasons = list(validate_camera_privacy_bindings(rows))

    if not isinstance(camera_id, str) or not camera_id.strip():
        reasons.append("camera_id_missing")
        selected = None
    else:
        selected = next(
            (
                row for row in rows
                if isinstance(row, CameraPrivacyBinding)
                and row.camera_id == camera_id
            ),
            None,
        )

    if selected is None and not any(reason == "camera_id_missing" for reason in reasons):
        reasons.append("camera_binding_missing")

    if shutter_state not in ("OPEN", "CLOSED", "UNKNOWN", "FAULT"):
        reasons.append("shutter_state_invalid")
    elif shutter_state != "OPEN":
        reasons.append(f"shutter_{shutter_state.lower()}")

    if type(hardware_inhibit_active) is not bool:
        reasons.append("hardware_inhibit_state_invalid")
    elif hardware_inhibit_active is not False:
        reasons.append("hardware_inhibit_active")

    if reasons:
        return CameraCaptureAssessment("HOLD_CAPTURE_DISABLED", tuple(sorted(set(reasons))))

    return CameraCaptureAssessment(
        "SOFTWARE_ELIGIBLE_ONLY",
        ("declared_shutter_open_and_inhibit_signal_inactive",),
        software_capture_eligible=True,
        hardware_safety_verified=False,
    )
