#!/usr/bin/env python3
"""Input-driven AI HOME drive/stopping screening calculator. SI units only.
Not a component approval, structural analysis, brake certification or test result.
"""
from dataclasses import dataclass, asdict
from math import pi
import json
from pathlib import Path

@dataclass(frozen=True)
class Inputs:
    mass_kg: float
    wheel_radius_m: float
    driven_wheels: int
    total_wheels: int
    max_speed_m_s: float
    acceleration_m_s2: float
    grade_percent: float
    rolling_resistance_coefficient: float
    drivetrain_efficiency: float
    design_factor: float
    stop_time_s: float
    gravity_m_s2: float = 9.80665

    def validate(self):
        for key in ("mass_kg", "wheel_radius_m", "max_speed_m_s", "acceleration_m_s2", "design_factor", "stop_time_s", "gravity_m_s2"):
            if getattr(self, key) <= 0:
                raise ValueError(f"{key} must be > 0")
        if not (1 <= self.driven_wheels <= self.total_wheels):
            raise ValueError("driven_wheels must be between 1 and total_wheels")
        if self.grade_percent < 0 or self.rolling_resistance_coefficient < 0:
            raise ValueError("grade_percent and rolling_resistance_coefficient must be >= 0")
        if not (0 < self.drivetrain_efficiency <= 1):
            raise ValueError("drivetrain_efficiency must be in (0, 1]")

def calculate(i: Inputs) -> dict:
    i.validate()
    g = i.gravity_m_s2
    fg = i.mass_kg * g * (i.grade_percent / 100.0)
    fr = i.rolling_resistance_coefficient * i.mass_kg * g
    fa = i.mass_kg * i.acceleration_m_s2
    ft = fg + fr + fa
    tw = ft * i.wheel_radius_m
    rpm = i.max_speed_m_s / (2*pi*i.wheel_radius_m) * 60
    power = ft * i.max_speed_m_s
    decel = i.max_speed_m_s / i.stop_time_s
    return {
        "status": "SCREENING_ONLY_NOT_COMPONENT_APPROVAL",
        "inputs_SI": asdict(i),
        "tractive_force_N": ft,
        "wheel_torque_total_Nm": tw,
        "required_output_torque_per_driven_wheel_Nm": tw / i.driven_wheels * i.design_factor / i.drivetrain_efficiency,
        "wheel_speed_rpm_at_max_speed": rpm,
        "mechanical_drive_power_W": power,
        "motor_input_power_estimate_W": power * i.design_factor / i.drivetrain_efficiency,
        "ideal_constant_deceleration_m_s2": decel,
        "ideal_stop_distance_m_excludes_delays_and_floor_limits": i.max_speed_m_s * i.stop_time_s / 2,
        "ideal_brake_force_total_N_excludes_floor_limits": i.mass_kg * decel * i.design_factor,
        "mandatory_review": ["motor continuous/peak torque and thermal duty", "gearbox ratings and efficiency", "wheel traction and floor friction", "independent brake or motor-disable safe state", "controller latency and brake build-up", "battery sag and peak current", "measured stopping tests", "stability and wheel unloading", "approved operating domain"]
    }

if __name__ == "__main__":
    import argparse
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("input_json", type=Path)
    p.add_argument("--output", type=Path)
    a = p.parse_args()
    result = calculate(Inputs(**json.loads(a.input_json.read_text(encoding="utf-8"))))
    rendered = json.dumps(result, indent=2)
    if a.output:
        a.output.write_text(rendered + "\n", encoding="utf-8")
    print(rendered)
