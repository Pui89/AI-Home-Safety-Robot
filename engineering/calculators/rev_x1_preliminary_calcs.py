"""Preliminary AI HOME engineering calculators.

All outputs are analytical estimates. They are NOT design approvals, component
ratings, safety evidence, or physical test results. Inputs must be replaced with
verified as-built/component data before any engineering gate can close.
"""
from math import cos, isfinite, radians, sin
from typing import Iterable, Mapping

G_M_S2 = 9.80665
RESULT_CLASS = "SYNTHETIC_OR_UNVERIFIED_INPUTS_NOT_FOR_DESIGN_RELEASE"


def _number(name, value, *, minimum=None, maximum=None, min_inclusive=True,
            max_inclusive=True):
    if isinstance(value, bool):
        raise ValueError(f"{name} must be a finite number, not bool")
    try:
        result = float(value)
    except (TypeError, ValueError, OverflowError) as exc:
        raise ValueError(f"{name} must be a finite number") from exc
    if not isfinite(result):
        raise ValueError(f"{name} must be finite")
    if minimum is not None and (result < minimum if min_inclusive else result <= minimum):
        op = ">=" if min_inclusive else ">"
        raise ValueError(f"{name} must be {op} {minimum}")
    if maximum is not None and (result > maximum if max_inclusive else result >= maximum):
        op = "<=" if max_inclusive else "<"
        raise ValueError(f"{name} must be {op} {maximum}")
    return result


def _positive(name, value, allow_zero=False):
    return _number(name, value, minimum=0 if allow_zero else 0,
                   min_inclusive=allow_zero)


def mass_properties(items: Iterable[Mapping]):
    """Return mass-weighted CG from positive masses and XYZ coordinates in mm."""
    rows = list(items)
    if not rows:
        raise ValueError("at least one mass item is required")
    total = 0.0
    moments = [0.0, 0.0, 0.0]
    for item in rows:
        if not isinstance(item, Mapping) or "mass_kg" not in item or "position_mm" not in item:
            raise ValueError("each mass item requires mass_kg and position_mm")
        mass = _positive("mass_kg", item["mass_kg"])
        xyz = item["position_mm"]
        if not isinstance(xyz, (list, tuple)) or len(xyz) != 3:
            raise ValueError("position_mm must contain exactly three coordinates")
        coords = [_number("position_mm coordinate", v) for v in xyz]
        total += mass
        for i, value in enumerate(coords):
            moments[i] += mass * value
        if not isfinite(total) or any(not isfinite(v) for v in moments):
            raise ValueError("mass-property accumulation overflowed finite numeric range")
    return {"status": RESULT_CLASS, "total_mass_kg": total,
            "cog_mm": [m / total for m in moments], "item_count": len(rows)}


def drive_torque_required(mass_kg, slope_deg, acceleration_m_s2,
                          rolling_resistance_coefficient, wheel_radius_m,
                          driven_wheels, drivetrain_efficiency=1.0):
    """Idealized traction/torque estimate; excludes detailed losses and dynamics."""
    mass = _positive("mass_kg", mass_kg)
    radius = _positive("wheel_radius_m", wheel_radius_m)
    if isinstance(driven_wheels, bool) or not isinstance(driven_wheels, int) or driven_wheels <= 0:
        raise ValueError("driven_wheels must be a positive integer")
    slope = _number("slope_deg", slope_deg, minimum=-90, maximum=90,
                    min_inclusive=False, max_inclusive=False)
    accel = _number("acceleration_m_s2", acceleration_m_s2)
    crr = _positive("rolling_resistance_coefficient", rolling_resistance_coefficient, True)
    eff = _number("drivetrain_efficiency", drivetrain_efficiency, minimum=0,
                  maximum=1, min_inclusive=False)
    theta = radians(slope)
    force = max(0.0, mass * (G_M_S2 * sin(theta) + accel + crr * G_M_S2 * cos(theta)))
    total_torque = force * radius / eff
    return {"status": RESULT_CLASS, "required_tractive_force_N": force,
            "total_wheel_torque_Nm": total_torque,
            "torque_per_driven_wheel_Nm": total_torque / driven_wheels,
            "assumptions": "Rigid-body idealization; no verified motor curve, traction, duty or thermal limits."}


def braking_distance(speed_m_s, deceleration_m_s2, control_latency_s=0.0):
    """Idealized stopping distance with latency then constant deceleration."""
    speed = _positive("speed_m_s", speed_m_s, True)
    decel = _positive("deceleration_m_s2", deceleration_m_s2)
    latency = _positive("control_latency_s", control_latency_s, True)
    latency_distance = speed * latency
    braking = speed * speed / (2.0 * decel)
    return {"status": RESULT_CLASS, "latency_distance_m": latency_distance,
            "braking_distance_m": braking,
            "total_stopping_distance_m": latency_distance + braking,
            "assumptions": "Constant deceleration after latency; not an E-stop or safety validation."}


