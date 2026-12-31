from __future__ import annotations
import itertools
import json
from pathlib import Path
import cadquery as cq

ROOT = Path(__file__).resolve().parent.parent
PART_DIR = ROOT / "cad" / "parts"
OUT = ROOT / "reports" / "AI_HOME_GLOBAL_PAIRWISE_CLEARANCE_AUDIT.json"
MIN_CLEARANCE_MM = 3.0
VOLUME_TOL_MM3 = 1e-3
INTENDED_CONTACTS = {
    frozenset(("01_structural_chassis.step", "02_lower_tray.step")),
    frozenset(("02_lower_tray.step", "03_battery_envelope_REFERENCE.step")),
    frozenset(("05_body_shell.step", "06_top_cover.step")),
    frozenset(("06_top_cover.step", "08_estop_reference.step")),
}

def load_valid_part(path: Path):
    shape = cq.importers.importStep(str(path)).val()
    solids = shape.Solids()
    if len(solids) != 1:
        raise ValueError(f"{path.name}: expected exactly one solid, got {len(solids)}")
    if not solids[0].isValid():
        raise ValueError(f"{path.name}: invalid B-rep solid")
    return solids[0]

files = sorted(PART_DIR.glob("*.step"))
if len(files) != 20:
    raise SystemExit(f"Expected 20 STEP parts; found {len(files)}")
parts = [(p.name, load_valid_part(p)) for p in files]
pairs = []
for (name_a, shape_a), (name_b, shape_b) in itertools.combinations(parts, 2):
    intersection_volume = shape_a.intersect(shape_b).Volume()
    distance = shape_a.distance(shape_b)
    intended = frozenset((name_a, name_b)) in INTENDED_CONTACTS
    if intersection_volume > VOLUME_TOL_MM3:
        status = "COLLISION_FAIL"
    elif intended and distance <= 0.01:
        status = "PASS_INTENDED_CONTACT"
    elif distance + 1e-6 < MIN_CLEARANCE_MM:
        status = "CLEARANCE_FAIL"
    else:
        status = "PASS_CLEARANCE"
    pairs.append({
        "part_a": name_a,
        "part_b": name_b,
        "intersection_volume_mm3": round(intersection_volume, 6),
        "minimum_surface_distance_mm": round(distance, 3),
        "interface": "INTENDED_CONTACT" if intended else "NONE",
        "status": status,
    })

collisions = [p for p in pairs if p["status"] == "COLLISION_FAIL"]
clearance_fails = [p for p in pairs if p["status"] == "CLEARANCE_FAIL"]
contacts = [p for p in pairs if p["status"] == "PASS_INTENDED_CONTACT"]
noncontact = [p for p in pairs if p["interface"] == "NONE"]
minimum = min((p["minimum_surface_distance_mm"] for p in noncontact), default=None)
compound = cq.Compound.makeCompound([shape for _, shape in parts])
bounds = compound.BoundingBox()
actual_bbox = [round(bounds.xlen, 3), round(bounds.ylen, 3), round(bounds.zlen, 3)]
target_bbox = [270.0, 320.0, 304.0]
report = {
    "scope": "Static B-rep pairwise intersection and minimum surface-distance audit of concept/reference solids only",
    "cad_engine": f"CadQuery {cq.__version__} / OpenCascade",
    "units": "mm",
    "part_count": len(parts),
    "pair_count": len(pairs),
    "invalid_or_multi_solid_parts": 0,
    "minimum_noncontact_clearance_mm": minimum,
    "required_noncontact_clearance_mm": MIN_CLEARANCE_MM,
    "intended_contact_pairs": len(contacts),
    "collision_pairs": len(collisions),
    "clearance_fail_pairs": len(clearance_fails),
    "bbox_actual_mm": actual_bbox,
    "bbox_target_mm": target_bbox,
    "bbox_delta_mm": [round(actual_bbox[i] - target_bbox[i], 3) for i in range(3)],
    "envelope_status": "PASS" if actual_bbox == target_bbox else "FAIL",
    "pairwise_status": "PASS" if not collisions and not clearance_fails and actual_bbox == target_bbox else "FAIL_HOLD",
    "limitations": [
        "Static geometry only; wheel rotation, suspension travel, cable routing, fasteners, seals, tolerance stacks and deformation are excluded.",
        "Four declared zero-gap pairs are conceptual mating/seating interfaces; joint and fastener design remains unverified.",
        "Motor, battery, compute and sensor solids are reference envelopes, not selected hardware.",
        "No traction, slip, braking, slope, obstacle, tip-over, ingress, impact, fatigue or environmental test is represented.",
        "The 3 mm clearance is a preliminary screening criterion, not a universal manufacturing tolerance.",
        "A successful concept-geometry audit does not close product G01, G02, G03 or Manufacturing Release.",
    ],
    "collisions": collisions,
    "clearance_failures": clearance_fails,
    "pair_results": pairs,
}
OUT.parent.mkdir(parents=True, exist_ok=True)
OUT.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
print(json.dumps({key: report[key] for key in (
    "part_count", "pair_count", "minimum_noncontact_clearance_mm",
    "required_noncontact_clearance_mm", "intended_contact_pairs",
    "collision_pairs", "clearance_fail_pairs", "bbox_actual_mm",
    "bbox_delta_mm", "pairwise_status",
)}, indent=2))
if report["pairwise_status"] != "PASS":
    raise SystemExit("FAIL_HOLD: collision, clearance or envelope gate failed")
