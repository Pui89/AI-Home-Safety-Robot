"""Measured-input power and runtime arithmetic; estimates are not runtime validation."""
from dataclasses import dataclass
import math


@dataclass(frozen=True)
class Load:
    name: str
    power_w: float
    duty_fraction: float


@dataclass(frozen=True)
class PowerBudget:
    average_load_w: float
    nominal_energy_wh: float
    estimated_usable_energy_wh: float
    estimated_runtime_hours: float


def calculate_power_budget(
    loads: list[Load],
    nominal_voltage_v: float,
    capacity_ah: float,
    usable_energy_fraction: float,
    conversion_efficiency: float,
) -> PowerBudget:
    if not isinstance(loads, list) or not loads:
        raise ValueError("loads must be a non-empty list")
    average = 0.0
    for item in loads:
        if not isinstance(item, Load) or not isinstance(item.name, str) or not item.name.strip():
            raise ValueError("each load needs a non-empty name")
        power = _number("power_w", item.power_w, 0)
        duty = _number("duty_fraction", item.duty_fraction, 0)
        if duty > 1:
            raise ValueError("duty_fraction must be <= 1")
        average += power * duty
    voltage = _number("nominal_voltage_v", nominal_voltage_v, 0, strict=True)
    capacity = _number("capacity_ah", capacity_ah, 0, strict=True)
    usable = _number("usable_energy_fraction", usable_energy_fraction, 0, strict=True)
    efficiency = _number("conversion_efficiency", conversion_efficiency, 0, strict=True)
    if usable > 1 or efficiency > 1:
        raise ValueError("usable fraction and efficiency must be <= 1")
    nominal = voltage * capacity
    usable_wh = nominal * usable * efficiency
    if average <= 0:
        raise ValueError("average_load_w must be positive")
    return PowerBudget(average, nominal, usable_wh, usable_wh / average)


def _number(name: str, value: float, minimum: float, *, strict: bool = False) -> float:
    if isinstance(value, bool) or not isinstance(value, (int, float)) or not math.isfinite(value):
        raise ValueError(f"{name} must be a finite number")
    value = float(value)
    if value <= minimum if strict else value < minimum:
        raise ValueError(f"{name} is outside its permitted range")
    return value
