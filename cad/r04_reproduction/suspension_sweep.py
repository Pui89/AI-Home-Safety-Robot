#!/usr/bin/env python3
"""Parametric first-pass AI HOME swing-arm suspension concept and kinematic sweep.

This is a concept-level CAD generator, not a validated suspension design.
Requires CadQuery 2.8+ for STEP export; kinematic checks use only the stdlib.
"""
from __future__ import annotations
import json, math
from pathlib import Path
import cadquery as cq
from cadquery import Vector

ROOT = Path(__file__).resolve().parent
OUT = ROOT / "cad" / "suspension_concept"
REPORT = ROOT / "reports" / "AI_HOME_SUSPENSION_SWEEP_QA.json"
OUT.mkdir(parents=True, exist_ok=True)

WHEEL_X = (-120.0, 120.0)
WHEEL_Y = (-100.0, 100.0)
WHEEL_Z = 40.0
PIVOT_X = (-105.0, 105.0)
PIVOT_Y = (-48.0, 48.0)
PIVOT_Z = 78.0
ARM_RADIUS = 5.0
WHEEL_RADIUS = 40.0
WHEEL_WIDTH = 25.0
TRAVEL_DEG = 12.0
STEP_DEG = 1.0

def rotate_x(v, angle):
    y, z = v[1], v[2]
    return (y * math.cos(angle) - z * math.sin(angle),
            y * math.sin(angle) + z * math.cos(angle))

def capsule_between(a, b, radius):
    va, vb = Vector(*a), Vector(*b)
    direction = vb.sub(va)
    cylinder = cq.Solid.makeCylinder(radius, direction.Length, va, direction.normalized())
    return cylinder.fuse(cq.Solid.makeSphere(radius, va)).fuse(cq.Solid.makeSphere(radius, vb))

def suspension_arm(side_x, corner_y):
    pivot = (side_x * 105.0, corner_y * 48.0, PIVOT_Z)
    axle = (side_x * 120.0, corner_y * 100.0, WHEEL_Z)
    return capsule_between(pivot, axle, ARM_RADIUS)

def wheel_shape(x, y, z):
    return cq.Solid.makeCylinder(WHEEL_RADIUS, WHEEL_WIDTH,
        Vector(x - WHEEL_WIDTH / 2, y, z), Vector(1, 0, 0))

def bracket(side_x, corner_y):
    x0, y0 = side_x * 105.0, corner_y * 48.0
    plates = [cq.Workplane("XY").box(4, 22, 18)
        .translate((x0 + dx, y0, PIVOT_Z - 1)).val() for dx in (-7.0, 7.0)]
    return cq.Compound.makeCompound(plates)

assembly = cq.Assembly(name="AI_HOME_R04_SWING_ARM_SUSPENSION_CONCEPT")
for sx in (-1, 1):
    for sy in (-1, 1):
        tag = f"{'L' if sx < 0 else 'R'}_{'F' if sy < 0 else 'R'}"
        arm, wheel, br = suspension_arm(sx, sy), wheel_shape(sx * 120, sy * 100, WHEEL_Z), bracket(sx, sy)
        for shape, name in ((arm, f"swing_arm_{tag}"), (wheel, f"wheel_envelope_{tag}"), (br, f"pivot_bracket_{tag}")):
            cq.exporters.export(shape, str(OUT / f"{name}.step"))
            assembly.add(shape, name=name)
assembly.save(str(OUT / "AI_HOME_R04_SUSPENSION_CONCEPT.step"))

