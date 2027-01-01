"""Exact B-rep audit for the two passive-caster reference mounting interfaces.

Reference geometry only. It does not prove a functioning swivel caster or joint.
"""
from __future__ import annotations

import json
from pathlib import Path
import cadquery as cq

ROOT = Path(__file__).resolve().parent.parent
PART_DIR = ROOT / "cad" / "parts"
OUT = ROOT / "reports" / "CASTER_INTERFACE_GAP_AUDIT.json"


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
for index in range(1, 3):
    wheel_number = index + 2
    wheel_name = f"{8 + wheel_number:02d}_wheel_{wheel_number:02d}_CASTER_REFERENCE.step"
    mount_name = f"{14 + index:02d}_caster_mount_{index:02d}_REFERENCE.step"
    wheel = import_one(wheel_name)
    mount = import_one(mount_name)
    wheel_overlap = mount.intersect(wheel).Volume()
    chassis_overlap = mount.intersect(chassis).Volume()
    wheel_gap = mount.distance(wheel)
    chassis_gap = mount.distance(chassis)
    pairs.append({
        "caster_index": index,
        "mount_part": mount_name,
        "wheel_part": wheel_name,
        "mount_to_wheel_gap_mm": round(wheel_gap, 3),
        "mount_to_wheel_intersection_mm3": round(wheel_overlap, 6),
        "mount_to_chassis_gap_mm": round(chassis_gap, 3),
        "mount_to_chassis_intersection_mm3": round(chassis_overlap, 6),
        "swivel_bearing": "NOT_MODELED",
        "fork_and_axle": "NOT_MODELED",
        "wheel_retention": "NOT_MODELED",
        "load_path": "NOT_VERIFIED",
    })

report = {
    "scope": "Two Architecture A passive-caster mount reference envelopes only",
    "cad_engine": f"CadQuery {cq.__version__} / OpenCascade",
    "units": "mm",
    "caster_pairs_checked": len(pairs),
    "open_or_unverified_caster_pairs": len(pairs),
    "overall_status": "HOLD_PASSIVE_CASTER_INTERFACE_NOT_MODELED",
    "product_assembly_status": "NOT_ESTABLISHED",
    "power_or_motion_authorization": "NOT_AUTHORIZED",
    "pairs": pairs,
    "required_closure_evidence": [
        "Exact caster manufacturer, MPN, revision and manufacturer-issued drawing.",
        "Swivel bearing, fork, axle, wheel retention, fasteners and mounting interface.",
        "Wheel load, trail, swivel friction, shimmy, obstacle and threshold ratings.",
        "Chassis mounting datum, material, load cases and fastener specification.",
        "COO, manufacturing site, ownership/control and sub-tier provenance.",
        "Updated native assembly and independent physical build inspection.",
    ],
    "limitations": [
        "Mounts are simplified reference envelopes, not caster forks or selected hardware.",
        "A wheel and mount envelope do not constitute a functioning swivel caster.",
        "No steering, shimmy, rolling resistance, load, fatigue or physical test is represented.",
        "No procurement, fabrication, energization or powered movement is authorized.",
    ],
}
OUT.parent.mkdir(parents=True, exist_ok=True)
OUT.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
print(json.dumps({
    "caster_pairs_checked": report["caster_pairs_checked"],
    "open_or_unverified_caster_pairs": report["open_or_unverified_caster_pairs"],
    "overall_status": report["overall_status"],
}, indent=2))
