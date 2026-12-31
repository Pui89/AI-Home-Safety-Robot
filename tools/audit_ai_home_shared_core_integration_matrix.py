"""Structural audit for the AI HOME 95-function Shared AI Core mapping.

This audit proves traceability/classification only. It deliberately cannot
promote implementation, software verification, hardware verification or PASS.
"""
import csv
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MATRIX = ROOT / "docs/AI_HOME_SHARED_CORE_95_FUNCTION_INTEGRATION_MATRIX_V0.1.csv"
MASTER = ROOT / "engineering/one-person-build/AI_HOME_MASTER_95_FUNCTION_COVERAGE_REGISTER.csv"
ALLOWED_CLASSES = {
    "MIXED_MOTION_POWER", "SENSOR_AND_ENVIRONMENT", "PERCEPTION",
    "PRIVACY_HARDWARE_POLICY", "SHARED_INTELLIGENCE_AND_EVENT",
    "PRODUCT_PLATFORM", "MIXED_SENSING_MOTION_SAFETY",
    "HARDWARE_TELEMETRY_SAFETY", "NAVIGATION_AND_SAFETY",
    "ELECTRICAL_MECHANICAL_SAFETY", "DIAGNOSTICS_SECURITY_PLATFORM",
}
REQUIRED = {
    "function_id", "function_name", "function_class", "shared_core_role",
    "ai_home_adapter_or_subsystem", "hardware_or_external_dependency",
    "minimum_verification_evidence", "current_product_status",
}


def _read(path):
    with path.open(newline="", encoding="utf-8-sig") as handle:
        return list(csv.DictReader(handle))


def audit():
    master_rows = _read(MASTER)
    matrix_rows = _read(MATRIX)
    master = {row["function_id"]: row["function_name"] for row in master_rows}
    problems = []
    ids = [row.get("function_id", "").strip() for row in matrix_rows]
    if len(master) != 95:
        problems.append(f"Expected 95 master functions, found {len(master)}")
    if len(matrix_rows) != 95:
        problems.append(f"Expected 95 matrix rows, found {len(matrix_rows)}")
    if len(ids) != len(set(ids)):
        problems.append("Duplicate function IDs")
    for row in matrix_rows:
        fid = row.get("function_id", "").strip()
        if fid not in master:
            problems.append(f"Unknown function ID: {fid}")
            continue
        if row.get("function_name", "").strip() != master[fid]:
            problems.append(f"{fid}: function name differs from canonical master")
        if row.get("function_class") not in ALLOWED_CLASSES:
            problems.append(f"{fid}: invalid function_class")
        for field in REQUIRED:
            if not row.get(field, "").strip():
                problems.append(f"{fid}: missing {field}")
        if row.get("current_product_status") != "NOT_VERIFIED":
            problems.append(f"{fid}: mapping must not promote product verification")
        if row.get("product_pass") != "NO":
            problems.append(f"{fid}: product_pass must remain NO")
    result = {
        "status": "PASS_TRACEABILITY_AND_CLASSIFICATION_ONLY" if not problems else "HOLD",
        "master_count": len(master_rows),
        "matrix_count": len(matrix_rows),
        "matched_count": len(set(ids) & set(master)),
        "product_verified_count": 0,
        "product_pass_count": 0,
        "blocker_count": len(problems),
        "blockers": problems,
        "limitation": "This is a mapping audit only; it executes no product function, authenticates no runtime evidence and closes no physical gate.",
    }
    return result


if __name__ == "__main__":
    result = audit()
    print(json.dumps(result, indent=2))
    raise SystemExit(0 if result["blocker_count"] == 0 else 2)
