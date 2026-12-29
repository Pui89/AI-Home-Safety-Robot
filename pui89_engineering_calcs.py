"""AI HOME preliminary engineering calculators. SI units; design aid only."""
import math

G = 9.80665


def _positive(name, value, allow_zero=False):
    # bool is a subclass of int in Python; reject it explicitly for engineering inputs.
    if isinstance(value, bool) or not isinstance(value, (int, float)) or not math.isfinite(value):
        raise ValueError(f"{name} must be a finite number")
    if value < 0 or (value == 0 and not allow_zero):
        qualifier = "non-negative" if allow_zero else "positive"
        raise ValueError(f"{name} must be {qualifier}")
    return float(value)


def floor_robot_count(area_m2, coverage_m2_per_robot=150.0):
    area = _positive("area_m2", area_m2)
    coverage = _positive("coverage_m2_per_robot", coverage_m2_per_robot)
    return math.ceil(area / coverage)


def traction_force_n(mass_kg, slope_deg=0.0, rolling_resistance=0.03):
    mass = _positive("mass_kg", mass_kg)
    rolling = _positive("rolling_resistance", rolling_resistance, allow_zero=True)
    if isinstance(slope_deg, bool) or not isinstance(slope_deg, (int, float)) or not math.isfinite(slope_deg):
        raise ValueError("slope_deg must be a finite number")
    slope = float(slope_deg)
    if not -90 < slope < 90:
        raise ValueError("slope_deg must be between -90 and 90")
    angle = math.radians(slope)
    return mass * G * (math.sin(angle) + rolling * math.cos(angle))


def wheel_torque_nm(
    mass_kg,
    wheel_radius_m,
    driven_wheels,
    slope_deg=0.0,
    rolling_resistance=0.03,
    drivetrain_efficiency=0.8,
):
    radius = _positive("wheel_radius_m", wheel_radius_m)
    if isinstance(driven_wheels, bool) or not isinstance(driven_wheels, int) or driven_wheels <= 0:
        raise ValueError("driven_wheels must be a positive integer")
    efficiency = _positive("drivetrain_efficiency", drivetrain_efficiency)
    if efficiency > 1:
        raise ValueError("drivetrain_efficiency must be <= 1")
    return (
        traction_force_n(mass_kg, slope_deg, rolling_resistance)
        * radius
        / (driven_wheels * efficiency)
    )


def braking_distance_m(speed_m_s, deceleration_m_s2):
    speed = _positive("speed_m_s", speed_m_s, allow_zero=True)
    deceleration = _positive("deceleration_m_s2", deceleration_m_s2)
    return speed * speed / (2 * deceleration)


def estimated_runtime_h(battery_wh, usable_fraction, system_efficiency, average_power_w):
    energy = _positive("battery_wh", battery_wh)
    usable = _positive("usable_fraction", usable_fraction)
    efficiency = _positive("system_efficiency", system_efficiency)
    power = _positive("average_power_w", average_power_w)
    if usable > 1 or efficiency > 1:
        raise ValueError("fractions must be <= 1")
    return energy * usable * efficiency / power
