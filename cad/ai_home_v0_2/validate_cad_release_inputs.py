#!/usr/bin/env python3
"""Evidence gate for AI HOME CAD/BOM release inputs.
Exit codes: 0 = input gate clear; 2 = engineering HOLD; 3 = input/schema error.
This tool does not validate geometry, safety, origin claims or a physical product.
"""
from __future__ import annotations
import argparse
import csv
import json
from pathlib import Path

BOM_REQUIRED = {
    "line_id", "part_id", "description", "part_class", "quantity_per_parent",
    "manufacturer", "manufacturer_part_number", "material_grade",
    "manufacturing_process", "mass_each_g", "actual_country_of_origin",
    "manufacturing_site", "ownership_screen", "source_evidence_url", "status",
}
INSTANCE_REQUIRED = {
    "instance_id", "assembly_id", "part_id", "instance_quantity",
    "installation_location", "orientation_or_datum", "source_cad_ref", "status",
}
UNKNOWN = {"", "TBD", "UNKNOWN", "N/A", "NOT VERIFIED", "HOLD"}

def value(row, key):
    return (row.get(key) or "").strip()

def read_csv(path: Path, required: set[str]):
    if not path.is_file():
        raise ValueError(f"Missing input file: {path}")
    with path.open(newline="", encoding="utf-8-sig") as stream:
        reader = csv.DictReader(stream)
        headers = reader.fieldnames or []
        missing = sorted(required - set(headers))
        duplicates = sorted({name for name in headers if headers.count(name) > 1})
        if missing:
            raise ValueError(f"{path}: missing columns: {', '.join(missing)}")
        if duplicates:
            raise ValueError(f"{path}: duplicate columns: {', '.join(duplicates)}")
        rows = list(reader)
    if not rows:
        raise ValueError(f"{path}: no data rows")
    for line, row in enumerate(rows, 2):
        if None in row or any(item is None for item in row.values()):
            raise ValueError(f"{path}: malformed CSV row {line}: column count mismatch")
    return rows

def is_unknown(item: str) -> bool:
    return item.strip().upper() in UNKNOWN

def audit(bom_rows, instance_rows):
    blockers = []
    part_ids = set()
    for line, row in enumerate(bom_rows, start=2):
        tag = f"BOM row {line} ({value(row, 'line_id') or '?'})"
        pid = value(row, "part_id")
        if is_unknown(pid) or pid in part_ids:
            blockers.append(f"{tag}: part_id missing/TBD or duplicated")
        part_ids.add(pid)
        if value(row, "part_class").upper() == "SUBSYSTEM_PLACEHOLDER":
            blockers.append(f"{tag}: subsystem placeholder is not a physical part")
        if value(row, "status").upper() not in {"APPROVED", "RELEASED"}:
            blockers.append(f"{tag}: status is not APPROVED/RELEASED")
        for field in ("manufacturer", "manufacturer_part_number", "material_grade",
                      "manufacturing_process", "mass_each_g", "actual_country_of_origin",
                      "manufacturing_site", "ownership_screen", "source_evidence_url"):
            if is_unknown(value(row, field)):
                blockers.append(f"{tag}: {field} is unresolved")
        try:
            qty = float(value(row, "quantity_per_parent"))
            if qty <= 0:
                raise ValueError
        except ValueError:
            blockers.append(f"{tag}: quantity_per_parent is not a positive verified number")

    instance_ids = set()
    for line, row in enumerate(instance_rows, start=2):
        tag = f"Instance row {line} ({value(row, 'instance_id') or '?'})"
        iid = value(row, "instance_id")
        if is_unknown(iid) or iid in instance_ids:
            blockers.append(f"{tag}: instance_id missing/TBD or duplicated")
        instance_ids.add(iid)
        part_id = value(row, "part_id")
        if part_id not in part_ids or is_unknown(part_id):
            blockers.append(f"{tag}: part_id does not resolve to a BOM part")
        if value(row, "status").upper() not in {"APPROVED", "RELEASED"}:
            blockers.append(f"{tag}: status is not APPROVED/RELEASED")
        for field in ("assembly_id", "instance_quantity", "installation_location",
                      "orientation_or_datum", "source_cad_ref"):
            if is_unknown(value(row, field)):
                blockers.append(f"{tag}: {field} is unresolved")
        try:
            qty = float(value(row, "instance_quantity"))
            if qty <= 0:
                raise ValueError
        except ValueError:
            blockers.append(f"{tag}: instance_quantity is not a positive verified number")
    return blockers

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--bom", type=Path, default=Path(__file__).parents[2] / "engineering/one-person-build/MASTER_BOM.csv")
    parser.add_argument("--instances", type=Path, default=Path(__file__).parents[2] / "engineering/one-person-build/ASSEMBLY_INSTANCE_REGISTER.csv")
    args = parser.parse_args()
    try:
        bom = read_csv(args.bom, BOM_REQUIRED)
        instances = read_csv(args.instances, INSTANCE_REQUIRED)
    except (OSError, UnicodeError, csv.Error, ValueError) as exc:
        print(json.dumps({"status": "INPUT_ERROR", "error": str(exc)}, indent=2))
        return 3
    blockers = audit(bom, instances)
    report = {
        "status": "HOLD" if blockers else "PASS_INPUT_GATE_ONLY",
        "bom_rows": len(bom),
        "assembly_instance_rows": len(instances),
        "blocker_count": len(blockers),
        "blockers": blockers,
        "limitations": [
            "No CAD geometry or interface fit is validated.",
            "Origin, ownership and source evidence require human review.",
            "A PASS is only an input-record gate, not manufacturing release or product validation."
        ]
    }
    print(json.dumps(report, indent=2))
    return 2 if blockers else 0

if __name__ == "__main__":
    raise SystemExit(main())
