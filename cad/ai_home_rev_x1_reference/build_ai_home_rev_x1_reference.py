"""AI HOME Rev X1 provisional outer-envelope reference generator.
One bounding solid only; NOT a physical assembly or manufacturing CAD.
Requires CadQuery 2.8+. Units mm; X=width, Y=depth, Z=height.
"""
from __future__ import annotations
from pathlib import Path
import hashlib, json
import cadquery as cq
from cadquery import exporters, importers

OUT = Path(__file__).resolve().parent
CONFIG = json.loads((OUT.parent / "AI_HOME_MASTER_ENVELOPE.json").read_text(encoding="utf-8"))
ENV = CONFIG["external_envelope"]
WIDTH_X_MM = float(ENV["width_x_mm"])
DEPTH_Y_MM = float(ENV["depth_y_mm"])
HEIGHT_Z_MM = float(ENV["height_z_mm"])
STATUS = "PROVISIONAL_OWNER_TARGET_REFERENCE_ONLY_NOT_VALIDATED_NOT_FOR_MANUFACTURE"
model = cq.Workplane("XY").box(WIDTH_X_MM, DEPTH_Y_MM, HEIGHT_Z_MM, centered=(True, True, False))
model.val().label = "AI_HOME_REV_X1_PROVISIONAL_ENVELOPE_REFERENCE_ONLY"
step_path = OUT / "AI_HOME_REV_X1_PROVISIONAL_ENVELOPE_REFERENCE_ONLY.step"
exporters.export(model, str(step_path), exportType="STEP")
roundtrip = importers.importStep(str(step_path))
solids = roundtrip.solids().vals()
if len(solids) != 1:
    raise RuntimeError(f"Expected exactly one envelope solid; got {len(solids)}")
solid = solids[0]
if not solid.isValid():
    raise RuntimeError("STEP round-trip solid is invalid")
bb = solid.BoundingBox()
measured = {"width_x_mm": round(bb.xlen, 6), "depth_y_mm": round(bb.ylen, 6), "height_z_mm": round(bb.zlen, 6)}
expected = {"width_x_mm": WIDTH_X_MM, "depth_y_mm": DEPTH_Y_MM, "height_z_mm": HEIGHT_Z_MM}
if measured != expected:
    raise RuntimeError(f"STEP bbox mismatch: measured={measured}, expected={expected}")
if abs(bb.zmin) > 1e-6 or abs(bb.xmin + WIDTH_X_MM/2) > 1e-6 or abs(bb.ymin + DEPTH_Y_MM/2) > 1e-6:
    raise RuntimeError("Coordinate datum check failed")
sha = hashlib.sha256(step_path.read_bytes()).hexdigest()
report = {
    "artifact": "AI HOME Rev X1 provisional envelope reference",
    "status": "GEOMETRY_SMOKE_TEST_PASS_REFERENCE_ENVELOPE_ONLY",
    "design_status": STATUS,
    "units": "mm",
    "coordinate_system": {"X": "width centred at 0", "Y": "depth centred at 0", "Z": "height from floor datum Z=0"},
    "provisional_owner_target_mm": expected,
    "configuration_id": CONFIG["configuration_id"],
    "step_roundtrip_bbox_mm": measured,
    "solid_count": len(solids),
    "geometry_valid": solid.isValid(),
    "datum_check": "PASS",
    "step_sha256": sha,
    "not_represented": ["chassis", "wheels", "motors", "gearboxes", "battery", "BMS", "compute", "sensors", "wiring", "connectors", "fasteners", "guards", "dock", "payload"],
    "not_verified": ["native FreeCAD assembly", "component fit", "interference", "clearance", "tolerances", "mass", "centre of gravity", "stability", "strength", "thermal", "electrical safety", "mobility", "manufacturability", "physical safety", "coverage"],
    "release": "HOLD_NOT_FOR_MANUFACTURE"
}
(OUT / "GEOMETRY_VALIDATION.json").write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
print(json.dumps(report, indent=2))