def rectangular_support_tip_threshold(half_width_mm, half_depth_mm,
                                      cog_x_mm, cog_y_mm, cog_z_mm):
    """Static rectangular support-polygon edge margins and ideal tip threshold."""
    hx = _positive("half_width_mm", half_width_mm)
    hy = _positive("half_depth_mm", half_depth_mm)
    z = _positive("cog_z_mm", cog_z_mm)
    x = _number("cog_x_mm", cog_x_mm)
    y = _number("cog_y_mm", cog_y_mm)
    mx, my = hx - abs(x), hy - abs(y)
    margin = min(mx, my)
    return {"status": RESULT_CLASS, "inside_support_polygon": mx >= 0 and my >= 0,
            "margin_x_mm": mx, "margin_y_mm": my, "minimum_edge_margin_mm": margin,
            "ideal_horizontal_acceleration_threshold_m_s2": G_M_S2 * margin / z if margin >= 0 else 0.0,
            "assumptions": "Static rectangular support polygon; ignores compliance, dynamics and wheel unloading."}


def four_wheel_support_reactions(total_mass_kg, wheelbase_mm, track_mm,
                                 cog_x_mm, cog_y_mm):
    """Return statically determinable axle and side totals for a rectangular support.

    X is front/rear and Y is left/right. Wheelbase and track are centre-to-centre.
    For a four-point support, individual corner reactions are statically
    indeterminate without a compliance/preload model or measured wheel loads.
    This function deliberately does NOT allocate force to individual wheels.
    """
    mass = _positive("total_mass_kg", total_mass_kg)
    wb = _positive("wheelbase_mm", wheelbase_mm)
    track = _positive("track_mm", track_mm)
    x = _number("cog_x_mm", cog_x_mm)
    y = _number("cog_y_mm", cog_y_mm)
    if abs(x) > wb / 2 or abs(y) > track / 2:
        raise ValueError("CoG lies outside the rectangular wheel support polygon")
    weight = mass * G_M_S2
    front = weight * (0.5 + x / wb)
    rear = weight * (0.5 - x / wb)
    left = weight * (0.5 + y / track)
    right = weight * (0.5 - y / track)
    return {
        "status": RESULT_CLASS,
        "axle_normal_reactions_N": {"front_total_N": front, "rear_total_N": rear},
        "side_normal_reactions_N": {"left_total_N": left, "right_total_N": right},
        "total_normal_reaction_N": front + rear,
        "individual_corner_reactions": "INDETERMINATE_WITHOUT_COMPLIANCE_MODEL_OR_MEASUREMENTS",
        "assumptions": (
            "Level rigid-body static equilibrium with rectangular support geometry. "
            "Axle and side totals are equilibrium results; individual four-wheel "
            "loads require suspension/frame/tire compliance and preload data or "
            "instrumented measurements."
        ),
    }


def traction_limit(mu, normal_load_N):
    """Ideal Coulomb friction upper bound; not a measured tyre/floor coefficient."""
    coefficient = _positive("mu", mu, True)
    load = _positive("normal_load_N", normal_load_N, True)
    return {"status": RESULT_CLASS, "maximum_tractive_force_N": coefficient * load,
            "assumptions": "Ideal Coulomb friction; mu must come from verified wheel/floor testing."}


def electrical_current(power_W, voltage_V, efficiency=1.0):
    """Estimate DC input current from output power, voltage and conversion efficiency."""
    power = _positive("power_W", power_W, True)
    voltage = _positive("voltage_V", voltage_V)
    eff = _number("efficiency", efficiency, minimum=0, maximum=1, min_inclusive=False)
    return {"status": RESULT_CLASS, "estimated_input_current_A": power / (voltage * eff),
            "assumptions": "Steady-state estimate; excludes inrush, transients, wiring and protection derating."}


def battery_runtime_estimate(nominal_energy_Wh, usable_fraction,
                             average_system_power_W, conversion_efficiency=1.0):
    """Estimate runtime from energy and average load; not a battery qualification."""
    energy = _positive("nominal_energy_Wh", nominal_energy_Wh)
    usable = _number("usable_fraction", usable_fraction, minimum=0, maximum=1,
                     min_inclusive=False)
    power = _positive("average_system_power_W", average_system_power_W)
    eff = _number("conversion_efficiency", conversion_efficiency, minimum=0,
                  maximum=1, min_inclusive=False)
    usable_wh = energy * usable * eff
    hours = usable_wh / power
    return {"status": RESULT_CLASS, "usable_energy_Wh": usable_wh,
            "estimated_runtime_h": hours, "estimated_runtime_min": hours * 60,
            "assumptions": "Constant average load; excludes ageing, temperature, peak loads and BMS cut-off behaviour."}


def thermal_rise(loss_power_W, thermal_resistance_K_per_W):
    """Steady-state lumped temperature-rise estimate, not a thermal validation."""
    loss = _positive("loss_power_W", loss_power_W, True)
    resistance = _positive("thermal_resistance_K_per_W", thermal_resistance_K_per_W)
    return {"status": RESULT_CLASS, "estimated_temperature_rise_K": loss * resistance,
            "assumptions": "Single-node steady-state model; real boundary conditions and transient response are unverified."}
