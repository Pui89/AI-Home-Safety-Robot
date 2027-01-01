#!/usr/bin/env python3
"""Local CadQuery validation of the Phase 2.1 source package."""
from pathlib import Path
import json, hashlib
import cadquery as cq
ROOT=Path(__file__).resolve().parents[1]
PARTS=ROOT/"cad"/"parts"
MASTER=ROOT/"cad"/"step"/"PUI89_AI_HOME_MASTER_COMPOUND_R04.step"
STL=ROOT/"cad"/"step"/"PUI89_AI_HOME_MASTER_COMPOUND_R04.stl"
files=sorted(PARTS.glob("*.step"))
wheels=sorted(PARTS.glob("*wheel_*REFERENCE.step"))
assert len(files)==20, f"Expected 20 STEP files, got {len(files)}"
assert len(wheels)==4, f"Expected 4 wheels, got {len(wheels)}"
for path in files:
    shape=cq.importers.importStep(str(path)).val()
    assert len(shape.Solids())==1 and all(s.isValid() for s in shape.Solids()), path.name
master=cq.importers.importStep(str(MASTER)).val()
bb=master.BoundingBox()
actual=[round(bb.xlen,3),round(bb.ylen,3),round(bb.zlen,3)]
assert len(master.Solids())==20 and all(s.isValid() for s in master.Solids())
assert actual==[270.0,320.0,304.0], actual
assert STL.is_file() and STL.stat().st_size>0
report={"status":"PASS_CAD_SOURCE_PACKAGE","part_count":len(files),"wheel_count":len(wheels),
"master_solids":len(master.Solids()),"invalid_solids":0,"bbox_mm":actual,
"stl_bytes":STL.stat().st_size,"master_step_sha256":hashlib.sha256(MASTER.read_bytes()).hexdigest(),
"master_stl_sha256":hashlib.sha256(STL.read_bytes()).hexdigest(),
"freecad_fcstd":"NOT TESTED — FreeCAD runtime unavailable"}
out=ROOT/"reports"/"PHASE2_1_PACKAGE_VALIDATION.json"
out.write_text(json.dumps(report,indent=2)+"\n",encoding="utf-8")
print(json.dumps(report,indent=2))
