#!/usr/bin/env python3
"""Evidence-gated first-order AI HOME mobility calculator.

Pure Python standard library. Results are engineering estimates, not a safety
case, final motor selection, payload rating, or permission to move a robot.
Static wheel reactions assume a rigid rectangular support and idealized load
sharing. Dynamic load transfer, compliance, floor variation and tolerances are
not included.
"""
from __future__ import annotations

import argparse
import json
import math
from pathlib import Path
from typing import Any


def _number(data: dict[str, Any], key: str, *, minimum: float | None = None,
            maximum: float | None = None, positive: bool = False) -> float:
    value = data.get(key)
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise ValueError(f"{key} must be a finite numeric value; got {value!r}")
    value = float(value)
    if not math.isfinite(value):
        raise ValueError(f"{key} must be finite")
    if positive and value <= 0:
        raise ValueError(f"{key} must be > 0")
    if minimum is not None and value < minimum:
        raise ValueError(f"{key} must be >= {minimum}")
    if maximum is not None and value > maximum:
        raise ValueError(f"{key} must be <= {maximum}")
    return value


def _section(data: dict[str, Any], key: str) -> dict[str, Any]:
    value = data.get(key)
    if not isinstance(value, dict):
        raise ValueError(f"{key} must be an object")
    return value


