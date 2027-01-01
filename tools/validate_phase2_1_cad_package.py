#!/usr/bin/env python3
"""Local CadQuery validation of the R04-derived Phase 2.1 source package.

Run from any working directory. All CAD inputs are resolved relative to this
script's repository location; the R04 builder stores assets under
cad/r04_reproduction/cad/{parts,step}, not repository-root cad/{parts,step}.
"""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path

import cadquery as cq

REPO_ROOT = Path(__file__).resolve().parents[1]
CAD_ROOT = REPO_ROOT / "cad" / "r04_reproduction"
PARTS = CAD_ROOT / "cad" / "parts"
STEPS = CAD_ROOT / "cad" / "step"
REPORTS = CAD_ROOT / "reports"
MASTER = STEPS / "PUI89_AI_HOME_MASTER_COMPOUND_R04.step"
STL = STEPS / "PUI89_AI_HOME_MASTER_COMPOUND_R04.stl"
EXPECTED_PARTS = 20
EXPECTED_WHEELS = 4
EXPECTED_BBOX_MM = [270.0, 320.0, 304.0]


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def validate() -> dict:
    if not PARTS.is_dir():
        raise FileNotFoundError(f"R04 part directory not found: {PARTS}")
    if not MASTER.is_file():
        raise FileNotFoundError(f"R04 master STEP not found: {MASTER}")
    if not STL.is_file():
        raise FileNotFoundError(f"R04 master STL not found: {STL}")

    files = sorted(PARTS.glob("*.step"))
    wheels = sorted(PARTS.glob("*wheel_*REFERENCE.step"))
    if len(files) != EXPECTED_PARTS:
        raise ValueError(f"Expected {EXPECTED_PARTS} STEP parts, got {len(files)}")
    if len(wheels) != EXPECTED_WHEELS:
        raise ValueError(f"Expected exactly {EXPECTED_WHEELS} wheel STEP parts, got {len(wheels)}")

    for path in files:
        shape = cq.importers.importStep(str(path)).val()
        if len(shape.Solids()) != 1 or not all(s.isValid() for s in shape.Solids()):
            raise ValueError(f"Invalid or non-single-solid STEP part: {path.name}")

    master = cq.importers.importStep(str(MASTER)).val()
    bbox = master.BoundingBox()
    actual = [round(bbox.xlen, 3), round(bbox.ylen, 3), round(bbox.zlen, 3)]
    solids = master.Solids()
    if len(solids) != EXPECTED_PARTS or not all(s.isValid() for s in solids):
        raise ValueError(f"Master STEP must contain {EXPECTED_PARTS} valid solids; got {len(solids)}")
    if actual != EXPECTED_BBOX_MM:
        raise ValueError(f"Master STEP envelope mismatch: {actual} != {EXPECTED_BBOX_MM}")
    if STL.stat().st_size <= 0:
        raise ValueError("Master STL is empty")

    return {
        "status": "PASS_CAD_SOURCE_PACKAGE",
        "repository_root": str(REPO_ROOT),
        "cad_root": str(CAD_ROOT),
        "part_count": len(files),
        "valid_part_solids": len(files),
        "wheel_count": len(wheels),
        "master_solids": len(solids),
        "invalid_solids": 0,
        "bbox_mm": actual,
        "stl_bytes": STL.stat().st_size,
        "master_step_sha256": sha256(MASTER),
        "master_stl_sha256": sha256(STL),
        "freecad_fcstd": "NOT TESTED — FreeCAD runtime required",
        "limitations": [
            "Static STEP geometry only; no moving wheel/suspension swept-volume proof.",
            "No FEA, mass/CoG, physical EVT, supplier, COO or manufacturing validation.",
            "The 270 x 320 x 304 mm envelope remains a provisional owner target."
        ]
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=REPORTS / "PHASE2_1_PACKAGE_VALIDATION.json")
    args = parser.parse_args()
    try:
        result = validate()
    except (OSError, ValueError) as exc:
        print(json.dumps({"status": "FAIL_HOLD", "error": str(exc)}, indent=2))
        return 1
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(result, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
