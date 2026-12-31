"""Fail-closed runtime contracts for AI HOME software fast-track.

Reference logic only. This module does not send notifications, command motors,
or control a charger. Every positive result is a readiness signal only; no
physical action is authorized.
"""
from __future__ import annotations

from dataclasses import dataclass
from enum import Enum
import math


def _finite_number(value: object) -> bool:
    """Finite numeric check that safely rejects huge integers and booleans."""
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        return False
    try:
        return math.isfinite(float(value))
    except (OverflowError, TypeError, ValueError):
        return False


class DeliveryState(str, Enum):
    QUEUED_OFFLINE = "QUEUED_OFFLINE"
    RETRY_WAIT = "RETRY_WAIT"
    DELIVERED = "DELIVERED"
    DEAD_LETTER = "DEAD_LETTER"


@dataclass(frozen=True)
class RetryPolicy:
    max_attempts: int = 5
    base_delay_seconds: float = 5.0
    max_delay_seconds: float = 300.0

    def __post_init__(self) -> None:
        if isinstance(self.max_attempts, bool) or not isinstance(self.max_attempts, int) or self.max_attempts < 1:
            raise ValueError("max_attempts_must_be_positive_integer")
        values = (self.base_delay_seconds, self.max_delay_seconds)
        if any(isinstance(x, bool) or not isinstance(x, (int, float)) or not _finite_number(x) or x <= 0 for x in values):
            raise ValueError("retry_delays_must_be_positive_finite")
        if self.max_delay_seconds < self.base_delay_seconds:
            raise ValueError("max_delay_must_be_gte_base_delay")

    def delay_for_attempt(self, attempt_number: int) -> float:
        if isinstance(attempt_number, bool) or not isinstance(attempt_number, int) or attempt_number < 1:
            raise ValueError("attempt_number_must_be_positive_integer")
        saturation_attempt = max(1, math.ceil(math.log2(self.max_delay_seconds) - math.log2(self.base_delay_seconds)) + 1)
        if attempt_number >= saturation_attempt:
            return self.max_delay_seconds
        # Scale the base float directly. Building 2**n first can overflow even
        # when a very small base delay would keep the final product in range.
        return math.ldexp(self.base_delay_seconds, attempt_number - 1)


@dataclass(frozen=True)
class DeliveryDecision:
    state: DeliveryState
    retry_after_seconds: float | None
    attempts_consumed: int
    reason: str
    delivery_confirmed: bool = False


def evaluate_delivery_attempt(
    attempt_number: int,
    *,
    transport_available: bool,
    receipt_received: bool,
    permanent_failure: bool = False,
    policy: RetryPolicy = RetryPolicy(),
) -> DeliveryDecision:
    """Evaluate a transport result; no network call or provider is implemented."""
    if isinstance(attempt_number, bool) or not isinstance(attempt_number, int) or attempt_number < 0:
        raise ValueError("attempt_number_must_be_nonnegative_integer")
    if any(type(x) is not bool for x in (transport_available, receipt_received, permanent_failure)):
        raise ValueError("delivery_flags_must_be_boolean")
    if not isinstance(policy, RetryPolicy):
        raise ValueError("retry_policy_invalid")
    if receipt_received and not transport_available:
        raise ValueError("receipt_without_transport_is_inconsistent")
    if receipt_received:
        return DeliveryDecision(DeliveryState.DELIVERED, None, attempt_number, "provider_receipt_confirmed", True)
    if permanent_failure:
        return DeliveryDecision(DeliveryState.DEAD_LETTER, None, attempt_number, "permanent_transport_failure")
    if not transport_available:
        return DeliveryDecision(
            DeliveryState.QUEUED_OFFLINE, policy.delay_for_attempt(max(1, attempt_number + 1)),
            attempt_number, "transport_unavailable_no_attempt_consumed"
        )
    consumed = attempt_number + 1
    if consumed >= policy.max_attempts:
        return DeliveryDecision(DeliveryState.DEAD_LETTER, None, consumed, "retry_limit_reached")
    return DeliveryDecision(
        DeliveryState.RETRY_WAIT, policy.delay_for_attempt(consumed),
        consumed, "no_delivery_receipt_retry_scheduled"
    )


class NavigationGateState(str, Enum):
    SAFE_HOLD = "SAFE_HOLD"
    READY_FOR_HUMAN_ENABLE = "READY_FOR_HUMAN_ENABLE"


@dataclass(frozen=True)
class NavigationEvidence:
    sensor_data_fresh: bool
    localization_valid: bool
    obstacle_path_clear: bool
    e_stop_released: bool
    independent_motor_disable_released: bool
    battery_within_operating_limits: bool
    communications_healthy: bool
    operator_enable_present: bool


@dataclass(frozen=True)
class NavigationDecision:
    state: NavigationGateState
    reasons: tuple[str, ...]
    motor_command_authorized: bool = False


