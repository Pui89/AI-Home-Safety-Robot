"""Fail-closed audit of the AI HOME 95-function Shared AI Core integration matrix.

This verifies exact source traceability and reference-file presence only. It does
not execute functions or promote product/software/hardware verification.
"""
import csv
import json
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MATRIX = ROOT / "docs/AI_HOME_SHARED_CORE_95_FUNCTION_INTEGRATION_MATRIX_V0.1.csv"
MASTER = ROOT / "engineering/one-person-build/AI_HOME_MASTER_95_FUNCTION_COVERAGE_REGISTER.csv"
SOFTWARE = ROOT / "engineering/one-person-build/AI_HOME_SOFTWARE_FUNCTION_IMPLEMENTATION_TRACEABILITY.csv"
ALLOWED_CLASSES = {
    "MIXED_MOTION_POWER", "SENSOR_AND_ENVIRONMENT", "PERCEPTION",
    "PRIVACY_HARDWARE_POLICY", "SHARED_INTELLIGENCE_AND_EVENT",
    "PRODUCT_PLATFORM", "MIXED_SENSING_MOTION_SAFETY",
    "HARDWARE_TELEMETRY_SAFETY", "NAVIGATION_AND_SAFETY",
    "ELECTRICAL_MECHANICAL_SAFETY", "DIAGNOSTICS_SECURITY_PLATFORM",
}
ALLOWED_SOFTWARE = {
    "SOFTWARE_CONTRACT_TESTED", "PARTIAL_SOFTWARE_CONTRACT_TESTED",
    "ADAPTER_CONTRACT_ONLY", "PROHIBITED_CAPABILITY_GUARD_TESTED",
    "NOT_IMPLEMENTED",
}
REQUIRED = {
    "function_id", "function_name", "function_class", "shared_core_capabilities",
    "ai_home_adapter_or_subsystem", "hardware_or_external_dependency",
    "existing_software_status", "existing_code_reference", "existing_test_reference",
    "remaining_product_boundary", "next_action", "minimum_verification_evidence",
    "current_product_status", "product_pass",
}


def read_csv(path):
    with path.open(newline="", encoding="utf-8-sig") as handle:
        return list(csv.DictReader(handle))


def audit():
    master_rows = read_csv(MASTER)
    software_rows = read_csv(SOFTWARE)
    matrix_rows = read_csv(MATRIX)
    master = {row["function_id"]: row["function_name"] for row in master_rows}
    software = {row["function_id"]: row for row in software_rows}
    problems = []
    ids = [row.get("function_id", "").strip() for row in matrix_rows]
    if len(master) != 95:
        problems.append(f"Expected 95 master functions, found {len(master)}")
    if len(software) != 95:
        problems.append(f"Expected 95 software trace rows, found {len(software)}")
    if len(matrix_rows) != 95:
        problems.append(f"Expected 95 matrix rows, found {len(matrix_rows)}")
    if len(ids) != len(set(ids)):
        problems.append("Duplicate function IDs")
    for row in matrix_rows:
        fid = row.get("function_id", "").strip()
        if fid not in master or fid not in software:
            problems.append(f"Unknown/untraceable function ID: {fid}")
            continue
        source = software[fid]
        if row.get("function_name", "").strip() != master[fid]:
            problems.append(f"{fid}: function name differs from canonical master")
        if row.get("function_name") != source["function_name_from_master"]:
            problems.append(f"{fid}: function name differs from software traceability")
        if row.get("function_class") not in ALLOWED_CLASSES:
            problems.append(f"{fid}: invalid function_class")
        for field in REQUIRED:
            if not row.get(field, "").strip():
                problems.append(f"{fid}: missing {field}")
        if row.get("existing_software_status") != source["software_status"]:
            problems.append(f"{fid}: software status drift")
        if row.get("existing_code_reference") != source["code_reference"]:
            problems.append(f"{fid}: code reference drift")
        if row.get("existing_test_reference") != source["test_reference"]:
            problems.append(f"{fid}: test reference drift")
        if row.get("remaining_product_boundary") != source["remaining_product_boundary"]:
            problems.append(f"{fid}: product boundary drift")
        if row.get("next_action") != source["next_action"]:
            problems.append(f"{fid}: next action drift")
        if row.get("existing_software_status") not in ALLOWED_SOFTWARE:
            problems.append(f"{fid}: invalid software status")
        for field in ("existing_code_reference", "existing_test_reference"):
            for ref in [item.strip() for item in row[field].split(";") if item.strip()]:
                if not (ROOT / ref).is_file():
                    problems.append(f"{fid}: missing referenced file {ref}")
        if row.get("current_product_status") != "NOT_VERIFIED":
            problems.append(f"{fid}: mapping must not promote product verification")
        if row.get("product_pass") != "NO":
            problems.append(f"{fid}: product_pass must remain NO")
    counts = Counter(row.get("existing_software_status", "") for row in matrix_rows)
    result = {
        "status": "PASS_TRACEABILITY_AND_CLASSIFICATION_ONLY" if not problems else "HOLD",
        "master_count": len(master_rows),
        "software_traceability_count": len(software_rows),
        "matrix_count": len(matrix_rows),
        "matched_count": len(set(ids) & set(master) & set(software)),
        "software_status_counts": dict(sorted(counts.items())),
        "product_verified_count": 0,
        "product_pass_count": 0,
        "blocker_count": len(problems),
        "blockers": problems,
        "limitation": "This audit checks canonical names/statuses, exact source/test references and file presence only; it does not execute each referenced test, inspect runtime behaviour, authenticate evidence or close hardware gates.",
    }
    return result


if __name__ == "__main__":
    result = audit()
    print(json.dumps(result, indent=2))
    raise SystemExit(0 if result["blocker_count"] == 0 else 2)
