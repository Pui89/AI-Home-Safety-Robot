"""GPT-authored AI HOME Rev X1 envelope CAD; reference only, not for manufacture."""
from pathlib import Path
import hashlib, json, math, shutil
import cadquery as cq
from cadquery import exporters, importers
ROOT = Path(__file__).resolve().parent
OUT = ROOT / "output"
OUT.mkdir(exist_ok=True)
W, D, H = 270.0, 320.0, 304.0
STATUS = "PROVISIONAL_OWNER_TARGET_REFERENCE_ONLY_NOT_VALIDATED_NOT_FOR_MANUFACTURE"
model = cq.Workplane("XY").box(W, D, H, centered=(True, True, False))
solid = model.val()
solid.label = "AI_HOME_REV_X1_OWNER_TARGET_ENVELOPE_REFERENCE_ONLY"
if not solid.isValid():
    raise RuntimeError("Generated solid is invalid")
step = OUT / "AI_HOME_REV_X1_OWNER_TARGET_ENVELOPE_REFERENCE_ONLY.step"
exporters.export(model, str(step), exportType="STEP")
reimported = importers.importStep(str(step)).solids().vals()
if len(reimported) != 1 or not reimported[0].isValid():
    raise RuntimeError("STEP round-trip did not return exactly one valid solid")
bb = reimported[0].BoundingBox()
measured = {"width_x_mm": round(bb.xlen, 6), "depth_y_mm": round(bb.ylen, 6), "height_z_mm": round(bb.zlen, 6),
            "xmin_mm": round(bb.xmin, 6), "xmax_mm": round(bb.xmax, 6), "ymin_mm": round(bb.ymin, 6),
            "ymax_mm": round(bb.ymax, 6), "zmin_mm": round(bb.zmin, 6), "zmax_mm": round(bb.zmax, 6)}
expected = {"width_x_mm": W, "depth_y_mm": D, "height_z_mm": H, "xmin_mm": -W/2, "xmax_mm": W/2,
            "ymin_mm": -D/2, "ymax_mm": D/2, "zmin_mm": 0.0, "zmax_mm": H}
if measured != expected:
    raise RuntimeError(f"STEP bounds mismatch: {measured} != {expected}")
volume = reimported[0].Volume()
if not math.isclose(volume, W*D*H, rel_tol=0, abs_tol=1e-4):
    raise RuntimeError("STEP volume mismatch")
svg_src = ROOT / "AI_HOME_REV_X1_OWNER_TARGET_ENVELOPE_ORTHOGRAPHIC_REFERENCE.svg"
svg_out = OUT / svg_src.name
shutil.copyfile(svg_src, svg_out)
report = {
 "artifact": "AI HOME Rev X1 owner-target envelope CAD", "status": "CAD_GENERATED_AND_STEP_ROUNDTRIP_CHECKED_REFERENCE_ONLY",
 "design_status": STATUS, "generator": "CadQuery " + cq.__version__, "units": "mm",
 "coordinate_system": {"X": "width centred at 0", "Y": "depth centred at 0", "Z": "height from floor datum Z=0"},
 "owner_target_mm": {"width_x": W, "depth_y": D, "height_z": H}, "step_roundtrip_bbox": measured,
 "solid_count": len(reimported), "geometry_valid": reimported[0].isValid(), "volume_mm3": round(volume, 4),
 "datum_check": "PASS", "volume_check": "PASS", "step_sha256": hashlib.sha256(step.read_bytes()).hexdigest(),
 "svg_sha256": hashlib.sha256(svg_out.read_bytes()).hexdigest(),
 "native_freecad_fcstd": "NOT_GENERATED_IN_THIS_RUNTIME_FREECAD_NOT_INSTALLED",
 "not_represented": ["chassis", "shell thickness", "wheels", "motors", "gearboxes", "brakes", "battery", "BMS", "compute", "sensors", "camera shutter", "wiring", "connectors", "fasteners", "bumpers", "payload"],
 "not_verified": ["native FreeCAD assembly", "component fit", "interference", "clearance", "tolerances", "materials", "mass", "centre of gravity", "stability", "strength", "thermal", "electrical safety", "mobility", "manufacturability", "physical safety"],
 "release": "HOLD_NOT_FOR_MANUFACTURE"}
(OUT / "AI_HOME_REV_X1_CAD_VALIDATION_REPORT.json").write_text(json.dumps(report, indent=2)+"\n", encoding="utf-8")
print(json.dumps(report, indent=2))