def evaluate_navigation_gate(evidence: NavigationEvidence) -> NavigationDecision:
    """Fail closed; even a clear gate never authorizes a motor command."""
    if not isinstance(evidence, NavigationEvidence):
        return NavigationDecision(NavigationGateState.SAFE_HOLD, ("navigation_evidence_invalid",))
    checks = (
        ("sensor_data_stale_or_missing", evidence.sensor_data_fresh),
        ("localization_invalid", evidence.localization_valid),
        ("obstacle_path_not_confirmed_clear", evidence.obstacle_path_clear),
        ("e_stop_not_confirmed_released", evidence.e_stop_released),
        ("independent_motor_disable_not_confirmed_released", evidence.independent_motor_disable_released),
        ("battery_not_within_operating_limits", evidence.battery_within_operating_limits),
        ("communications_unhealthy", evidence.communications_healthy),
        ("operator_enable_missing", evidence.operator_enable_present),
    )
    if any(type(value) is not bool for _, value in checks):
        return NavigationDecision(NavigationGateState.SAFE_HOLD, ("navigation_flags_must_be_boolean",))
    failures = tuple(reason for reason, passed in checks if not passed)
    if failures:
        return NavigationDecision(NavigationGateState.SAFE_HOLD, failures)
    return NavigationDecision(
        NavigationGateState.READY_FOR_HUMAN_ENABLE,
        ("all_software_preconditions_present_physical_interlocks_still_required",),
        False,
    )


@dataclass(frozen=True)
class BatteryLimits:
    minimum_voltage_v: float
    maximum_voltage_v: float
    minimum_temperature_c: float
    maximum_temperature_c: float
    maximum_charge_current_a: float
    minimum_soc_pct: float = 0.0
    maximum_soc_pct: float = 100.0

    def __post_init__(self) -> None:
        values = (
            self.minimum_voltage_v, self.maximum_voltage_v,
            self.minimum_temperature_c, self.maximum_temperature_c,
            self.maximum_charge_current_a, self.minimum_soc_pct, self.maximum_soc_pct,
        )
        if any(isinstance(x, bool) or not isinstance(x, (int, float)) or not _finite_number(x) for x in values):
            raise ValueError("battery_limits_must_be_finite_numbers")
        if self.minimum_voltage_v >= self.maximum_voltage_v:
            raise ValueError("invalid_voltage_limits")
        if self.minimum_temperature_c >= self.maximum_temperature_c:
            raise ValueError("invalid_temperature_limits")
        if self.maximum_charge_current_a <= 0:
            raise ValueError("maximum_charge_current_must_be_positive")
        if not 0 <= self.minimum_soc_pct < self.maximum_soc_pct <= 100:
            raise ValueError("invalid_soc_limits")


@dataclass(frozen=True)
class BatteryTelemetry:
    voltage_v: float
    temperature_c: float
    charge_current_a: float
    state_of_charge_pct: float
    observed_age_seconds: float
    bms_state: str
    bms_fault: bool
    dock_present: bool
    charger_interlock_ok: bool


@dataclass(frozen=True)
class ChargeGateDecision:
    ready_for_independent_interlock: bool
    reasons: tuple[str, ...]
    charge_enable_authorized: bool = False


def evaluate_charge_gate(
    telemetry: BatteryTelemetry,
    *,
    limits: BatteryLimits,
    maximum_observation_age_seconds: float = 10.0,
) -> ChargeGateDecision:
    """Check explicit engineering limits; never energizes or enables a charger."""
    if not isinstance(telemetry, BatteryTelemetry) or not isinstance(limits, BatteryLimits):
        return ChargeGateDecision(False, ("battery_telemetry_or_limits_invalid",))
    numeric = (
        telemetry.voltage_v, telemetry.temperature_c, telemetry.charge_current_a,
        telemetry.state_of_charge_pct, telemetry.observed_age_seconds,
        maximum_observation_age_seconds,
    )
    if any(isinstance(x, bool) or not isinstance(x, (int, float)) or not _finite_number(x) for x in numeric):
        return ChargeGateDecision(False, ("battery_numeric_evidence_invalid",))
    if any(type(x) is not bool for x in (telemetry.bms_fault, telemetry.dock_present, telemetry.charger_interlock_ok)):
        return ChargeGateDecision(False, ("battery_boolean_evidence_invalid",))
    reasons = []
    if telemetry.observed_age_seconds < 0 or telemetry.observed_age_seconds > maximum_observation_age_seconds:
        reasons.append("battery_telemetry_stale_or_future")
    if telemetry.bms_state != "NORMAL":
        reasons.append("bms_state_not_normal")
    if telemetry.bms_fault:
        reasons.append("bms_fault_present")
    if not limits.minimum_voltage_v <= telemetry.voltage_v <= limits.maximum_voltage_v:
        reasons.append("battery_voltage_outside_configured_limits")
    if not limits.minimum_temperature_c <= telemetry.temperature_c <= limits.maximum_temperature_c:
        reasons.append("battery_temperature_outside_configured_limits")
    if not 0 <= telemetry.charge_current_a <= limits.maximum_charge_current_a:
        reasons.append("charge_current_outside_configured_limits")
    if not limits.minimum_soc_pct <= telemetry.state_of_charge_pct <= limits.maximum_soc_pct:
        reasons.append("state_of_charge_outside_configured_limits")
    if not telemetry.dock_present:
        reasons.append("dock_presence_not_confirmed")
    if not telemetry.charger_interlock_ok:
        reasons.append("charger_hardware_interlock_not_confirmed")
    if reasons:
        return ChargeGateDecision(False, tuple(reasons), False)
    return ChargeGateDecision(
        True, ("software_preconditions_met_hardware_bms_and_charger_interlocks_must_decide",), False
    )
