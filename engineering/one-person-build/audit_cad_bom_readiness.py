#!/usr/bin/env python3
"""Row-level BOM and assembly-instance readiness report for AI HOME.

Uses the authoritative fail-closed validator and adds a deterministic missing-field
worklist. It never treats placeholders as physical components or authorizes release.
"""
from __future__ import annotations

import argparse
import csv
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(Path(__file__).resolve().parent))
import validate_cad_release_inputs as validator


def unresolved_fields(row: dict, required: set[str]) -> list[str]:
    return sorted(
        field for field in required
        if validator.is_unknown(validator.value(row, field))
    )


def row_worklist(rows: list[dict], required: set[str], id_field: str, kind: str) -> list[dict]:
    result = []
    for line, row in enumerate(rows, 2):
        missing = unresolved_fields(row, required)
        record_id = validator.value(row, id_field) or "UNASSIGNED"
        if missing or validator.value(row, "status").upper() not in validator.APPROVED:
            result.append({
                "csv_line": line,
                "record_id": record_id,
                "part_id": validator.value(row, "part_id") or "UNASSIGNED",
                "status": validator.value(row, "status") or "EMPTY",
                "unresolved_required_fields": missing,
                "status_not_approved": validator.value(row, "status").upper() not in validator.APPROVED,
                "record_type": kind,
            })
    return result


def report(bom_path: Path, instances_path: Path) -> dict:
    bom = validator.read_csv(bom_path, validator.BOM_REQUIRED)
    instances = validator.read_csv(instances_path, validator.INSTANCE_REQUIRED)
    blockers = validator.audit(bom, instances)
    bom_work = row_worklist(bom, validator.BOM_REQUIRED, "line_id", "BOM")
    instance_work = row_worklist(instances, validator.INSTANCE_REQUIRED, "instance_id", "ASSEMBLY_INSTANCE")
    return {
        "schema": "pui89.ai-home.cad-bom-readiness-report.v1",
        "status": "HOLD" if blockers else "PASS_INPUT_RECORD_GATE_ONLY",
        "manufacturing_release_authorized": False,
        "bom_row_count": len(bom),
        "assembly_instance_row_count": len(instances),
        "bom_rows_requiring_action": len(bom_work),
        "assembly_instance_rows_requiring_action": len(instance_work),
        "placeholder_bom_rows": sum(
            validator.value(row, "part_class").upper() == "SUBSYSTEM_PLACEHOLDER"
            for row in bom
        ),
        "unresolved_bom_field_count": sum(len(row["unresolved_required_fields"]) for row in bom_work),
        "unresolved_instance_field_count": sum(len(row["unresolved_required_fields"]) for row in instance_work),
        "validator_blocker_count": len(blockers),
        "bom_worklist": bom_work,
        "assembly_instance_worklist": instance_work,
        "validator_blockers": blockers,
        "limitations": [
            "Missing-field counts are administrative completeness indicators, not evidence of engineering quality.",
            "This report does not create or select parts, MPNs, dimensions, mass, COO, ownership or supplier evidence.",
            "A structurally complete record does not authenticate its claims or prove CAD geometry, fit, serviceability or safety.",
            "No PASS from this report authorizes procurement, fabrication, charging, energisation, powered movement, EVT or manufacturing release."
        ],
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--bom", type=Path, default=ROOT / "engineering/one-person-build/MASTER_BOM.csv")
    parser.add_argument("--instances", type=Path, default=ROOT / "engineering/one-person-build/ASSEMBLY_INSTANCE_REGISTER.csv")
    args = parser.parse_args()
    try:
        result = report(args.bom, args.instances)
    except (OSError, UnicodeError, csv.Error, ValueError) as exc:
        print(json.dumps({"status": "INPUT_ERROR", "error": str(exc)}, indent=2))
        return 3
    print(json.dumps(result, indent=2))
    return 2 if result["validator_blocker_count"] else 0


if __name__ == "__main__":
    raise SystemExit(main())
