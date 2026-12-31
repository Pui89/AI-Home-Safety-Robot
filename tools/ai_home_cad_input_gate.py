"""Fail-closed evidence gate for the AI HOME 13-row CAD input register."""
from pathlib import Path
import csv
import re

EVIDENCE_FIELDS = (
    "evidence_uri", "evidence_sha256", "reviewer",
    "approval_date", "approved_interface_ref",
)


def audit_cad_input_closure(path):
    with Path(path).open("r", encoding="utf-8-sig", newline="") as handle:
        reader = csv.DictReader(handle)
        fields = tuple(reader.fieldnames or ())
        rows = list(reader)
    missing_schema = tuple(field for field in EVIDENCE_FIELDS if field not in fields)
    results = []
    for row in rows:
        missing = list(missing_schema)
        for field in EVIDENCE_FIELDS:
            if field not in fields or not (row.get(field) or "").strip():
                missing.append(field)
        digest = (row.get("evidence_sha256") or "").strip()
        if digest and not re.fullmatch(r"[0-9a-fA-F]{64}", digest):
            missing.append("evidence_sha256_invalid")
        if (row.get("status") or "").strip().upper() != "CLOSED":
            missing.append("status_not_closed")
        results.append({"input_id": row.get("input_id", "UNKNOWN"), "missing": tuple(sorted(set(missing)))})
    ids = [row.get("input_id") for row in rows]
    duplicates = len(ids) != len(set(ids))
    eligible = bool(rows) and len(rows) == 13 and not duplicates and all(not item["missing"] for item in results)
    return {
        "row_count": len(rows),
        "duplicate_ids": duplicates,
        "eligible_for_engineering_review": eligible,
        "state": "ELIGIBLE_FOR_ENGINEERING_REVIEW" if eligible else "HOLD",
        "rows": tuple(results),
        "physical_geometry_verified": False,
    }
