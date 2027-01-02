"""Software-only fail-closed safety-state evaluator for AI HOME.

This module does not operate an E-stop, brake, motor driver or hardware interlock.
It only classifies supplied input states for simulation and contract testing.
"""
from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class SafetyInputs:
    estop_released: bool | None
    motor_inhibit_feedback_ok: bool | None
    watchdog_heartbeat_ok: bool | None
    brake_feedback_ok: bool | None
    cliff_clear: bool | None
    bumper_clear: bool | None
    tilt_safe: bool | None
    wheel_motion_consistent: bool | None
    localization_confident: bool | None
    sensors_fresh: bool | None
    service_cover_closed: bool | None


@dataclass(frozen=True)
class SafetyAssessment:
    state: str
    reasons: tuple[str, ...]
    motor_enable_command: bool
    execution_authority: bool


_STOP_CONDITIONS = (
    ("cliff_not_clear", "cliff_clear"),
    ("bumper_contact_or_fault", "bumper_clear"),
    ("unsafe_tilt", "tilt_safe"),
    ("wheel_slip_or_jam_or_mismatch", "wheel_motion_consistent"),
    ("localization_not_confident", "localization_confident"),
)
_HARDWARE_HEALTH = (
    ("motor_inhibit_feedback_fault", "motor_inhibit_feedback_ok"),
    ("watchdog_heartbeat_lost", "watchdog_heartbeat_ok"),
    ("brake_feedback_fault", "brake_feedback_ok"),
)


def evaluate_safety_inputs(
    inputs: SafetyInputs,
    *,
    manual_reset_confirmed: bool = False,
    prior_fault_latched: bool = False,
) -> SafetyAssessment:
    """Classify safety inputs; this function never authorises motor enable."""
    denied = (False, False)
    if not isinstance(inputs, SafetyInputs):
        return SafetyAssessment("HOLD", ("invalid_safety_input_object",), *denied)

    # A reset indication is only a supplied software observation, never proof
    # that a physical local reset circuit exists or has been operated.
    if not isinstance(manual_reset_confirmed, bool) or not isinstance(prior_fault_latched, bool):
        return SafetyAssessment("HOLD", ("reset_or_latch_state_unknown_or_invalid",), *denied)

    values = inputs.__dict__
    invalid = tuple(
        f"input_unknown_or_invalid:{name}"
        for name, value in values.items()
        if not isinstance(value, bool)
    )
    if invalid:
        return SafetyAssessment("HOLD", invalid, *denied)

    if not inputs.estop_released:
        return SafetyAssessment("E_STOP_ACTIVE", ("physical_estop_not_released",), *denied)

    hardware_faults = tuple(
        reason for reason, field in _HARDWARE_HEALTH if not getattr(inputs, field)
    )
    if hardware_faults:
        return SafetyAssessment("FAULT_LATCHED", hardware_faults, *denied)

    stop_reasons = tuple(
        reason for reason, field in _STOP_CONDITIONS if not getattr(inputs, field)
    )
    if not inputs.sensors_fresh:
        stop_reasons += ("safety_sensor_stale_or_invalid",)
    if not inputs.service_cover_closed:
        stop_reasons += ("service_cover_open",)
    if stop_reasons:
        return SafetyAssessment("SAFE_STOP_REQUIRED", stop_reasons, *denied)

    if prior_fault_latched and not manual_reset_confirmed:
        return SafetyAssessment("RESTART_LATCHED", ("deliberate_local_manual_reset_required",), *denied)
    if not manual_reset_confirmed:
        return SafetyAssessment("PRECHECK_VALID_RESET_REQUIRED", ("deliberate_local_manual_reset_required",), *denied)

    return SafetyAssessment(
        "PRECHECK_READY_FOR_INDEPENDENT_HARDWARE_REVIEW",
        ("software_inputs_valid_only", "hardware_arm_not_authorised"),
        *denied,
    )


def arbitrate_safety_command(*, estop_released, watchdog_heartbeat_ok,
                             motor_inhibit_feedback_ok, brake_feedback_ok,
                             protective_stop, safety_inputs_valid,
                             motion_request_present):
    """Software-only priority arbiter; always denies physical actuation authority.

    Priority: E-stop > hardware/watchdog fault > protective stop > invalid or
    unknown safety inputs > no request > request held for independent review.
    Inputs are observations only; this is not an independent safety controller.
    """
    supplied = (estop_released, watchdog_heartbeat_ok,
                motor_inhibit_feedback_ok, brake_feedback_ok,
                protective_stop, safety_inputs_valid, motion_request_present)
    names = ("estop_released", "watchdog_heartbeat_ok",
             "motor_inhibit_feedback_ok", "brake_feedback_ok",
             "protective_stop", "safety_inputs_valid", "motion_request_present")
    denied = {"motion_permitted": False, "hardware_override_verified": False}
    invalid = [name for name, value in zip(names, supplied)
               if not isinstance(value, bool)]
    if invalid:
        return {"state": "HOLD", "priority": 0,
                "reasons": tuple("unknown_or_invalid:" + name for name in invalid),
                **denied}
    if not estop_released:
        return {"state": "E_STOP_PRIORITY", "priority": 1,
                "reasons": ("estop_active",), **denied}
    hardware_faults = []
    if not watchdog_heartbeat_ok:
        hardware_faults.append("watchdog_heartbeat_lost")
    if not motor_inhibit_feedback_ok:
        hardware_faults.append("motor_inhibit_feedback_fault")
    if not brake_feedback_ok:
        hardware_faults.append("brake_feedback_fault")
    if hardware_faults:
        return {"state": "HARDWARE_FAULT_PRIORITY", "priority": 2,
                "reasons": tuple(hardware_faults), **denied}
    if protective_stop:
        return {"state": "PROTECTIVE_STOP_PRIORITY", "priority": 3,
                "reasons": ("protective_stop_active",), **denied}
    if not safety_inputs_valid:
        return {"state": "SAFETY_INPUTS_INVALID", "priority": 4,
                "reasons": ("safety_inputs_not_valid",), **denied}
    if not motion_request_present:
        return {"state": "NO_MOTION_REQUEST", "priority": 5,
                "reasons": (), **denied}
    return {"state": "MOTION_REQUEST_HELD_FOR_HARDWARE_REVIEW", "priority": 6,
            "reasons": ("software_arbitration_only_no_actuation_authority",),
            **denied}
