"""Preliminary AI HOME mechanics calculators.

These functions are calculation utilities, not a design approval. Inputs in unit tests
are synthetic. Do not use outputs as hardware ratings or safety evidence.
"""
from math import cos, isfinite, radians, sin
from typing import Iterable, Mapping

G_M_S2 = 9.80665
RESULT_CLASS = "SYNTHETIC_OR_UNVERIFIED_INPUTS_NOT_FOR_DESIGN_RELEASE"

def _positive(name, value, allow_zero=False):
    value = float(value)
    if not isfinite(value) or (value < 0 if allow_zero else value <= 0):
        raise ValueError(f"{name} must be {'non-negative' if allow_zero else 'positive'} and finite")
    return value

def mass_properties(items: Iterable[Mapping]):
    """Return total mass and CG from item masses and coordinates in mm."""
    rows = list(items)
    if not rows:
        raise ValueError("at least one mass item is required")
    total = 0.0
    moments = [0.0, 0.0, 0.0]
    for item in rows:
        mass = _positive("mass_kg", item["mass_kg"])
        xyz = item["position_mm"]
        if len(xyz) != 3 or not all(isfinite(float(v)) for v in xyz):
            raise ValueError("position_mm must contain three finite coordinates")
        total += mass
        for i in range(3):
            moments[i] += mass * float(xyz[i])
    return {
        "status": RESULT_CLASS,
        "total_mass_kg": total,
        "cog_mm": [m / total for m in moments],
        "item_count": len(rows),
    }

def drive_torque_required(mass_kg, slope_deg, acceleration_m_s2,
                          rolling_resistance_coefficient, wheel_radius_m,
                          driven_wheels, drivetrain_efficiency=1.0):
    """Idealized steady force/torque estimate; excludes transients and detailed losses."""
    mass = _positive("mass_kg", mass_kg)
    radius = _positive("wheel_radius_m", wheel_radius_m)
    if isinstance(driven_wheels, bool):
        raise ValueError("driven_wheels must be a positive integer")
    try:
        n_value = float(driven_wheels)
    except (TypeError, ValueError):
        raise ValueError("driven_wheels must be a positive integer")
    if not isfinite(n_value) or not n_value.is_integer() or n_value <= 0:
        raise ValueError("driven_wheels must be a positive integer")
    n = int(n_value)
    slope = float(slope_deg)
    accel = float(acceleration_m_s2)
    crr = _positive("rolling_resistance_coefficient", rolling_resistance_coefficient, True)
    eff = _positive("drivetrain_efficiency", drivetrain_efficiency)
    if not isfinite(slope) or abs(slope) >= 90 or not isfinite(accel) or eff > 1:
        raise ValueError("invalid slope, acceleration or efficiency")
    theta = radians(slope)
    force = mass * (G_M_S2 * sin(theta) + accel + crr * G_M_S2 * cos(theta))
    force = max(0.0, force)
    total_wheel_torque = force * radius / eff
    return {
        "status": RESULT_CLASS,
        "required_tractive_force_N": force,
        "total_wheel_torque_Nm": total_wheel_torque,
        "torque_per_driven_wheel_Nm": total_wheel_torque / n,
        "assumptions": "Rigid-body idealization; no verified motor curve, wheel traction, duty or thermal limits.",
    }

def braking_distance(speed_m_s, deceleration_m_s2, control_latency_s=0.0):
    """Idealized distance including constant control latency before constant deceleration."""
    speed = _positive("speed_m_s", speed_m_s, True)
    decel = _positive("deceleration_m_s2", deceleration_m_s2)
    latency = _positive("control_latency_s", control_latency_s, True)
    return {
        "status": RESULT_CLASS,
        "latency_distance_m": speed * latency,
        "braking_distance_m": speed * speed / (2.0 * decel),
        "total_stopping_distance_m": speed * latency + speed * speed / (2.0 * decel),
        "assumptions": "Constant deceleration after latency; not an E-stop or safety validation.",
    }

def rectangular_support_tip_threshold(half_width_mm, half_depth_mm,
                                      cog_x_mm, cog_y_mm, cog_z_mm):
    """Static rectangular support-polygon edge margins and ideal horizontal tip threshold."""
    hx = _positive("half_width_mm", half_width_mm)
    hy = _positive("half_depth_mm", half_depth_mm)
    z = _positive("cog_z_mm", cog_z_mm)
    x, y = float(cog_x_mm), float(cog_y_mm)
    if not isfinite(x) or not isfinite(y):
        raise ValueError("CoG X/Y must be finite")
    mx, my = hx - abs(x), hy - abs(y)
    min_margin = min(mx, my)
    return {
        "status": RESULT_CLASS,
        "inside_support_polygon": mx >= 0 and my >= 0,
        "margin_x_mm": mx,
        "margin_y_mm": my,
        "minimum_edge_margin_mm": min_margin,
        "ideal_horizontal_acceleration_threshold_m_s2": (
            G_M_S2 * min_margin / z if min_margin >= 0 else 0.0
        ),
        "assumptions": "Static rectangular support polygon; ignores suspension, compliance, dynamic loads and wheel unloading.",
    }
