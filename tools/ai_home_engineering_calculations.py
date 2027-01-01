"""Evidence-gated, unit-explicit AI HOME engineering calculation kernel.

All functions are deterministic engineering calculators. They do not select parts,
establish product performance, or authorize hardware operation.
"""
from __future__ import annotations

import csv
import math
import re
from pathlib import Path
from typing import Iterable, Mapping, Any

G0_M_S2 = 9.80665
SHA256_RE = re.compile(r"^[0-9a-f]{64}$")
MASS_CSV_FIELDS = (
    "component_id", "coordinate_frame_id", "mass_g", "x_mm", "y_mm", "z_mm",
    "mass_source", "evidence_ref", "evidence_sha256", "review_status",
    "reviewer", "review_date", "approval_reference",
)
APPROVED_MASS_SOURCES = {
    "manufacturer_datasheet", "calibrated_measurement", "validated_cad"
}


def _number(value: Any, name: str, *, minimum: float | None = None,
            maximum: float | None = None, strictly_positive: bool = False) -> float:
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise ValueError(f"{name} must be a finite number")
    result = float(value)
    if not math.isfinite(result):
        raise ValueError(f"{name} must be finite")
    if strictly_positive and result <= 0:
        raise ValueError(f"{name} must be > 0")
    if minimum is not None and result < minimum:
        raise ValueError(f"{name} must be >= {minimum}")
    if maximum is not None and result > maximum:
        raise ValueError(f"{name} must be <= {maximum}")
    return result


def calculate_mass_properties(
    components: Iterable[Mapping[str, Any]],
    *,
    target_min_g: float = 4000.0,
    target_max_g: float = 6000.0,
    hard_max_g: float = 10000.0,
) -> dict[str, Any]:
    """Calculate total mass and CoG only from explicitly approved evidence rows."""
    target_min = _number(target_min_g, "target_min_g", minimum=0.0)
    target_max = _number(target_max_g, "target_max_g", minimum=target_min)
    hard_max = _number(hard_max_g, "hard_max_g", minimum=target_max, strictly_positive=True)
    rows = list(components)
    if not rows:
        raise ValueError("no component rows supplied")
    ids: set[str] = set()
    coordinate_frame: str | None = None
    total = sx = sy = sz = 0.0
    accepted = []
    for index, row in enumerate(rows, 1):
        if not isinstance(row, Mapping):
            raise ValueError(f"component row {index} must be a mapping")
        cid = row.get("component_id")
        if not isinstance(cid, str) or not cid.strip() or cid.strip() in ids:
            raise ValueError(f"component row {index} has missing or duplicate component_id")
        cid = cid.strip()
        ids.add(cid)
        frame = row.get("coordinate_frame_id")
        if not isinstance(frame, str) or not frame.strip():
            raise ValueError(f"{cid}: coordinate_frame_id is required")
        if coordinate_frame is None:
            coordinate_frame = frame.strip()
        elif coordinate_frame != frame.strip():
            raise ValueError("all component rows must use the same coordinate_frame_id")
        status = row.get("review_status")
        if status != "APPROVED":
            raise ValueError(f"{cid}: review_status must be APPROVED")
        for field in ("reviewer", "review_date", "approval_reference"):
            value = row.get(field)
            if not isinstance(value, str) or not value.strip():
                raise ValueError(f"{cid}: {field} is required")
        import datetime as _datetime
        try:
            _datetime.date.fromisoformat(row["review_date"])
        except (TypeError, ValueError):
            raise ValueError(f"{cid}: review_date must be ISO YYYY-MM-DD") from None
        source = row.get("mass_source")
        if source not in APPROVED_MASS_SOURCES:
            raise ValueError(f"{cid}: unsupported mass_source")
        evidence_ref = row.get("evidence_ref")
        digest = row.get("evidence_sha256")
        if not isinstance(evidence_ref, str) or not evidence_ref.strip():
            raise ValueError(f"{cid}: evidence_ref is required")
        if not isinstance(digest, str) or not SHA256_RE.fullmatch(digest):
            raise ValueError(f"{cid}: evidence_sha256 must be a lowercase SHA-256")
        mass = _number(row.get("mass_g"), f"{cid}.mass_g", strictly_positive=True)
        x = _number(row.get("x_mm"), f"{cid}.x_mm")
        y = _number(row.get("y_mm"), f"{cid}.y_mm")
        z = _number(row.get("z_mm"), f"{cid}.z_mm")
        total += mass
        sx += mass * x
        sy += mass * y
        sz += mass * y
        accepted.append(cid)

    if not math.isfinite(total) or total <= 0:
        raise ValueError("total mass is invalid")
    if not all(math.isfinite(value) for value in (sx, sy, sz)):
        raise ValueError("mass-weighted coordinate sum overflowed")
    cog = {"x_mm": sx / total, "y_mm": sy / total, "z_mm": sz / total}
    if total > hard_max:
        mass_status = "FAIL_HARD_MASS_CEILING"
    elif target_min <= total <= target_max:
        mass_status = "WITHIN_TARGET_BAND"
    else:
        mass_status = "OUTSIDE_TARGET_BAND_REVIEW_REQUIRED"
    return {
        "schema": "pui89.ai-home.mass-properties.v1",
        "status": mass_status,
        "component_count": len(accepted),
        "component_ids": accepted,
        "coordinate_frame_id": coordinate_frame,
        "total_mass_g": round(total, 6),
        "total_mass_kg": round(total / 1000.0, 6),
        "centre_of_gravity_mm": {k: round(v, 6) for k, v in cog.items()},
        "target_band_g": [target_min, target_max],
        "hard_ceiling_g": hard_max,
        "limitations": [
            "Only rows marked APPROVED with a source type and SHA-256 evidence reference are included.",
            "This calculation does not authenticate evidence or prove that the listed components match the physical robot.",
            "CoG is relative to the caller-supplied common coordinate frame; frame/datum consistency must be independently reviewed.",
            "A CoG result does not establish static/dynamic stability, tip-over margin, wheel loading or floor compatibility.",
            "No component mass, location or product measurement is inferred when input is missing."
        ],
    }