def calculate(config: dict[str, Any]) -> dict[str, Any]:
    if not isinstance(config, dict):
        raise ValueError("input root must be an object")

    evidence = _section(config, "evidence")
    configuration_id = evidence.get("configuration_id")
    if not isinstance(configuration_id, str) or not configuration_id.strip():
        raise ValueError("evidence.configuration_id is required")
    source_refs = evidence.get("source_refs")
    if not isinstance(source_refs, list) or not source_refs or not all(
        isinstance(item, str) and item.strip() for item in source_refs
    ):
        raise ValueError("evidence.source_refs must contain traceable non-empty references")
    evidence_state = evidence.get("inputs_evidence_state")
    allowed_evidence_states = {"DATASHEET_VERIFIED", "MEASURED", "MIXED_REVIEWED"}
    if not isinstance(evidence_state, str) or evidence_state not in allowed_evidence_states:
        raise ValueError("inputs_evidence_state must be DATASHEET_VERIFIED, MEASURED or MIXED_REVIEWED")

    robot_mass = _number(config, "robot_mass_kg", minimum=0.01, maximum=10.0)
    payload_mass = _number(config, "payload_mass_kg", minimum=0.0)
    total_mass = robot_mass + payload_mass

    geometry = _section(config, "geometry")
    radius = _number(geometry, "wheel_radius_m", positive=True)
    wheelbase = _number(geometry, "wheelbase_m", positive=True)
    track = _number(geometry, "track_width_m", positive=True)
    cg_x = _number(geometry, "cg_offset_x_m")
    cg_y = _number(geometry, "cg_offset_y_m")
    if abs(cg_x) >= track / 2 or abs(cg_y) >= wheelbase / 2:
        raise ValueError("CG projection must lie strictly inside the rectangular support polygon")

    drive = _section(config, "drive")
    driven = drive.get("driven_wheels")
    if isinstance(driven, bool) or not isinstance(driven, int) or driven not in (2, 4):
        raise ValueError("drive.driven_wheels must be integer 2 or 4")
    gear_ratio = _number(drive, "gear_ratio", positive=True)
    efficiency = _number(drive, "drivetrain_efficiency", minimum=0.01, maximum=1.0)

    motion = _section(config, "motion")
    speed = _number(motion, "target_speed_m_s", minimum=0.0)
    accel = _number(motion, "acceleration_m_s2", minimum=0.0)
    grade_deg = _number(motion, "grade_deg", minimum=0.0, maximum=30.0)
    crr = _number(motion, "rolling_resistance_coefficient", minimum=0.0, maximum=1.0)
    latency = _number(motion, "stop_latency_s", minimum=0.0)
    braking = _number(motion, "braking_deceleration_m_s2", positive=True)

    power = _section(config, "power")
    voltage = _number(power, "battery_voltage_v", positive=True)
    usable_wh = _number(power, "usable_energy_wh", minimum=0.0)
    average_w = _number(power, "average_system_power_w", positive=True)

    g = 9.80665
    theta = math.radians(grade_deg)
    weight_n = total_mass * g

    # Static rectangular four-corner support estimate; no dynamic load transfer.
    wheel_reactions: dict[str, float] = {}
    for x_name, sx in (("left", -1), ("right", 1)):
        for y_name, sy in (("rear", -1), ("front", 1)):
            fraction = 0.25 * (1 + sx * cg_x / (track / 2)) * (
                1 + sy * cg_y / (wheelbase / 2)
            )
            wheel_reactions[f"{y_name}_{x_name}_N"] = weight_n * fraction

    required_force = total_mass * accel + total_mass * g * (
        math.sin(theta) + crr * math.cos(theta)
    )
    wheel_torque_nm = required_force * radius / driven
    motor_torque_nm = wheel_torque_nm / (gear_ratio * efficiency)
    wheel_angular_speed_rad_s = speed / radius
    motor_angular_speed_rad_s = wheel_angular_speed_rad_s * gear_ratio
    mechanical_power_w = required_force * speed
    estimated_drive_electrical_power_w = mechanical_power_w / efficiency
    estimated_drive_current_a = estimated_drive_electrical_power_w / voltage
    stopping_distance_m = speed * latency + speed**2 / (2 * braking)
    runtime_h = usable_wh / average_w if average_w > 0 else None

    return {
        "status": "CALCULATED_FIRST_ORDER_ESTIMATE_NOT_VALIDATED",
        "configuration_id": configuration_id,
        "evidence_state": evidence_state,
        "source_refs": source_refs,
        "units": "SI",
        "mass": {
            "robot_mass_kg": robot_mass,
            "payload_mass_kg": payload_mass,
            "supported_total_mass_kg": total_mass,
            "robot_mass_target_band_4_to_6_kg": 4.0 <= robot_mass <= 6.0,
            "robot_mass_ceiling_10_kg": robot_mass <= 10.0,
        },
        "static_wheel_reactions": {
            "assumption": "rigid rectangular support; idealized static load sharing; no dynamic transfer",
            "corner_reaction_n": wheel_reactions,
            "sum_reaction_n": sum(wheel_reactions.values()),
            "weight_n": weight_n,
        },
        "drive_estimate": {
            "required_longitudinal_force_n": required_force,
            "driven_wheels": driven,
            "wheel_torque_per_driven_wheel_nm": wheel_torque_nm,
            "motor_torque_per_driven_motor_nm": motor_torque_nm,
            "wheel_angular_speed_rad_s": wheel_angular_speed_rad_s,
            "motor_angular_speed_rad_s": motor_angular_speed_rad_s,
            "mechanical_drive_power_w": mechanical_power_w,
            "estimated_drive_electrical_power_w": estimated_drive_electrical_power_w,
            "estimated_drive_current_a_at_configured_voltage": estimated_drive_current_a,
        },
        "stopping_estimate": {
            "distance_m": stopping_distance_m,
            "assumption": "constant deceleration after configured latency; level-floor simplified model",
        },
        "energy_estimate": {
            "usable_energy_wh": usable_wh,
            "average_system_power_w": average_w,
            "runtime_h": runtime_h,
            "runtime_is_estimate_only": True,
        },
        "limitations": [
            "Not a motor, gearbox, wheel, battery or driver selection.",
            "No manufacturer torque-speed curve, thermal derating or transient current envelope is checked.",
            "Static wheel reactions omit dynamic load transfer, chassis flexibility, uneven floors and suspension compliance.",
            "Traction, turning scrub, wheel slip, braking hardware, tire-floor friction and slope stability are not validated.",
            "Stopping result omits measured sensor/controller/driver/mechanical response and must be physically tested.",
            "Power/current results are first-order estimates; battery voltage sag, conversion losses outside configured efficiency, wiring and BMS limits are not validated.",
            "No safety certification, payload rating, manufacturing release or movement authorization is created.",
        ],
        "release_disposition": "HOLD_FOR_ENGINEERING_REVIEW_AND_CONTROLLED_TEST",
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input_json", type=Path)
    parser.add_argument("--output", type=Path, default=Path("ai_home_mobility_calculation.json"))
    args = parser.parse_args()
    try:
        config = json.loads(args.input_json.read_text(encoding="utf-8"))
        result = calculate(config)
    except (OSError, json.JSONDecodeError, ValueError) as exc:
        parser.error(str(exc))
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"status": result["status"], "output": str(args.output),
                      "release_disposition": result["release_disposition"]}, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
