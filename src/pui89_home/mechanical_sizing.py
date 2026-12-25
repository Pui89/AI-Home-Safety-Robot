"""Input-driven first-order mechanical sizing; not a safety or design approval tool."""
from dataclasses import dataclass
import math


@dataclass(frozen=True)
class StabilityResult:
    lateral_margin_m: float
    longitudinal_margin_m: float
    lateral_tip_angle_deg: float
    longitudinal_tip_angle_deg: float
    stable_projection: bool


def _finite_number(name: str, value: float, *, minimum: float | None = None,
                   strict: bool = False) -> float:
    if isinstance(value, bool) or not isinstance(value, (int, float)) or not math.isfinite(value):
        raise ValueError(f"{name} must be a finite number")
    value = float(value)
    if minimum is not None and (value <= minimum if strict else value < minimum):
        op = ">" if strict else ">="
        raise ValueError(f"{name} must be {op} {minimum}")
    return value


def estimate_static_stability(
    support_track_m: float,
    support_wheelbase_m: float,
    cg_height_m: float,
    cg_lateral_offset_m: float,
    cg_longitudinal_offset_m: float,
) -> StabilityResult:
    """Rectangular support-polygon screening using a level-floor CG projection.

    Excludes suspension compliance, wheel lift, dynamic acceleration, slopes,
    payload motion, floor irregularities and structural deformation.
    """
    track = _finite_number("support_track_m", support_track_m, minimum=0, strict=True)
    wheelbase = _finite_number("support_wheelbase_m", support_wheelbase_m, minimum=0, strict=True)
    height = _finite_number("cg_height_m", cg_height_m, minimum=0, strict=True)
    lat = abs(_finite_number("cg_lateral_offset_m", cg_lateral_offset_m))
    lon = abs(_finite_number("cg_longitudinal_offset_m", cg_longitudinal_offset_m))
    lat_margin = track / 2 - lat
    lon_margin = wheelbase / 2 - lon
    return StabilityResult(
        lateral_margin_m=lat_margin,
        longitudinal_margin_m=lon_margin,
        lateral_tip_angle_deg=math.degrees(math.atan(max(0.0, lat_margin) / height)),
        longitudinal_tip_angle_deg=math.degrees(math.atan(max(0.0, lon_margin) / height)),
        stable_projection=lat_margin > 0 and lon_margin > 0,
    )


def estimate_wheel_torque_nm(
    total_mass_kg: float,
    wheel_radius_m: float,
    driven_wheel_count: int,
    grade_angle_deg: float,
    rolling_resistance_coefficient: float,
    target_acceleration_mps2: float,
    drivetrain_efficiency: float,
) -> float:
    """First-order per-driven-wheel torque; excludes transient and safety factors."""
    mass = _finite_number("total_mass_kg", total_mass_kg, minimum=0, strict=True)
    radius = _finite_number("wheel_radius_m", wheel_radius_m, minimum=0, strict=True)
    if isinstance(driven_wheel_count, bool) or not isinstance(driven_wheel_count, int) or driven_wheel_count < 1:
        raise ValueError("driven_wheel_count must be a positive integer")
    grade = _finite_number("grade_angle_deg", grade_angle_deg)
    if not -45 <= grade <= 45:
        raise ValueError("grade_angle_deg outside screening range [-45, 45]")
    crr = _finite_number("rolling_resistance_coefficient", rolling_resistance_coefficient, minimum=0)
    accel = _finite_number("target_acceleration_mps2", target_acceleration_mps2, minimum=0)
    efficiency = _finite_number("drivetrain_efficiency", drivetrain_efficiency, minimum=0, strict=True)
    if efficiency > 1:
        raise ValueError("drivetrain_efficiency must be <= 1")
    theta = math.radians(grade)
    force_n = mass * (9.80665 * (math.sin(theta) + crr * math.cos(theta)) + accel)
    if force_n <= 0:
        raise ValueError("calculated tractive force must be positive")
    return force_n * radius / (driven_wheel_count * efficiency)
