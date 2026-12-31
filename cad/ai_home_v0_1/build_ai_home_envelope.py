"""PUI89 AI HOME envelope CAD study v0.1.
Reference envelope only; no physical components are represented.
Units: mm. CadQuery 2.8+.
"""
from pathlib import Path
import json, hashlib
import cadquery as cq
from cadquery import exporters, importers

OUT = Path(__file__).resolve().parent
# Reported R05 reference bounding dimensions; within the current product envelope.
# These are not evidence of the missing R05 source CAD or an approved physical design.
WIDTH_X = 260.0
DEPTH_Y = 315.0
HEIGHT_Z = 334.0

# Single solid is intentionally an outer envelope reference, not a manufactured part.
envelope = cq.Workplane("XY").box(WIDTH_X, DEPTH_Y, HEIGHT_Z, centered=(True, True, False))
envelope.val().label = "AI_HOME_DESIGN_ENVELOPE_REFERENCE_ONLY"
step_path = OUT / "AI_HOME_DESIGN_ENVELOPE_REFERENCE_ONLY.step"
exporters.export(envelope, str(step_path), exportType="STEP")

# Round-trip validation of the exported STEP.
roundtrip = importers.importStep(str(step_path))
solids = roundtrip.solids().vals()
if len(solids) != 1:
    raise RuntimeError(f"Expected one envelope solid, found {len(solids)}")
solid = solids[0]
bb = solid.BoundingBox()
valid = solid.isValid()
if not valid:
    raise RuntimeError("STEP round-trip solid is invalid")
measured = {"x_mm": round(bb.xlen, 6), "y_mm": round(bb.ylen, 6), "z_mm": round(bb.zlen, 6)}
expected = {"x_mm": WIDTH_X, "y_mm": DEPTH_Y, "z_mm": HEIGHT_Z}
if measured != expected:
    raise RuntimeError(f"Bounding box mismatch: {measured} != {expected}")

sha = hashlib.sha256(step_path.read_bytes()).hexdigest()
report = {
  "document": "PUI89 AI HOME envelope CAD study v0.1",
  "status": "GEOMETRY_SMOKE_TEST_PASS__REFERENCE_ENVELOPE_ONLY",
  "units": "mm",
  "source_dimensions": "reported R05 reference bbox; not source native CAD",
  "expected_bbox_mm": expected,
  "step_roundtrip_bbox_mm": measured,
  "solid_count": len(solids),
  "geometry_valid": valid,
  "step_sha256": sha,
  "not_represented": ["chassis", "wheels", "motors", "battery", "BMS", "compute", "sensors", "wiring", "connectors", "fasteners", "guards", "dock"],
  "not_verified": ["component fit", "interference", "clearance", "tolerance stack", "mass", "centre of gravity", "stability", "manufacturability", "one-person assembly", "physical safety"]
}
(OUT / "GEOMETRY_VALIDATION.json").write_text(json.dumps(report, indent=2)+"\n", encoding="utf-8")
print(json.dumps(report, indent=2))
