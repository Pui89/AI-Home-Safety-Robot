#!/usr/bin/env python3
"""Fail-closed inventory of AI HOME factory-release digital artifacts.

This tool inventories repository files only. Presence is not a quality PASS and
does not validate geometry, manufacturability, electrical safety, suppliers,
or physical hardware.
"""
from __future__ import annotations
import hashlib
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
REQUIRED = {
    "native_freecad_master": {".fcstd"},
    "step_exports": {".step", ".stp"},
    "mesh_exports": {".stl"},
    "editable_2d_drawings": {".dxf"},
    "controlled_2d_pdfs": {".pdf"},
    "kicad_schematic": {".kicad_sch"},
    "kicad_pcb": {".kicad_pcb"},
}

def inventory():
    files = [p for p in ROOT.rglob("*") if p.is_file()
             and ".git" not in p.parts and "__pycache__" not in p.parts]
    categories, missing = {}, []
    for name, extensions in REQUIRED.items():
        matches = sorted(p for p in files if p.suffix.lower() in extensions
                         and any(p.is_relative_to(ROOT / folder)
                                 for folder in ("cad", "electronics", "engineering")))
        entries = [{"path": p.relative_to(ROOT).as_posix(),
                    "size_bytes": p.stat().st_size,
                    "sha256": hashlib.sha256(p.read_bytes()).hexdigest()}
                   for p in matches]
        categories[name] = {"count": len(entries), "files": entries}
        if not entries:
            missing.append(name)
    return {
        "schema": "pui89.ai-home.cad-release-artifact-inventory.v1",
        "status": "HOLD" if missing else "PRESENT_REQUIRES_TECHNICAL_VALIDATION",
        "release_ready": False,
        "categories": categories,
        "missing_categories": missing,
        "limitations": [
            "File presence does not establish correct revision, valid geometry, complete assembly, drawing tolerances, or manufacturing suitability.",
            "Native FreeCAD open/recompute/save/close/reopen must be executed in a supported FreeCAD environment.",
            "Supplier STEP, datasheet, COO, ownership/control and physical inspection evidence are not verified by this inventory.",
            "Electrical schematic/PCB presence does not establish design review, ERC/DRC, safety or EMC compliance.",
            "No inventory result authorizes procurement, fabrication, energizing, powered movement or EVT."
        ]
    }

def main():
    report = inventory()
    print(json.dumps(report, indent=2, ensure_ascii=False))
    return 0 if report["status"] == "PRESENT_REQUIRES_TECHNICAL_VALIDATION" else 2

if __name__ == "__main__":
    sys.exit(main())
