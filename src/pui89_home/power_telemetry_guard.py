"""Fail-closed power telemetry evaluator for AI HOME software simulation.

No thresholds are built in. Limits must come from exact approved component
datasheets and reviewed design calculations. This module does not control a
battery, BMS, charger, power switch or thermal protection circuit.
"""
from __future__ import annotations

import math
from dataclasses import dataclass


@dataclass(frozen=True)
class PowerLimits:
    min_pack_voltage_v: float
    max_pack_voltage_v: float
    max_charge_current_a: float
    max_discharge_current_a: float
    min_cell_voltage_v: float
    max_cell_voltage_v: float
    max_cell_imbalance_v: float
    max_battery_temp_c: float
    max_electronics_temp_c: float
    evidence_status: str
    evidence_ref: str


@dataclass(frozen=True)
class PowerReadings:
    pack_voltage_v: float
    charge_current_a: float
    discharge_current_a: float
    cell_voltages_v: tuple[float, ...]
    battery_temp_c: float
    electronics_temp_c: float
    bms_healthy: bool
    charger_connected: bool
    charge_interlock_ok: bool
    telemetry_fresh: bool


@dataclass(frozen=True)
class PowerAssessment:
    state: str
    reasons: tuple[str, ...]
    power_enable_authority: bool
    charge_enable_authority: bool
    evidence_class: str


def _finite_number(value: object) -> bool:
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        return False
    try:
        return math.isfinite(float(value))
    except (OverflowError, TypeError, ValueError):
        return False


def _valid_limits(limits: PowerLimits) -> bool:
    numeric = (
        limits.min_pack_voltage_v,
        limits.max_pack_voltage_v,
        limits.max_charge_current_a,
        limits.max_discharge_current_a,
        limits.min_cell_voltage_v,
        limits.max_cell_voltage_v,
        limits.max_cell_imbalance_v,
        limits.max_battery_temp_c,
        limits.max_electronics_temp_c,
    )
    if not all(_finite_number(value) for value in numeric):
        return False
    if limits.min_pack_voltage_v <= 0 or limits.max_pack_voltage_v <= limits.min_pack_voltage_v:
        return False
    if limits.max_charge_current_a < 0 or limits.max_discharge_current_a < 0:
        return False
    if limits.min_cell_voltage_v <= 0 or limits.max_cell_voltage_v <= limits.min_cell_voltage_v:
        return False
    if limits.max_cell_imbalance_v < 0:
        return False
    return (
        isinstance(limits.evidence_status, str)
        and limits.evidence_status in ("APPROVED", "SYNTHETIC_TEST_ONLY")
        and isinstance(limits.evidence_ref, str)
        and bool(limits.evidence_ref.strip())
    )


def evaluate_power_telemetry(
    readings: PowerReadings,
    limits: PowerLimits,
) -> PowerAssessment:
    """Check supplied telemetry against explicit limits; never authorise power."""
    denied = (False, False)
    if not isinstance(readings, PowerReadings) or not isinstance(limits, PowerLimits):
        return PowerAssessment("HOLD", ("invalid_power_input_objects",), *denied, "NOT_VERIFIED")

    if not _valid_limits(limits):
        return PowerAssessment("HOLD", ("limits_missing_invalid_or_unsupported_evidence",), *denied, "NOT_VERIFIED")

    scalar_readings = (
        readings.pack_voltage_v,
        readings.charge_current_a,
        readings.discharge_current_a,
        readings.battery_temp_c,
        readings.electronics_temp_c,
    )
    if not all(_finite_number(value) for value in scalar_readings):
        return PowerAssessment("HOLD", ("telemetry_missing_or_non_finite",), *denied, "NOT_VERIFIED")
    if not isinstance(readings.cell_voltages_v, tuple) or not readings.cell_voltages_v:
        return PowerAssessment("HOLD", ("cell_voltage_vector_missing",), *denied, "NOT_VERIFIED")
    if not all(_finite_number(value) for value in readings.cell_voltages_v):
        return PowerAssessment("HOLD", ("cell_voltage_vector_invalid",), *denied, "NOT_VERIFIED")
    if any(not isinstance(value, bool) for value in (
        readings.bms_healthy,
        readings.charger_connected,
        readings.charge_interlock_ok,
        readings.telemetry_fresh,
    )):
        return PowerAssessment("HOLD", ("power_status_boolean_unknown",), *denied, "NOT_VERIFIED")

    reasons = []
    if not readings.telemetry_fresh:
        reasons.append("power_telemetry_stale")
    if not readings.bms_healthy:
        reasons.append("bms_unhealthy")
    if readings.charge_current_a < 0 or readings.discharge_current_a < 0:
        reasons.append("current_sign_invalid")
    if readings.charge_current_a > 0 and readings.discharge_current_a > 0:
        reasons.append("charge_and_discharge_current_conflict")
    if readings.charge_current_a > 0 and not readings.charger_connected:
        reasons.append("charging_current_without_charger_connection")
    if readings.pack_voltage_v < limits.min_pack_voltage_v:
        reasons.append("pack_undervoltage")
    if readings.pack_voltage_v > limits.max_pack_voltage_v:
        reasons.append("pack_overvoltage")
    if readings.charge_current_a > limits.max_charge_current_a:
        reasons.append("charge_overcurrent")
    if readings.discharge_current_a > limits.max_discharge_current_a:
        reasons.append("discharge_overcurrent")
    if any(value < limits.min_cell_voltage_v for value in readings.cell_voltages_v):
        reasons.append("cell_undervoltage")
    if any(value > limits.max_cell_voltage_v for value in readings.cell_voltages_v):
        reasons.append("cell_overvoltage")
    try:
        cell_imbalance = max(readings.cell_voltages_v) - min(readings.cell_voltages_v)
    except (OverflowError, ValueError):
        return PowerAssessment("HOLD", ("cell_imbalance_out_of_numeric_range",), *denied, "NOT_VERIFIED")
    if not _finite_number(cell_imbalance):
        return PowerAssessment("HOLD", ("cell_imbalance_out_of_numeric_range",), *denied, "NOT_VERIFIED")
    if cell_imbalance > limits.max_cell_imbalance_v:
        reasons.append("cell_imbalance_exceeded")
    if readings.battery_temp_c > limits.max_battery_temp_c:
        reasons.append("battery_overtemperature")
    if readings.electronics_temp_c > limits.max_electronics_temp_c:
        reasons.append("electronics_overtemperature")
    if readings.charger_connected and not readings.charge_interlock_ok:
        reasons.append("charge_interlock_not_confirmed")

    if reasons:
        return PowerAssessment(
            "FAULT_HOLD",
            tuple(reasons),
            *denied,
            "SIMULATED_FAULT" if limits.evidence_status == "SYNTHETIC_TEST_ONLY" else "TELEMETRY_FAULT_REQUIRES_REVIEW",
        )

    if limits.evidence_status == "SYNTHETIC_TEST_ONLY":
        return PowerAssessment(
            "SIMULATION_ONLY",
            ("synthetic_limits_and_readings_not_hardware_evidence",),
            *denied,
            "SOFTWARE_SIMULATION_ONLY",
        )

    return PowerAssessment(
        "WITHIN_LIMITS_NOT_SAFETY_CERTIFIED",
        ("supplied_limits_and_telemetry_within_bounds", "hardware_protection_not_verified"),
        *denied,
        "SOFTWARE_CHECK_ONLY",
    )