def calculate_drive_demand(
    *,
    mass_kg: float,
    wheel_radius_m: float,
    driven_wheels: int,
    grade_deg: float,
    rolling_resistance_coefficient: float,
    acceleration_m_s2: float,
    speed_m_s: float,
    drivetrain_efficiency: float,
) -> dict[str, float]:
    """Idealised straight-line demand; excludes transient, terrain and safety margins."""
    mass = _number(mass_kg, "mass_kg", strictly_positive=True)
    radius = _number(wheel_radius_m, "wheel_radius_m", strictly_positive=True)
    if isinstance(driven_wheels, bool) or not isinstance(driven_wheels, int) or driven_wheels < 1:
        raise ValueError("driven_wheels must be a positive integer")
    grade = _number(grade_deg, "grade_deg", minimum=-89.0, maximum=89.0)
    crr = _number(rolling_resistance_coefficient, "rolling_resistance_coefficient", minimum=0.0, maximum=1.0)
    accel = _number(acceleration_m_s2, "acceleration_m_s2", minimum=0.0)
    speed = _number(speed_m_s, "speed_m_s", minimum=0.0)
    eta = _number(drivetrain_efficiency, "drivetrain_efficiency", minimum=1e-9, maximum=1.0)
    angle = math.radians(grade)
    gravity_force = mass * G0_M_S2 * math.sin(angle)
    rolling_force = mass * G0_M_S2 * crr * math.cos(angle)
    acceleration_force = mass * accel
    total_force = gravity_force + rolling_force + acceleration_force
    wheel_force = total_force / driven_wheels
    torque_per_wheel = wheel_force * radius / eta
    mechanical_power_w = max(0.0, total_force * speed)
    input_power_w = mechanical_power_w / eta
    if not all(math.isfinite(value) for value in (
        gravity_force, rolling_force, acceleration_force, total_force,
        torque_per_wheel, mechanical_power_w, input_power_w,
    )):
        raise ValueError("drive-demand calculation overflowed")
    return {
        "gravity_force_n": gravity_force,
        "rolling_resistance_force_n": rolling_force,
        "acceleration_force_n": acceleration_force,
        "total_longitudinal_force_n": total_force,
        "ideal_torque_per_driven_wheel_nm": torque_per_wheel,
        "ideal_mechanical_power_w": mechanical_power_w,
        "ideal_electrical_input_power_w": input_power_w,
    }


def calculate_stopping_distance(
    *, speed_m_s: float, response_time_s: float, deceleration_m_s2: float
) -> dict[str, float]:
    """Kinematic estimate only; deceleration must come from a validated test/design input."""
    speed = _number(speed_m_s, "speed_m_s", minimum=0.0)
    response = _number(response_time_s, "response_time_s", minimum=0.0)
    decel = _number(deceleration_m_s2, "deceleration_m_s2", strictly_positive=True)
    reaction = speed * response
    braking = speed * speed / (2.0 * decel)
    if not all(math.isfinite(value) for value in (reaction, braking)):
        raise ValueError("stopping-distance calculation overflowed")
    return {
        "reaction_distance_m": reaction,
        "ideal_braking_distance_m": braking,
        "ideal_total_stopping_distance_m": reaction + braking,
    }


