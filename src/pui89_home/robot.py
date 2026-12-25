"""AI HOME Rev B motion supervisor — proposal generation only.

This module is deliberately disconnected from motor drivers and hardware I/O.
It returns a fail-closed motion proposal for simulation/contract tests only.
A software E-stop flag is NOT a substitute for an independent physical E-stop.
Do not connect this module directly to actuators or use it for physical movement.
"""
from dataclasses import dataclass
from enum import Enum
import math


class MotionStatus(str, Enum):
    HOLD = "HOLD"
    PROPOSAL_READY = "PROPOSAL_READY"
    EMERGENCY_STOP = "EMERGENCY_STOP"
    REJECTED = "REJECTED"


@dataclass(frozen=True)
class DriveInterlocks:
    supervised_mode: bool = False
    physical_estop_chain_healthy_signal: bool = False
    bumper_clear: bool = False
    obstacle_clear: bool = False
    localization_valid: bool = False
    watchdog_fresh: bool = False
    battery_state_acceptable: bool = False
    motor_driver_ready_signal: bool = False


@dataclass(frozen=True)
class MotionProposal:
    left_wheel_mps: float = 0.0
    right_wheel_mps: float = 0.0
    status: MotionStatus = MotionStatus.HOLD
    reasons: tuple[str, ...] = ("default_hold",)


def propose_motion(
    left_wheel_mps: float,
    right_wheel_mps: float,
    interlocks: DriveInterlocks,
    approved_speed_limit_mps: float | None = None,
) -> MotionProposal:
    """Validate a bounded motion proposal; never sends a motor command."""
    values = (left_wheel_mps, right_wheel_mps, approved_speed_limit_mps)
    if not isinstance(interlocks, DriveInterlocks):
        return MotionProposal(status=MotionStatus.REJECTED, reasons=("invalid_interlocks",))
    if any(v is not None and (isinstance(v, bool) or not isinstance(v, (int, float)) or not math.isfinite(v)) for v in values):
        return MotionProposal(status=MotionStatus.REJECTED, reasons=("non_finite_or_invalid_speed",))
    if any(type(value) is not bool for value in interlocks.__dict__.values()):
        return MotionProposal(status=MotionStatus.HOLD, reasons=("invalid_interlock_signal_type",))
    if approved_speed_limit_mps is None or approved_speed_limit_mps <= 0:
        return MotionProposal(status=MotionStatus.HOLD, reasons=("speed_limit_not_approved",))
    if not interlocks.physical_estop_chain_healthy_signal:
        return MotionProposal(status=MotionStatus.EMERGENCY_STOP, reasons=("estop_chain_not_healthy",))

    checks = (
        ("supervised_mode_not_enabled", interlocks.supervised_mode),
        ("bumper_not_clear", interlocks.bumper_clear),
        ("obstacle_not_clear", interlocks.obstacle_clear),
        ("localization_invalid", interlocks.localization_valid),
        ("watchdog_stale", interlocks.watchdog_fresh),
        ("battery_state_unacceptable", interlocks.battery_state_acceptable),
        ("motor_driver_not_ready", interlocks.motor_driver_ready_signal),
    )
    failures = tuple(reason for reason, passed in checks if not passed)
    if failures:
        return MotionProposal(status=MotionStatus.HOLD, reasons=failures)

    if abs(left_wheel_mps) > approved_speed_limit_mps or abs(right_wheel_mps) > approved_speed_limit_mps:
        return MotionProposal(status=MotionStatus.REJECTED, reasons=("requested_speed_exceeds_approved_limit",))

    return MotionProposal(
        left_wheel_mps=float(left_wheel_mps),
        right_wheel_mps=float(right_wheel_mps),
        status=MotionStatus.PROPOSAL_READY,
        reasons=("simulation_proposal_only_no_actuation",),
    )
