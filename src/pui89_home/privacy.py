"""Fail-closed per-camera privacy policy evaluator.

No camera, GPIO, shutter, USB bus or capture device is accessed here. The
module never opens a shutter or starts capture. A positive software result
only requests independent physical/electrical verification.
"""
from __future__ import annotations

from dataclasses import dataclass
from enum import Enum


class ShutterState(str, Enum):
    OPEN = "OPEN"
    CLOSED = "CLOSED"
    UNKNOWN = "UNKNOWN"
    FAULT = "FAULT"


class InhibitState(str, Enum):
    ACTIVE = "ACTIVE"
    INACTIVE = "INACTIVE"
    UNKNOWN = "UNKNOWN"
    FAULT = "FAULT"


@dataclass(frozen=True)
class CameraPrivacyEvidence:
    camera_id: str
    shutter_state: ShutterState
    hardware_inhibit_state: InhibitState
    independent_hardware_inhibit_present: bool
    owner_physically_confirmed_open: bool


@dataclass(frozen=True)
class PrivacyAssessment:
    status: str
    reasons: tuple[str, ...]
    capture_authorized: bool = False
    requires_hardware_verification: bool = True


def assess_camera_privacy(evidence: CameraPrivacyEvidence) -> PrivacyAssessment:
    """Require explicit owner-open and fail-closed hardware evidence per camera."""
    if not isinstance(evidence, CameraPrivacyEvidence):
        return PrivacyAssessment("BLOCKED", ("invalid_privacy_evidence",))
    if not isinstance(evidence.camera_id, str) or not evidence.camera_id.strip():
        return PrivacyAssessment("BLOCKED", ("camera_id_missing",))

    reasons: list[str] = []
    if evidence.shutter_state is not ShutterState.OPEN:
        reasons.append("physical_shutter_not_confirmed_open")
    if evidence.hardware_inhibit_state is not InhibitState.INACTIVE:
        reasons.append("hardware_capture_inhibit_not_confirmed_inactive")
    if evidence.independent_hardware_inhibit_present is not True:
        reasons.append("independent_hardware_inhibit_not_verified_present")
    if evidence.owner_physically_confirmed_open is not True:
        reasons.append("owner_physical_open_confirmation_missing")

    if reasons:
        return PrivacyAssessment("BLOCKED", tuple(reasons))
    return PrivacyAssessment(
        "SOFTWARE_PRECHECK_COMPLETE_HARDWARE_TEST_REQUIRED",
        ("no_capture_authority_granted",),
        capture_authorized=False,
        requires_hardware_verification=True,
    )