angles = [round(-TRAVEL_DEG + i * STEP_DEG, 6) for i in range(int(2 * TRAVEL_DEG / STEP_DEG) + 1)]
tracks = []
for sx in (-1, 1):
    for sy in (-1, 1):
        pivot = (sx * 105.0, sy * 48.0, PIVOT_Z)
        base_vec = (0.0, sy * 52.0, WHEEL_Z - PIVOT_Z)
        samples = []
        for deg in angles:
            v = rotate_x(base_vec, math.radians(deg))
            center = (pivot[0], pivot[1] + v[0], pivot[2] + v[1])
            samples.append({"angle_deg": deg, "wheel_center_mm": [round(n, 3) for n in center]})
        zs = [s["wheel_center_mm"][2] for s in samples]
        ys = [s["wheel_center_mm"][1] for s in samples]
        tracks.append({"corner": f"{sx}:{sy}", "samples": samples,
            "wheel_center_z_range_mm": [round(min(zs), 3), round(max(zs), 3)],
            "wheel_center_y_range_mm": [round(min(ys), 3), round(max(ys), 3)]})

assert len(tracks) == 4 and len(angles) == 25
assert all(len(t["samples"]) == 25 for t in tracks)
assert all(t["wheel_center_z_range_mm"][1] - t["wheel_center_z_range_mm"][0] > 20 for t in tracks)

step_roundtrip = []
for step_file in sorted(OUT.glob("*.step")):
    imported = cq.importers.importStep(str(step_file)).val()
    count = len(imported.Solids())
    if count < 1:
        raise RuntimeError(f"STEP read-back contains no solids: {step_file.name}")
    step_roundtrip.append({"file": step_file.name, "solid_count": count})
master = next(item for item in step_roundtrip if item["file"] == "AI_HOME_R04_SUSPENSION_CONCEPT.step")
assert master["solid_count"] == 16

report = {
 "revision": "R04-A suspension concept 0.2 — outboard pivot correction",
 "units": "mm",
 "architecture": "4 independent short swing arms; lateral X-axis pivots; spring/damper not dimensioned",
 "wheel_diameter_mm": 80, "wheel_width_mm": 25,
 "pivot_coordinates_mm": {"x": [-105, 105], "y": [-48, 48], "z": 78},
 "neutral_wheel_centres_mm": {"x": [-120, 120], "y": [-100, 100], "z": 40},
 "arm_capsule_radius_mm": ARM_RADIUS, "travel_deg": [-TRAVEL_DEG, TRAVEL_DEG],
 "sweep_step_deg": STEP_DEG, "samples_per_wheel": len(angles),
 "total_kinematic_samples": len(angles) * 4, "step_files_read_back": len(step_roundtrip),
 "step_master_solid_count": master["solid_count"], "step_roundtrip": step_roundtrip,
 "sweep_tracks": tracks,
 "checks": {"four_modules_generated":"PASS","all_four_wheels_swept":"PASS",
 "all_angles_sampled":"PASS","step_export_readback":"PASS",
 "actual_generated_step_exact_brep_pose_check":"RUN_SEPARATELY",
 "continuous_interval_aabb_screen":"RUN_SEPARATELY",
 "continuous_exact_brep_swept_volume":"NOT_PROVEN",
 "selected_hardware_collision_check":"NOT_RUN",
 "spring_damper_sizing":"NOT_DESIGNED","bearing_axle_fastener_design":"NOT_DESIGNED",
 "chassis_mount_load_analysis":"NOT_RUN","fatigue_fea":"NOT_RUN",
 "floor_contact_and_traction":"NOT_TESTED","physical_prototype":"NOT_BUILT"},
 "limitations": ["Exact generated STEP pose checks and continuous interval AABB screen are separate QA workflows.",
 "The continuous interval AABB screen is not exact B-rep swept-volume proof.",
 "No coupled chassis pitch/roll, tyre deformation, spring/damper forces or floor contact.",
 "Spring/damper, bearings, axle, retainers, seals, cable routing and fasteners are not engineered or selected.",
 "No obstacle, carpet, slippery-floor, braking, durability or safety performance is proven.",
 "STEP files are concept geometry, not a manufacturing package."],
 "decision":"CONCEPT_ONLY_HOLD_FOR_ENGINEERING_REVIEW"
}
REPORT.parent.mkdir(parents=True, exist_ok=True)
REPORT.write_text(json.dumps(report, indent=2) + "\n")
print(json.dumps({k:report[k] for k in ("revision","total_kinematic_samples","step_files_read_back","checks","decision")}, indent=2))
