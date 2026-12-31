"""Fail-closed, deterministic event-rule contracts for AI HOME.

These are simulation/software rules, not validated fall/audio ML models or safety devices.
All positive outputs are candidates requiring human verification. No action is authorized.
"""
from __future__ import annotations
from dataclasses import dataclass
import math
import re
from typing import Mapping


@dataclass(frozen=True)
class FallLikeWindow:
    impact_g: float
    orientation_delta_deg: float
    post_event_motion_g: float
    stillness_seconds: float
    source_type: str = "simulation"


@dataclass(frozen=True)
class EventResult:
    status: str
    event_type: str
    reason: str
    human_review_required: bool = True
    execution_authorized: bool = False


def _finite_number(value: object) -> bool:
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        return False
    try:
        return math.isfinite(float(value))
    except (OverflowError, TypeError, ValueError):
        return False


def evaluate_fall_like_window(
    window: FallLikeWindow | None,
    *,
    impact_threshold_g: float,
    orientation_threshold_deg: float,
    post_motion_max_g: float,
    min_stillness_seconds: float,
) -> EventResult:
    """Flag a multi-cue motion pattern; never claim a person fell or needs rescue."""
    thresholds = (impact_threshold_g, orientation_threshold_deg,
                  post_motion_max_g, min_stillness_seconds)
    if window is None or not isinstance(window, FallLikeWindow):
        return EventResult("INSUFFICIENT_EVIDENCE", "fall_like_motion", "window_missing_or_invalid")
    if not all(_finite_number(x) for x in thresholds):
        raise ValueError("thresholds_must_be_finite_numbers")
    if impact_threshold_g <= 0 or not 0 < orientation_threshold_deg <= 180:
        raise ValueError("invalid_motion_thresholds")
    if post_motion_max_g < 0 or min_stillness_seconds <= 0:
        raise ValueError("invalid_stillness_thresholds")
    values = (window.impact_g, window.orientation_delta_deg,
              window.post_event_motion_g, window.stillness_seconds)
    if not all(_finite_number(x) for x in values):
        return EventResult("INSUFFICIENT_EVIDENCE", "fall_like_motion", "non_finite_or_invalid_measurement")
    if not isinstance(window.source_type, str) or window.source_type not in {"simulation", "physical"}:
        return EventResult("INSUFFICIENT_EVIDENCE", "fall_like_motion", "unknown_source_type")
    if window.source_type == "physical":
        return EventResult("INSUFFICIENT_EVIDENCE", "fall_like_motion", "physical_sensor_provenance_and_calibration_not_in_contract")
    if window.impact_g >= impact_threshold_g and window.orientation_delta_deg >= orientation_threshold_deg and window.post_event_motion_g <= post_motion_max_g and window.stillness_seconds >= min_stillness_seconds:
        return EventResult("CANDIDATE_REQUIRES_HUMAN_CHECK", "fall_like_motion", "multi_cue_pattern_matched_simulated_window")
    return EventResult("NO_CANDIDATE_IN_THIS_WINDOW", "fall_like_motion", "configured_pattern_not_matched")


def evaluate_prolonged_inactivity(
    *,
    occupancy_confirmed: bool | None,
    seconds_since_activity: float | None,
    configured_limit_seconds: float,
) -> EventResult:
    """Inactivity candidate only when occupancy is positively evidenced."""
    if not _finite_number(configured_limit_seconds) or configured_limit_seconds <= 0:
        raise ValueError("configured_limit_must_be_positive_finite")
    if occupancy_confirmed is not True:
        return EventResult("INSUFFICIENT_EVIDENCE", "prolonged_inactivity", "occupancy_not_confirmed")
    if not _finite_number(seconds_since_activity) or seconds_since_activity < 0:
        return EventResult("INSUFFICIENT_EVIDENCE", "prolonged_inactivity", "activity_age_missing_or_invalid")
    if seconds_since_activity >= configured_limit_seconds:
        return EventResult("CANDIDATE_REQUIRES_HUMAN_CHECK", "prolonged_inactivity", "configured_duration_exceeded")
    return EventResult("NO_CANDIDATE_IN_THIS_WINDOW", "prolonged_inactivity", "configured_duration_not_exceeded")


def evaluate_contact_event(
    *,
    contact_closed: bool | None,
    source_type: str,
    sensor_id: str,
    calibrated: bool,
    manufacturer: str = "",
    model: str = "",
    label: str = "door_or_window",
) -> EventResult:
    """Translate a contact-state observation; no assumption about intrusion or danger."""
    if not isinstance(label, str) or label not in {"door", "window", "door_or_window"}:
        raise ValueError("unsupported_contact_label")
    if type(contact_closed) is not bool:
        return EventResult("INSUFFICIENT_EVIDENCE", label + "_contact", "contact_state_unknown")
    if (not isinstance(source_type, str) or source_type not in {"simulation", "physical"}
            or not isinstance(sensor_id, str) or not sensor_id.strip()):
        return EventResult("INSUFFICIENT_EVIDENCE", label + "_contact", "source_or_sensor_identity_invalid")
    if source_type == "physical" and (
        calibrated is not True or not isinstance(manufacturer, str) or not manufacturer.strip()
        or not isinstance(model, str) or not model.strip()
    ):
        return EventResult("INSUFFICIENT_EVIDENCE", label + "_contact", "physical_sensor_not_provenanced_and_calibrated")
    state = "closed" if contact_closed else "open"
    return EventResult("OBSERVED_CONTACT_STATE", label + "_contact", f"{state}_state_observed_from_{source_type}")


def validate_audio_model_evidence(
    *,
    model_id: str,
    weights_sha256: str,
    validation_status: str,
    capture_authorized: bool,
    class_scores: Mapping[str, float] | None,
) -> EventResult:
    """Gate audio-model outputs; this module does not capture audio or run a model."""
    if capture_authorized is not True:
        return EventResult("BLOCKED", "audio_event", "microphone_capture_not_authorized")
    if not isinstance(model_id, str) or not model_id.strip():
        return EventResult("INSUFFICIENT_EVIDENCE", "audio_event", "model_identity_missing")
    if not isinstance(weights_sha256, str) or not re.fullmatch(r"[0-9a-fA-F]{64}", weights_sha256):
        return EventResult("INSUFFICIENT_EVIDENCE", "audio_event", "model_weights_hash_missing_or_invalid")
    if validation_status != "VALIDATED":
        return EventResult("NOT_AVAILABLE", "audio_event", "model_not_validated_no_audio_inference_accepted")
    if not isinstance(class_scores, Mapping) or not class_scores:
        return EventResult("INSUFFICIENT_EVIDENCE", "audio_event", "class_scores_missing")
    if len(class_scores) > 100:
        return EventResult("INSUFFICIENT_EVIDENCE", "audio_event", "class_scores_invalid")
    if any(not isinstance(k, str) or not k.strip() or len(k) > 128
           or not _finite_number(v) or not 0 <= float(v) <= 1 for k, v in class_scores.items()):
        return EventResult("INSUFFICIENT_EVIDENCE", "audio_event", "class_scores_invalid")
    return EventResult("MODEL_OUTPUT_REQUIRES_HUMAN_REVIEW", "audio_event", "validated_model_output_contract_received_no_emergency_determination")
