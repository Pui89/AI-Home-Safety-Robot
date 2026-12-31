from __future__ import annotations
import json
import math
from pathlib import Path
import cadquery as cq

ROOT = Path(__file__).resolve().parent.parent
PART_DIR = ROOT / "cad" / "parts"
OUT = ROOT / "reports" / "DRIVE_INTERFACE_GAP_AUDIT.json"
VOLUME_TOL_MM3 = 1e-3
CONTACT_TOL_MM = 0.01

def classify_gap(distance_mm: float, intersection_volume_mm3: float,
                 contact_tolerance_mm: float = CONTACT_TOL_MM) -> str:
    values = (distance_mm, intersection_volume_mm3, contact_tolerance_mm)
    if any(isinstance(value, bool) or not isinstance(value, (int, float)) or not math.isfinite(float(value)) for value in values):
        raise ValueError("geometry measurements and tolerance must be finite numbers")
    if distance_mm < 0 or intersection_volume_mm3 < 0 or contact_tolerance_mm < 0:
        raise ValueError("geometry measurements and tolerance must be non-negative")
    if intersection_volume_mm3 > VOLUME_TOL_MM3:
        return "INTERSECTION_FAIL"
    if distance_mm <= contact_tolerance_mm:
        return "GEOMETRIC_CONTACT_ONLY_NOT_PROOF_OF_JOINT"
    return "OPEN_GAP_NOT_CONNECTED"

def import_one(filename: str):
    path = PART_DIR / filename
    if not path.is_file():
        raise FileNotFoundError(f"Missing generated STEP part: {filename}")
    shape = cq.importers.importStep(str(path)).val()
    solids = shape.Solids()
    if len(solids) != 1 or not solids[0].isValid():
        raise ValueError(f"{filename}: expected one valid solid")
    return solids[0]

chassis = import_one("01_structural_chassis.step")
pairs = []
for index in range(1, 5):
    wheel = import_one(f"{8 + index:02d}_wheel_{index:02d}_REFERENCE.step")
    motor = import_one(f"{12 + index:02d}_motor_{index:02d}_REFERENCE.step")
    wheel_overlap = motor.intersect(wheel).Volume()
    chassis_overlap = motor.intersect(chassis).Volume()
    wheel_gap = motor.distance(wheel)
    chassis_gap = motor.distance(chassis)
    pairs.append({
        "drive_index": index,
        "motor_part": f"{12 + index:02d}_motor_{index:02d}_REFERENCE.step",
        "wheel_part": f"{8 + index:02d}_wheel_{index:02d}_REFERENCE.step",
        "motor_to_wheel_gap_mm": round(wheel_gap, 3),
        "motor_to_wheel_intersection_mm3": round(wheel_overlap, 6),
        "motor_to_wheel_status": classify_gap(wheel_gap, wheel_overlap),
        "motor_to_chassis_gap_mm": round(chassis_gap, 3),
        "motor_to_chassis_intersection_mm3": round(chassis_overlap, 6),
        "motor_to_chassis_status": classify_gap(chassis_gap, chassis_overlap),
        "shaft_or_gearbox_interface": "NOT_MODELED",
        "bearing_and_mount": "NOT_MODELED",
        "load_path": "NOT_VERIFIED",
    })

not_connected = [
    item for item in pairs
    if item["motor_to_wheel_status"] == "OPEN_GAP_NOT_CONNECTED"
    or item["motor_to_chassis_status"] == "OPEN_GAP_NOT_CONNECTED"
]
report = {
    "scope": "Geometric gap audit for four motor and wheel reference-envelope pairs",
    "cad_engine": f"CadQuery {cq.__version__} / OpenCascade",
    "units": "mm",
    "drive_pairs_checked": len(pairs),
    "open_or_unverified_drive_pairs": len(not_connected),
    "overall_status": "HOLD_MECHANICAL_DRIVE_INTERFACE_NOT_MODELED" if not_connected else "HOLD_UNTIL_JOINT_DESIGN_AND_HARDWARE_EVIDENCE",
    "product_assembly_status": "NOT_ESTABLISHED",
    "power_or_motion_authorization": "NOT_AUTHORIZED",
    "pairs": pairs,
    "required_closure_evidence": [
        "Exact selected wheel-drive manufacturer, MPN, revision and manufacturer-issued dimensional drawing.",
        "Native CAD and STEP for the exact configured motor, gearbox, wheel, encoder and brake option.",
        "Defined shaft/output interface, bearing arrangement, retention, fasteners and datum/tolerance stack.",
        "Chassis mounting interface and load path with approved material and structural calculations.",
        "Mass, torque-speed, thermal and duty-cycle data; controller and electrical interface.",
        "Primary evidence for manufacturing site, COO, ownership/control and relevant sub-tier/material provenance.",
        "Updated native assembly and independently checked physical build before powered testing.",
    ],
    "limitations": [
        "These bodies are reference envelopes and are not selected or approved physical parts.",
        "Geometric contact alone would not prove a functional mechanical joint.",
        "This audit deliberately does not invent brackets, shafts, gears or mounting dimensions.",
        "This result does not authorize procurement, fabrication, energization or powered motion.",
    ],
}
OUT.parent.mkdir(parents=True, exist_ok=True)
OUT.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
print(json.dumps({
    "drive_pairs_checked": report["drive_pairs_checked"],
    "open_or_unverified_drive_pairs": report["open_or_unverified_drive_pairs"],
    "overall_status": report["overall_status"],
    "gaps": [{
        "drive": item["drive_index"],
        "motor_to_wheel_mm": item["motor_to_wheel_gap_mm"],
        "motor_to_chassis_mm": item["motor_to_chassis_gap_mm"],
    } for item in pairs],
}, indent=2))