def calculate_tolerance_stack(
    tolerances_mm: Iterable[float], *, method: str = "worst_case"
) -> dict[str, float | str]:
    """One-dimensional tolerance magnitude stack; not a GD&T or assembly analysis."""
    values = list(tolerances_mm)
    if not values:
        raise ValueError("at least one tolerance is required")
    checked = [_number(v, f"tolerances_mm[{i}]", minimum=0.0) for i, v in enumerate(values)]
    if method == "worst_case":
        result = sum(checked)
    elif method == "rss":
        result = math.sqrt(sum(v * v for v in checked))
    else:
        raise ValueError("method must be 'worst_case' or 'rss'")
    if not math.isfinite(result):
        raise ValueError("tolerance-stack calculation overflowed")
    return {
        "method": method,
        "input_count": len(checked),
        "stack_magnitude_mm": result,
    }


def calculate_thermal_margin(
    *, ambient_temperature_c: float, dissipated_power_w: float,
    thermal_resistance_c_per_w: float, maximum_component_temperature_c: float
) -> dict[str, float]:
    """Steady-state single-node estimate; inputs must come from reviewed design evidence."""
    ambient = _number(ambient_temperature_c, "ambient_temperature_c")
    power = _number(dissipated_power_w, "dissipated_power_w", minimum=0.0)
    resistance = _number(thermal_resistance_c_per_w, "thermal_resistance_c_per_w", minimum=0.0)
    maximum = _number(maximum_component_temperature_c, "maximum_component_temperature_c")
    rise = power * resistance
    estimated = ambient + rise
    if not all(math.isfinite(value) for value in (rise, estimated, maximum - estimated)):
        raise ValueError("thermal calculation overflowed")
    return {
        "estimated_component_temperature_c": estimated,
        "temperature_rise_c": rise,
        "temperature_margin_c": maximum - estimated,
    }


def estimate_battery_runtime(
    *, nominal_energy_wh: float, average_load_w: float,
    usable_fraction: float, conversion_efficiency: float
) -> dict[str, float]:
    """Energy-balance estimate; not a battery sizing, safety or runtime guarantee."""
    energy = _number(nominal_energy_wh, "nominal_energy_wh", strictly_positive=True)
    load = _number(average_load_w, "average_load_w", strictly_positive=True)
    usable = _number(usable_fraction, "usable_fraction", minimum=1e-9, maximum=1.0)
    efficiency = _number(conversion_efficiency, "conversion_efficiency", minimum=1e-9, maximum=1.0)
    usable_energy = energy * usable * efficiency
    hours = usable_energy / load
    if not all(math.isfinite(value) for value in (usable_energy, hours, hours * 60.0)):
        raise ValueError("battery-runtime calculation overflowed")
    return {
        "usable_energy_wh": usable_energy,
        "estimated_runtime_h": hours,
        "estimated_runtime_min": hours * 60.0,
    }


def audit_mass_properties_csv(path: Path) -> dict[str, Any]:
    """Read the controlled mass-input register; empty/TBD rows remain HOLD."""
    with path.open(newline="", encoding="utf-8-sig") as handle:
        reader = csv.DictReader(handle)
        headers = reader.fieldnames or []
        if tuple(headers) != MASS_CSV_FIELDS:
            raise ValueError("mass-properties CSV headers do not match controlled schema")
        rows = list(reader)
    if not rows:
        return {
            "schema": "pui89.ai-home.mass-properties-audit.v1",
            "status": "HOLD",
            "component_count": 0,
            "blockers": ["no approved mass-property rows supplied"],
            "manufacturing_release_authorized": False,
        }
    try:
        numeric_rows = []
        for line, row in enumerate(rows, 2):
            converted = dict(row)
            for field in ("mass_g", "x_mm", "y_mm", "z_mm"):
                raw = (row.get(field) or "").strip()
                if not raw:
                    raise ValueError(f"CSV row {line}: {field} is missing")
                try:
                    converted[field] = float(raw)
                except (TypeError, ValueError):
                    raise ValueError(f"CSV row {line}: {field} is not numeric") from None
            numeric_rows.append(converted)
        result = calculate_mass_properties(numeric_rows)
    except ValueError as exc:
        return {
            "schema": "pui89.ai-home.mass-properties-audit.v1",
            "status": "HOLD",
            "component_count": len(rows),
            "blockers": [str(exc)],
            "manufacturing_release_authorized": False,
        }
    return {
        **result,
        "calculation_status": result["status"],
        "manufacturing_release_authorized": False,
        "status": (
            "CALCULATION_ONLY_WITHIN_TARGET_BAND"
            if result["status"] == "WITHIN_TARGET_BAND"
            else "HOLD"
        ),
    }
