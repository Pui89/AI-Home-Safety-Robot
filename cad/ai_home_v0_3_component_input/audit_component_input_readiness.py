#!/usr/bin/env python3
"""Actionable, component-level readiness report for the AI HOME input package.

This report reuses the authoritative package validator. It adds prioritised
work queues without weakening any provenance or engineering gate.
Exit codes: 0 = no validator blockers (review only); 2 = HOLD; 3 = input error.
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))
from validate_component_package import PackageInputError, audit as validate_package


def classify(blocker: str) -> str:
    lower = blocker.lower()
    if "provenance gate" in lower or "evidence" in lower or "datasheet" in lower:
        return "PRIMARY_EVIDENCE_AND_PROVENANCE"
    if "interface" in lower:
        return "MATING_INTERFACES"
    if "manifest" in lower or "package" in lower:
        return "PACKAGE_CONTROL"
    if "component" in lower or "manufacturer" in lower or "mpn" in lower:
        return "COMPONENT_IDENTITY_AND_CONFIGURATION"
    return "FILE_INTEGRITY_AND_SCHEMA"


def next_action(group: str) -> str:
    return {
        "PRIMARY_EVIDENCE_AND_PROVENANCE": (
            "Collect primary-source manufacturer datasheet, manufacturer STEP, "
            "lot/serial-specific COO, beneficial ownership/control chain, sub-tier "
            "provenance, and documented Founder approval; verify each document independently."
        ),
        "MATING_INTERFACES": (
            "Identify both real components, define mating datums and dimension/tolerance "
            "pairs in mm, and attach interface-specific primary evidence."
        ),
        "PACKAGE_CONTROL": (
            "Correct manifest/schema issues while keeping release_authorization=false."
        ),
        "COMPONENT_IDENTITY_AND_CONFIGURATION": (
            "Enter an exact manufacturer, MPN, revision, quantity, mass and dimensions "
            "only when supported by primary evidence; screen actual manufacturing site "
            "and ownership/sub-tier control."
        ),
        "FILE_INTEGRITY_AND_SCHEMA": (
            "Supply safe package-relative native CAD, STEP and datasheet files; recompute "
            "SHA-256 from their exact bytes and correct malformed register fields."
        ),
    }[group]


def report(package: Path) -> dict:
    result = validate_package(package.resolve())
    blockers = result["blockers"]
    groups = {}
    for item in blockers:
        key = classify(item)
        groups.setdefault(key, []).append(item)
    work_queue = [
        {
            "priority": index + 1,
            "workstream": key,
            "blocker_count": len(items),
            "next_action": next_action(key),
            "blockers": items,
        }
        for index, (key, items) in enumerate(
            sorted(groups.items(), key=lambda pair: (-len(pair[1]), pair[0]))
        )
    ]
    return {
        "schema": "pui89.ai-home.component-input-readiness-report.v1",
        "status": result["status"],
        "review_readiness_only": result["status"] == "READY_FOR_INDEPENDENT_ENGINEERING_REVIEW",
        "manufacturing_release_authorized": False,
        "component_rows": result["component_rows"],
        "interface_rows": result["interface_rows"],
        "evidence_rows": result["evidence_rows"],
        "provenance_required_evidence_groups_per_component": result["provenance_required_evidence_groups"],
        "provenance_complete_component_count": result["provenance_complete_component_count"],
        "blocker_count": len(blockers),
        "work_queue": work_queue,
        "limitations": result["limitations"] + [
            "This report does not authenticate documents, contact suppliers, approve a component, "
            "or authorize procurement, fabrication, charging, energisation or powered motion."
        ],
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--package", type=Path, default=ROOT)
    args = parser.parse_args()
    try:
        result = report(args.package)
    except (OSError, UnicodeError, PackageInputError, ValueError) as exc:
        print(json.dumps({"status": "INPUT_ERROR", "error": str(exc)}, indent=2))
        return 3
    print(json.dumps(result, indent=2))
    return 2 if result["blocker_count"] else 0


if __name__ == "__main__":
    raise SystemExit(main())
