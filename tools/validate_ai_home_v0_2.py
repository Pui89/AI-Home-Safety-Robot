#!/usr/bin/env python3
"""Offline structural checks for the AI HOME v0.2 concept package.
Uses Python standard library only. Does not validate CAD geometry or safety.
"""
from pathlib import Path
import csv
import re
import sys
ROOT = Path(__file__).resolve().parents[1]
SCAD = ROOT / "cad/ai_home_v0_2/AI_HOME_CAMERA_FREE_PACKAGING_CONCEPT_V0_2.scad"
SVG = ROOT / "cad/ai_home_v0_2/AI_HOME_CAMERA_FREE_PACKAGING_CONCEPT_V0_2.svg"
BOM = ROOT / "engineering/one-person-build/AI_HOME_COMPONENT_SELECTION_REGISTER_V0.2.csv"
DOC = ROOT / "docs/AI_HOME_CONCEPT_ARCHITECTURE_AND_FOUNDER_WORKSTREAM_V0.2.md"
errors=[]
for p in (SCAD,SVG,BOM,DOC):
    if not p.is_file(): errors.append(f"missing artifact: {p.relative_to(ROOT)}")
if not errors:
    scad=SCAD.read_text(encoding="utf-8")
    for name,expected in (("W",260),("D",315),("H",334)):
        m=re.search(rf"^{name}\s*=\s*(\d+)\s*;",scad,re.M)
        if not m or int(m.group(1))!=expected: errors.append(f"{name} envelope parameter mismatch")
    for token in ("wheel_placeholder(-wheel_x,-wheel_y)","wheel_placeholder(wheel_x,-wheel_y)","wheel_placeholder(-wheel_x,wheel_y)","wheel_placeholder(wheel_x,wheel_y)"):
        if token not in scad: errors.append(f"missing wheel instance: {token}")
    if "NOT FOR MANUFACTURE" not in scad: errors.append("CAD release warning missing")
    with BOM.open(encoding="utf-8",newline="") as f:
        reader=csv.DictReader(f); rows=list(reader); fields=reader.fieldnames or []
    required={"line_id","manufacturer","exact_mpn","country_of_origin","manufacturing_site","ownership_screen","datasheet_url","status"}
    if not required.issubset(fields): errors.append("BOM schema missing required evidence columns")
    ids=[r["line_id"] for r in rows]
    if len(ids)!=len(set(ids)): errors.append("duplicate BOM line IDs")
    if any(r["status"]!="HOLD" for r in rows): errors.append("unverified BOM line incorrectly marked non-HOLD")
    if not rows: errors.append("BOM contains no rows")
if errors:
    print("FAIL"); print("\n".join(errors)); sys.exit(1)
print("PASS: package files present; envelope parameters match; four wheel placeholders present; BOM schema/IDs/HOLD states valid.")
print("LIMIT: this is a document/code consistency test, not CAD-kernel, fit, FEA, safety, origin or physical validation.")
