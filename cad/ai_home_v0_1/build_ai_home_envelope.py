"""PUI89 AI HOME envelope CAD study v0.1.
Reference envelope only; no physical components are represented.
Units: mm. CadQuery 2.8+.
"""
from pathlib import Path
import json, hashlib
import cadquery as cq
from cadquery import exporters, importers

OUT = Path(__file__).resolve().parent
# Read the one controlled AI HOME envelope; never keep local dimension overrides.
CONFIG = json.loads((OUT.parent / "AI_HOME_MASTER_ENVELOPE.json").read_text(encoding="utf-8"))
ENV = CONFIG["external_envelope"]
WIDTH_X = float(ENV["width_x_mm"])
DEPTH_Y = float(ENV["depth_y_mm"])
HEIGHT_Z = float(ENV["height_z_mm"])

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
  "source_dimensions": "cad/AI_HOME_MASTER_ENVELOPE.json",
  "configuration_id": CONFIG["configuration_id"],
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
