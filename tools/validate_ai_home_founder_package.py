#!/usr/bin/env python3
"""Dependency-free consistency gate for the AI HOME Founder engineering package."""
from __future__ import annotations

import json
import re
from pathlib import Path

REQUIRED_FILES = (
    "docs/PRODUCT_REQUIREMENTS.md",
    "docs/SAFETY_AND_CYBERSECURITY_REQUIREMENTS.md",
    "docs/AI_HOME_FOUNDER_ENGINEERING_INPUT_PACKAGE_REV_A.md",
    "docs/AI_HOME_12_DOMAIN_QUALIFICATION_RELEASE_MATRIX_V1.0.md",
    "docs/AI_HOME_SENSOR_SIGNAL_ICD_AND_CAMERA_PLACEMENT_V1.0.md",
    "config/ai_home_sensor_signal_icd_v1.json",
    "config/ai_home_camera_sensor_placement_v1.json",
    "config/ai_home_power_thermal_budget_v1.json",
    "docs/AI_HOME_PHYSICAL_END_TO_END_QUALIFICATION_PLAN_V1.0.md",
    "docs/requirements/AI_HOME_PHYSICAL_PRIVACY_SHUTTER_V1.md",
)
ID_PATTERNS = {
    "product": re.compile(r"HOME-REQ-(\d{3})"),
    "safety": re.compile(r"HOME-SAF-(\d{3})"),
    "cybersecurity": re.compile(r"HOME-CYB-(\d{3})"),
}


def validate(root: Path) -> dict:
    root = Path(root)
    findings: list[str] = []
    missing = [p for p in REQUIRED_FILES if not (root / p).is_file()]
    findings.extend(f"MISSING_FILE:{p}" for p in missing)

    prs_path = root / "docs/AI_HOME_FOUNDER_PRODUCT_REQUIREMENTS_SPEC_REV_A.md"
    prs = prs_path.read_text(encoding="utf-8") if prs_path.is_file() else ""
    counts = {}
    expected = {"product": 13, "safety": 9, "cybersecurity": 10}
    for group, pattern in ID_PATTERNS.items():
        values = pattern.findall(prs)
        counts[group] = len(values)
        if len(values) != len(set(values)):
            findings.append(f"DUPLICATE_{group.upper()}_REQUIREMENT_ID")
        wanted = {f"{n:03d}" for n in range(1, expected[group] + 1)}
        absent = sorted(wanted - set(values))
        extra = sorted(set(values) - wanted)
        if absent:
            findings.append(f"MISSING_{group.upper()}_IDS:{','.join(absent)}")
        if extra:
            findings.append(f"UNEXPECTED_{group.upper()}_IDS:{','.join(extra)}")

    matrix_path = root / "docs/AI_HOME_12_DOMAIN_QUALIFICATION_RELEASE_MATRIX_V1.0.md"
    matrix = matrix_path.read_text(encoding="utf-8") if matrix_path.is_file() else ""
    domain_ids = re.findall(r"\|\s*(AIH-Q-\d{2})\s*\|", matrix)
    if len(domain_ids) != 12 or len(set(domain_ids)) != 12:
        findings.append(f"QUALIFICATION_DOMAIN_COUNT_INVALID:{len(domain_ids)}")
    if not re.search(r"AIH-Q-03[^\n]*\|\s*FAIL\s*\|", matrix):
        findings.append("CRITICAL_DRIVE_STOPPING_FAILURE_NOT_RETAINED")

    power_path = root / "config/ai_home_power_thermal_budget_v1.json"
    power = {}
    if power_path.is_file():
        try:
            power = json.loads(power_path.read_text(encoding="utf-8"))
            if power.get("status") != "TEMPLATE_HOLD":
                findings.append("POWER_BUDGET_STATUS_MUST_REMAIN_TEMPLATE_HOLD")
            required_nulls = (
                power.get("battery", {}).get("nominal_voltage_v"),
                power.get("battery", {}).get("capacity_ah"),
                power.get("battery", {}).get("maximum_continuous_power_w"),
            )
            if any(value is not None for value in required_nulls):
                findings.append("POWER_INPUTS_CHANGED_REQUIRES_EVIDENCE_REVIEW")
        except (json.JSONDecodeError, AttributeError) as exc:
            findings.append(f"POWER_BUDGET_INVALID_JSON:{type(exc).__name__}")

    return {
        "document_id": "AIH-FOUNDER-PACKAGE-CONSISTENCY-001",
        "status": "PASS_STRUCTURAL_CHECK" if not findings else "FAIL",
        "requirement_counts": counts,
        "qualification_domain_count": len(domain_ids),
        "required_source_file_count": len(REQUIRED_FILES),
        "missing_source_files": missing,
        "finding_count": len(findings),
        "findings": findings,
        "limitations": [
            "Structural/document consistency only; not engineering approval.",
            "Does not verify CAD geometry, electrical safety, battery safety, AI performance, supplier provenance or physical tests.",
            "A PASS does not close any qualification domain or release procurement, energisation or mobility."
        ]
    }


if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parents[1])
    args = parser.parse_args()
    report = validate(args.root)
    print(json.dumps(report, indent=2, sort_keys=True))
    raise SystemExit(0 if report["status"] == "PASS_STRUCTURAL_CHECK" else 1)
