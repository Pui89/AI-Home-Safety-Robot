#!/usr/bin/env python3
"""Non-destructive STEP geometry inventory for PUI89 AI HOME R05 intake.

Requires CadQuery 2.8+ (open-source). This tool inventories geometry only.
It does not infer part numbers, material, density, mass, fit, manufacturability,
assembly intent, safety, or country of origin.
"""
from __future__ import annotations
import argparse
import csv
import hashlib
import json
import sys
from pathlib import Path
from typing import Any

try:
    import cadquery as cq
except ImportError as exc:
    raise SystemExit("CadQuery is required. Install a compatible open-source CadQuery release.") from exc


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def shape_inventory(path: Path) -> dict[str, Any]:
    wp = cq.importers.importStep(str(path))
    shape = wp.val()
    solids = shape.Solids()
    rows = []
    for index, solid in enumerate(solids, start=1):
        bb = solid.BoundingBox()
        com = solid.Center()
        rows.append({
            "solid_index": index,
            "geometry_valid": bool(solid.isValid()),
            "volume_mm3": float(solid.Volume()),
            "bbox_x_mm": float(bb.xlen),
            "bbox_y_mm": float(bb.ylen),
            "bbox_z_mm": float(bb.zlen),
            "com_x_mm": float(com.x),
            "com_y_mm": float(com.y),
            "com_z_mm": float(com.z),
            "material": None,
            "density_kg_per_mm3": None,
            "mass_kg": None,
            "part_number": None,
            "disposition": "GEOMETRY_ONLY_REVIEW_REQUIRED",
        })
    return {
        "file_name": path.name,
        "file_size_bytes": path.stat().st_size,
        "sha256": sha256(path),
        "cadquery_version": getattr(cq, "__version__", "unknown"),
        "solid_count": len(solids),
        "all_solids_valid": bool(rows) and all(r["geometry_valid"] for r in rows),
        "solids": rows,
        "limitations": [
            "STEP geometry inventory only; no native parametric feature history.",
            "No part number, quantity, material, density, mass, tolerance, finish or origin is inferred.",
            "No assembly completeness, interference, clearance, strength, thermal, electrical or safety validation.",
            "Confirm STEP units and coordinate transforms against the controlled source before using dimensions.",
        ],
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input_dir", type=Path, help="Directory containing .step/.stp files")
    parser.add_argument("--out", type=Path, default=Path("ai_home_step_inventory"),
                        help="Output file prefix")
    args = parser.parse_args()
    if not args.input_dir.is_dir():
        parser.error(f"Input directory does not exist: {args.input_dir}")
    files = sorted([*args.input_dir.glob("*.step"), *args.input_dir.glob("*.stp"),
                    *args.input_dir.glob("*.STEP"), *args.input_dir.glob("*.STP")])
    if not files:
        parser.error("No STEP files found; no empty/complete audit will be reported.")
    results = []
    for path in files:
        try:
            results.append(shape_inventory(path))
        except Exception as exc:
            results.append({
                "file_name": path.name,
                "file_size_bytes": path.stat().st_size,
                "sha256": sha256(path),
                "error": f"{type(exc).__name__}: {exc}",
                "disposition": "IMPORT_FAILED_HOLD",
            })
    args.out.parent.mkdir(parents=True, exist_ok=True)
    json_path = args.out.with_suffix(".json")
    csv_path = args.out.with_suffix(".csv")
    json_path.write_text(json.dumps({
        "audit_type": "STEP_GEOMETRY_INVENTORY_ONLY",
        "input_directory": str(args.input_dir),
        "file_count": len(files),
        "results": results,
    }, indent=2), encoding="utf-8")
    fields = [
        "file_name", "file_size_bytes", "sha256", "solid_index", "solid_count",
        "geometry_valid", "volume_mm3", "bbox_x_mm", "bbox_y_mm", "bbox_z_mm",
        "com_x_mm", "com_y_mm", "com_z_mm", "material", "density_kg_per_mm3",
        "mass_kg", "part_number", "disposition", "error",
    ]
    with csv_path.open("w", newline="", encoding="utf-8-sig") as f:
        writer = csv.DictWriter(f, fieldnames=fields, extrasaction="ignore")
        writer.writeheader()
        for result in results:
            if result.get("solids"):
                for solid in result["solids"]:
                    writer.writerow({**result, **solid})
            else:
                writer.writerow(result)
    print(json.dumps({
        "files": len(files),
        "json": str(json_path),
        "csv": str(csv_path),
        "all_imported": all("error" not in r for r in results),
    }, indent=2))
    return 0 if all("error" not in r for r in results) else 2


if __name__ == "__main__":
    sys.exit(main())
