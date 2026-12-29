"""AI HOME drive topology/ratio screening. Screening only; never a motor selection."""
from dataclasses import dataclass
import math

G = 9.80665

@dataclass(frozen=True)
class DriveCase:
    mass_kg: float = 6.0
    wheel_radius_m: float = 0.038
    driven_wheels: int = 2
    speed_mps: float = 0.30
    acceleration_mps2: float = 0.20
    grade_fraction: float = 0.05
    crr: float = 0.02
    drivetrain_efficiency: float = 0.75
    design_factor: float = 1.50

def screen(case: DriveCase, motor_nominal_rpm: float, motor_nominal_torque_nm: float,
           ratio: float, gearbox_efficiency: float = 0.75,
           gearbox_continuous_limit_nm: float = 0.35) -> dict:
    vals = (case.mass_kg, case.wheel_radius_m, case.speed_mps,
            case.acceleration_mps2, case.grade_fraction, case.crr,
            case.drivetrain_efficiency, case.design_factor, motor_nominal_rpm,
            motor_nominal_torque_nm, ratio, gearbox_efficiency,
            gearbox_continuous_limit_nm)
    if not all(math.isfinite(v) for v in vals):
        raise ValueError("all inputs must be finite")
    if case.mass_kg <= 0 or case.wheel_radius_m <= 0 or case.speed_mps < 0:
        raise ValueError("mass/radius must be positive and speed non-negative")
    if case.acceleration_mps2 < 0 or case.grade_fraction < 0 or case.crr < 0:
        raise ValueError("acceleration, grade and Crr must be non-negative")
    if case.driven_wheels not in (2, 4):
        raise ValueError("driven_wheels must be 2 or 4")
    if not 0 < case.drivetrain_efficiency <= 1 or not 0 < gearbox_efficiency <= 1:
        raise ValueError("efficiencies must be in (0, 1]")
    if case.design_factor < 1 or ratio <= 0 or motor_nominal_rpm <= 0:
        raise ValueError("factor, ratio and motor rpm invalid")
    if motor_nominal_torque_nm <= 0 or gearbox_continuous_limit_nm <= 0:
        raise ValueError("torque values must be positive")

    # Low-slope screening approximation: grade fraction approximates sin(theta).
    tractive_force_n = case.mass_kg * G * (case.grade_fraction + case.crr) + case.mass_kg * case.acceleration_mps2
    total_wheel_torque_nm = tractive_force_n * case.wheel_radius_m
    required_per_motor_nm = (total_wheel_torque_nm / case.driven_wheels
                             * case.design_factor / case.drivetrain_efficiency)
    available_per_motor_nm = motor_nominal_torque_nm * ratio * gearbox_efficiency
    gearbox_limited_available_nm = min(available_per_motor_nm, gearbox_continuous_limit_nm)
    wheel_rpm = motor_nominal_rpm / ratio
    attainable_speed_mps = wheel_rpm * 2 * math.pi * case.wheel_radius_m / 60
    return {
        "tractive_force_n": tractive_force_n,
        "required_per_motor_nm": required_per_motor_nm,
        "available_per_motor_nm_before_gearbox_limit": available_per_motor_nm,
        "gearbox_limited_available_nm": gearbox_limited_available_nm,
        "torque_margin_ratio": gearbox_limited_available_nm / required_per_motor_nm,
        "wheel_rpm": wheel_rpm,
        "nominal_speed_mps": attainable_speed_mps,
        "meets_torque_screen": gearbox_limited_available_nm >= required_per_motor_nm,
        "meets_speed_cap": attainable_speed_mps <= case.speed_mps * 1.02,
    }

def topology_sweep():
    rows = []
    for n in (2, 4):
        for ratio in (50, 62, 75, 100, 125, 150, 186):
            c = DriveCase(driven_wheels=n)
            r = screen(c, 3760, 0.00536, ratio)
            rows.append({"driven_wheels": n, "ratio_assumption": ratio, **r})
    return rows

if __name__ == "__main__":
    for row in topology_sweep():
        print(row)
