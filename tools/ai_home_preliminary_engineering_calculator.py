#!/usr/bin/env python3
"""Evidence-input-only AI HOME sizing calculator.

This is a transparent preliminary calculator, not a component selector,
safety analysis, validated simulation, or manufacturing approval. Every
engineering input is mandatory; no hidden design defaults are applied.
"""
from __future__ import annotations

import argparse
import json
import math
from typing import Any

G = 9.80665


def _number(data: dict[str, Any], key: str, *, minimum: float | None = None,
            exclusive_minimum: float | None = None) -> float:
    if key not in data or isinstance(data[key], bool):
        raise ValueError(f"missing or invalid required input: {key}")
    try:
        value = float(data[key])
    except (TypeError, ValueError) as exc:
        raise ValueError(f"input {key} must be numeric") from exc
    if not math.isfinite(value):
        raise ValueError(f"input {key} must be finite")
    if minimum is not None and value < minimum:
        raise ValueError(f"input {key} must be >= {minimum}")
    if exclusive_minimum is not None and value <= exclusive_minimum:
        raise ValueError(f"input {key} must be > {exclusive_minimum}")
    return value


def calculate(data: dict[str, Any]) -> dict[str, Any]:
    """Calculate transparent first-order drive, stop and energy estimates."""
    if not isinstance(data, dict):
        raise ValueError("input must be a JSON object")

    mass = _number(data, "mass_kg", exclusive_minimum=0)
    grade_pct = _number(data, "grade_percent")
    crr = _number(data, "rolling_resistance_coefficient", minimum=0)
    radius = _number(data, "loaded_wheel_radius_m", exclusive_minimum=0)
    driven = _number(data, "driven_wheels", minimum=1)
    if not driven.is_integer() or driven > 4:
        raise ValueError("driven_wheels must be an integer from 1 to 4")
    efficiency = _number(data, "drivetrain_efficiency", exclusive_minimum=0)
    if efficiency > 1:
        raise ValueError("drivetrain_efficiency must be <= 1")
    acceleration = _number(data, "target_acceleration_mps2", minimum=0)
    speed = _number(data, "test_speed_mps", minimum=0)
    latency = _number(data, "total_stop_latency_s", minimum=0)
    brake_decel = _number(data, "braking_deceleration_mps2", exclusive_minimum=0)
    torque_margin = _number(data, "torque_margin_factor", exclusive_minimum=0)
    voltage = _number(data, "battery_nominal_voltage_v", exclusive_minimum=0)
    capacity = _number(data, "battery_capacity_ah", exclusive_minimum=0)
    usable_fraction = _number(data, "battery_usable_fraction", exclusive_minimum=0)
    if usable_fraction > 1:
        raise ValueError("battery_usable_fraction must be <= 1")
    average_power = _number(data, "average_system_power_w", exclusive_minimum=0)

    theta = math.atan(grade_pct / 100.0)
    gravity_and_rolling = mass * G * (math.sin(theta) + crr * math.cos(theta))
    inertial = mass * acceleration
    signed_force = gravity_and_rolling + inertial
    drive_force = max(0.0, signed_force)
    wheel_torque = drive_force * radius / (driven * efficiency)
    nominal_energy = voltage * capacity
    usable_energy = nominal_energy * usable_fraction

    return {
        "status": "PRELIMINARY_MODEL_ONLY",
        "release_authorized": False,
        "inputs_echo": dict(data),
        "drive": {
            "grade_angle_deg": math.degrees(theta),
            "gravity_and_rolling_force_n": gravity_and_rolling,
            "acceleration_force_n": inertial,
            "signed_tractive_force_n": signed_force,
            "nonnegative_drive_force_n": drive_force,
            "wheel_torque_each_nm_before_margin": wheel_torque,
            "wheel_torque_each_nm_with_user_margin": wheel_torque * torque_margin,
            "torque_margin_factor": torque_margin,
        },
        "stopping": {
            "latency_distance_m": speed * latency,
            "braking_distance_m": speed * speed / (2.0 * brake_decel),
            "total_idealized_stopping_distance_m": speed * latency + speed * speed / (2.0 * brake_decel),
        },
        "energy": {
            "nominal_energy_wh": nominal_energy,
            "usable_energy_wh_from_user_fraction": usable_energy,
            "idealized_runtime_h_at_user_average_power": usable_energy / average_power,
        },
        "limitations": [
            "First-order equations only; no validated duty cycle, traction, tyre deformation, motor curve, gearbox map or controller dynamics.",
            "Braking deceleration and stop latency are user-supplied inputs, not proven hardware performance.",
            "Battery usable fraction and average system power are user-supplied estimates until measured.",
            "Does not check thermal limits, stability, structural strength, current limits, battery safety, EMC, regulatory compliance or Non-China provenance.",
            "No result selects or approves a component, payload, operating envelope, test limit or manufacturing design.",
            "All outputs require source evidence, independent engineering review and controlled verification."
        ],
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input_json", help="Path to a JSON file containing every required input")
    parser.add_argument("--output", help="Optional output JSON path")
    args = parser.parse_args()
    with open(args.input_json, encoding="utf-8") as stream:
        result = calculate(json.load(stream))
    rendered = json.dumps(result, indent=2, sort_keys=True)
    if args.output:
        with open(args.output, "w", encoding="utf-8") as stream:
            stream.write(rendered + "\n")
    else:
        print(rendered)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
