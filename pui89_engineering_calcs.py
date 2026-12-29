"""AI HOME preliminary engineering calculators. SI units; design aid only."""
import math
G = 9.80665
def _positive(name, value, allow_zero=False):
    if not isinstance(value, (int, float)) or not math.isfinite(value):
        raise ValueError(f"{name} must be a finite number")
    if value < 0 or (value == 0 and not allow_zero):
        raise ValueError(f"{name} must be {'non-negative' if allow_zero else 'positive'}")
    return float(value)
def floor_robot_count(area_m2, coverage_m2_per_robot=150.0):
    area = _positive("area_m2", area_m2)
    coverage = _positive("coverage_m2_per_robot", coverage_m2_per_robot)
    return math.ceil(area / coverage)
def traction_force_n(mass_kg, slope_deg=0.0, rolling_resistance=0.03):
    m = _positive("mass_kg", mass_kg); mu = _positive("rolling_resistance", rolling_resistance, True)
    if not isinstance(slope_deg, (int,float)) or not -90 < slope_deg < 90: raise ValueError("slope_deg must be between -90 and 90")
    a = math.radians(slope_deg)
    return m * G * (math.sin(a) + mu * math.cos(a))
def wheel_torque_nm(mass_kg, wheel_radius_m, driven_wheels, slope_deg=0.0, rolling_resistance=0.03, drivetrain_efficiency=0.8):
    r = _positive("wheel_radius_m", wheel_radius_m); n = _positive("driven_wheels", driven_wheels)
    eta = _positive("drivetrain_efficiency", drivetrain_efficiency)
    if eta > 1: raise ValueError("drivetrain_efficiency must be <= 1")
    return traction_force_n(mass_kg, slope_deg, rolling_resistance) * r / (n * eta)
def braking_distance_m(speed_m_s, deceleration_m_s2):
    v = _positive("speed_m_s", speed_m_s, True); a = _positive("deceleration_m_s2", deceleration_m_s2)
    return v*v/(2*a)
def estimated_runtime_h(battery_wh, usable_fraction, system_efficiency, average_power_w):
    e = _positive("battery_wh", battery_wh); f = _positive("usable_fraction", usable_fraction); eta = _positive("system_efficiency", system_efficiency); p = _positive("average_power_w", average_power_w)
    if f > 1 or eta > 1: raise ValueError("fractions must be <= 1")
    return e*f*eta/p
