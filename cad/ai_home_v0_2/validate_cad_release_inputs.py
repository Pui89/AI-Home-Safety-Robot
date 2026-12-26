#!/usr/bin/env python3
"""Evidence gate for the AI HOME CAD/BOM release inputs.

Exit codes: 0 = all rows meet the configured release checks;
2 = engineering HOLD (expected for the current placeholder BOM);
3 = input/schema error.
This script does not validate geometry, safety, origin claims, or a physical product.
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

def read_csv(path: Path, required: set[str]):
    if not path.is_file():
        raise ValueError(f"Missing input file: {path}")
    with path.open(newline="", encoding="utf-8-sig") as stream:
        reader = csv.DictReader(stream)
        headers = set(reader.fieldnames or [])
        missing = sorted(required - headers)
        if missing:
            raise ValueError(f"{path}: missing columns: {', '.join(missing)}")
        rows = list(reader)
    if not rows:
        raise ValueError(f"{path}: no data rows")
    return rows

def is_unknown(value: str) -> bool:
    return value.strip().upper() in UNKNOWN

def audit(bom_rows, instance_rows):
    blockers = []
    part_ids = set()
    for i, row in enumerate(bom_rows, start=2):
        tag = f"BOM row {i} ({row.get('line_id','?')})"
        pid = row["part_id"].strip()
        if is_unknown(pid) or pid in part_ids:
            blockers.append(f"{tag}: part_id missing/TBD or duplicated")
        part_ids.add(pid)
        if row["part_class"].strip().upper() == "SUBSYSTEM_PLACEHOLDER":
            blockers.append(f"{tag}: subsystem placeholder is not a physical part")
        if row["status"].strip().upper() not in {"APPROVED", "RELEASED"}:
            blockers.append(f"{tag}: status is not APPROVED/RELEASED")
        for field in ("manufacturer", "manufacturer_part_number", "material_grade",
                      "manufacturing_process", "mass_each_g", "actual_country_of_origin",
                      "manufacturing_site", "ownership_screen", "source_evidence_url"):
            if is_unknown(row[field]):
                blockers.append(f"{tag}: {field} is unresolved")
        try:
            qty = float(row["quantity_per_parent"])
            if qty <= 0:
                raise ValueError
        except ValueError:
            blockers.append(f"{tag}: quantity_per_parent is not a positive verified number")
    instance_ids = set()
    for i, row in enumerate(instance_rows, start=2):
        tag = f"Instance row {i} ({row.get('instance_id','?')})"
        iid = row["instance_id"].strip()
        if is_unknown(iid) or iid in instance_ids:
            blockers.append(f"{tag}: instance_id missing/TBD or duplicated")
        instance_ids.add(iid)
        if row["part_id"].strip() not in part_ids or is_unknown(row["part_id"]):
            blockers.append(f"{tag}: part_id does not resolve to a BOM part")
        if row["status"].strip().upper() not in {"APPROVED", "RELEASED"}:
            blockers.append(f"{tag}: status is not APPROVED/RELEASED")
        for field in ("assembly_id", "instance_quantity", "installation_location",
                      "orientation_or_datum", "source_cad_ref"):
            if is_unknown(row[field]):
                blockers.append(f"{tag}: {field} is unresolved")
        try:
            qty = float(row["instance_quantity"])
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
    except (OSError, ValueError) as exc:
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
