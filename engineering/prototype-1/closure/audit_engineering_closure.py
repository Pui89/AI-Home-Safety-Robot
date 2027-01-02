#!/usr/bin/env python3
"""Fail-closed audit of the AI HOME Prototype 1 engineering-closure inputs.

This checks repository register structure and preserves evidence-based HOLD/NOT_RUN
states. It does not validate product design, fetch external evidence, run CAD/FEA,
or perform physical tests.
"""
from __future__ import annotations

import argparse
import csv
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
PATHS = {
    "new_functions": ROOT / "engineering/one-person-build/AI_HOME_MASTER_95_FUNCTION_COVERAGE_REGISTER.csv",
    "p1_subitems": ROOT / "engineering/one-person-build/AI_HOME_P1_FUNCTION_COVERAGE_REGISTER.csv",
    "legacy_scope_audit": ROOT / "engineering/prototype-1/AI_HOME_135_FUNCTION_SCOPE_RECONCILIATION_AUDIT_2027-01-02.md",
    "interfaces": ROOT / "engineering/prototype-1/closure/AI_HOME_P1_INTERFACE_CONTROL_REGISTER_V0.1.csv",
    "bom_intake": ROOT / "engineering/prototype-1/closure/AI_HOME_P1_BOM_PROVENANCE_EVIDENCE_REGISTER_V0.1.csv",
    "physical_evt": ROOT / "engineering/prototype-1/closure/AI_HOME_P1_PHYSICAL_EVT_VERIFICATION_MATRIX_V0.1.csv",
    "physical_37": ROOT / "engineering/prototype-1/closure/AI_HOME_P1_PHYSICAL_VERIFICATION_37_REGISTER_V0.1.csv",
    "master_bom": ROOT / "engineering/one-person-build/MASTER_BOM.csv",
    "release_gates": ROOT / "engineering/one-person-build/AI_HOME_INTEGRATED_RELEASE_GATE_MATRIX.csv",
    "deliverables": ROOT / "engineering/prototype-1/closure/AI_HOME_PROTOTYPE_MANUFACTURING_DELIVERABLE_REGISTER_V0.1.csv",
    "mobility_decision": ROOT / "docs/engineering/AI_HOME_FOUNDER_DRIVE_ARCHITECTURE_DECISION_20270102.md",
    "compliance_policy": ROOT / "docs/engineering/PUI89_AI_HOME_GLOBAL_COMPLIANCE_BY_DESIGN_V1.0.md",
    "market_matrix": ROOT / "docs/engineering/AI_HOME_GLOBAL_MARKET_COMPLIANCE_MATRIX_V0.1.csv",
    "r04_geometry": ROOT / "cad/r04_reproduction/reports/PUI89_AI_HOME_R04_GEOMETRY_REPORT.json",
}
EXPECTED_INTERFACES = {
    "IF-DRV-L", "IF-DRV-R", "IF-CAS-L", "IF-CAS-R",
    "IF-PRIV-CAM-01", "IF-SAFE-ESTOP", "IF-SAFE-ENABLE",
}
EXPECTED_EVT = {
    "EVT-DIM-001", "EVT-MASS-001", "EVT-DRV-001", "EVT-CAS-001",
    "EVT-SAFE-001", "EVT-SAFE-002", "EVT-PRIV-001", "EVT-PWR-001",
    "EVT-THERM-001", "EVT-MOB-001",
}
ALLOWED_STATUS = {"PASS", "FAIL", "HOLD", "NOT RUN", "NOT_RUN", "PARTIAL"}


def read_csv(path: Path) -> tuple[list[str], list[dict[str, str]]]:
    with path.open("r", newline="", encoding="utf-8-sig") as handle:
        reader = csv.DictReader(handle)
        headers = reader.fieldnames or []
        if not headers or len(headers) != len(set(headers)):
            raise ValueError(f"{path}: missing or duplicate CSV headers")
        rows = list(reader)
        if any(None in row or any(value is None for value in row.values()) for row in rows):
            raise ValueError(f"{path}: malformed row width")
        return headers, rows


def audit(root: Path = ROOT) -> dict:
    paths = {key: root / path.relative_to(ROOT) for key, path in PATHS.items()}
    missing_files = [key for key, path in paths.items() if not path.is_file()]
    structural_errors: list[str] = []
    blockers: list[str] = []
    report: dict = {
        "schema": "pui89.ai-home.prototype1.engineering-closure-audit.v1",
        "product_id": "AIH-X1-001",
        "status": "HOLD",
        "structural_status": "NOT_CHECKED",
        "scope": {},
        "interfaces": {},
        "bom": {},
        "physical_evt": {},
        "physical_verification_37": {},
        "integrated_gates": {},
        "deliverables": {},
        "architecture_decision": {},
        "global_compliance": {},
        "r04_reference_geometry": {},
        "missing_files": missing_files,
        "structural_errors": structural_errors,
        "blockers": blockers,
        "manufacturing_release_authorized": False,
        "limitations": [
            "Repository/register audit only; no product design or engineering approval is implied.",
            "Does not fetch or authenticate external manufacturer, COO, ownership or supplier evidence.",
            "Does not open/recompute Native CAD, run FEA, inspect electrical hardware or execute physical tests.",
            "Does not authorize supplier contact, procurement, fabrication, energization, powered movement, EVT or manufacture.",
        ],
    }
    if missing_files:
        structural_errors.extend(f"required input file missing: {key}" for key in missing_files)
        report["structural_status"] = "FAIL"
        blockers.append("Required closure audit inputs are missing.")
        return report

    # Scope: preserve the evidenced New 95 population and explicitly block on Legacy 40.
    _, new_rows = read_csv(paths["new_functions"])
    new_ids = [row.get("function_id", "").strip() for row in new_rows]
    _, p1_subitem_rows = read_csv(paths["p1_subitems"])
    p1_subitem_ids = [row.get("function_id", "").strip() for row in p1_subitem_rows]
    p1_subitem_ids_unique = len(p1_subitem_ids) == len(set(p1_subitem_ids))
    if len(p1_subitem_rows) != 31 or not p1_subitem_ids_unique:
        structural_errors.append("Supplementary P1 sub-item register must retain its 31 unique source rows; it is not the Legacy 40 register.")
    expected_new = [f"MFR-{i:03d}" for i in range(1, 96)]
    scope_text = paths["legacy_scope_audit"].read_text(encoding="utf-8")
    legacy_source_recovered = "HOLD — SOURCE REQUIRED" not in scope_text and "HOLD — NOT RECONCILED" not in scope_text
    report["scope"] = {
        "new_function_count": len(new_rows),
        "new_function_ids_valid": new_ids == expected_new,
        "p1_subitem_count": len(p1_subitem_rows),
        "p1_subitem_ids_unique": p1_subitem_ids_unique,
        "legacy_function_count": 40 if legacy_source_recovered else 0,
        "legacy_source_status": "RECOVERED_REQUIRES_IMPORT_AUDIT" if legacy_source_recovered else "HOLD_SOURCE_NOT_RECOVERED",
        "required_total": 135,
        "reconciliation_status": "HOLD",
    }
    if len(new_rows) != 95 or new_ids != expected_new:
        structural_errors.append("New Function register must contain exactly MFR-001 through MFR-095 once each.")
    if len(p1_subitem_rows) == 30:
        blockers.append("Only 30 supplementary P1 sub-item rows are evidenced; they do not establish all sub-items for the 135-function scope.")
    if not legacy_source_recovered:
        blockers.append("Authoritative Legacy 40 source is not recovered; do not invent or infer its entries.")
    else:
        blockers.append("Legacy 40 source requires controlled import and sub-item reconciliation before 135 scope closure.")

    # Founder-selected mobility architecture: preserve the decision without treating it as design freeze.
    decision_text = paths["mobility_decision"].read_text(encoding="utf-8")
    required_decision_terms = (
        "PUI89-AIH-ADR-MOB-001", "Two powered fixed wheels", "Two passive caster wheels",
        "Architecture B remains the backup comparison", "WHL-FL", "WHL-FR", "WHL-RL", "WHL-RR",
        "NOT A PRODUCTION DESIGN FREEZE",
    )
    decision_complete = all(term in decision_text for term in required_decision_terms)
    report["architecture_decision"] = {
        "decision_id": "PUI89-AIH-ADR-MOB-001",
        "architecture_a_selected_for_development": decision_complete,
        "architecture_b_retained_as_backup": "Architecture B remains the backup comparison" in decision_text,
        "wheel_position_ids": ["WHL-FL", "WHL-FR", "WHL-RL", "WHL-RR"],
        "production_design_frozen": False,
        "status": "SELECTED_FOR_DEVELOPMENT_HOLD" if decision_complete else "INPUT_ERROR",
    }
    if not decision_complete:
        structural_errors.append("Founder mobility decision must preserve Architecture A, Architecture B backup and exactly four controlled wheel-position IDs without claiming design freeze.")
    else:
        blockers.append("Architecture A is selected for engineering development only; axle location, interfaces, loads, dynamic clearance and physical validation remain open.")

    # Global compliance-by-design: validate the 9-market / 14-workstream tracker without implying legal assessment.
    compliance_text = paths["compliance_policy"].read_text(encoding="utf-8")
    policy_complete = all(term in compliance_text for term in (
        "One Product Architecture. Multi-Market Compliance. Phased Global Launch.",
        "NOT CERTIFICATION OR MARKET APPROVAL", "country-by-country", "HOLD",
    ))
    matrix_headers, market_rows = read_csv(paths["market_matrix"])
    required_matrix_headers = {
        "matrix_id", "market_code", "requirement_area", "applicability_status",
        "official_legal_source", "applicable_standard_or_scheme", "verification_method",
        "required_evidence", "release_condition", "review_status",
    }
    missing_matrix_headers = sorted(required_matrix_headers - set(matrix_headers))
    market_codes = sorted({row.get("market_code", "").strip() for row in market_rows})
    market_ids = [row.get("matrix_id", "").strip() for row in market_rows]
    market_statuses = [row.get("applicability_status", "").strip().upper() for row in market_rows]
    review_statuses = [row.get("review_status", "").strip().upper() for row in market_rows]
    allowed_market_statuses = {"NOT_ASSESSED", "APPLICABLE", "NOT_APPLICABLE", "IN_DESIGN", "TEST_PLANNED", "TESTED", "CONFORMITY_DOCUMENTED", "HOLD", "RELEASED"}
    per_market_counts = {code: sum(1 for row in market_rows if row.get("market_code", "").strip() == code) for code in market_codes}
    if not policy_complete:
        structural_errors.append("Global Compliance by Design policy is missing required launch, evidence and non-certification controls.")
    if len(market_rows) != 126 or len(market_codes) != 9 or set(market_codes) != {"EU", "US", "UK", "CA", "AU", "JP", "KR", "SG", "TH"}:
        structural_errors.append("Global market matrix must preserve 126 rows across the nine controlled launch markets.")
    if missing_matrix_headers:
        structural_errors.append(f"Global market matrix is missing required columns: {', '.join(missing_matrix_headers)}.")
    if len(market_ids) != len(set(market_ids)) or any(not value for value in market_ids):
        structural_errors.append("Global market matrix IDs must be present and unique.")
    if any(count != 14 for count in per_market_counts.values()):
        structural_errors.append("Each of the nine market rows must retain 14 regulatory workstreams.")
    if any(status not in allowed_market_statuses for status in market_statuses):
        structural_errors.append("Global market matrix contains an unsupported applicability status.")
    if any(not status for status in review_statuses):
        structural_errors.append("Global market matrix contains an empty review_status.")
    not_assessed_count = sum(status == "NOT_ASSESSED" for status in market_statuses)
    released_count = sum(status == "RELEASED" for status in market_statuses)
    report["global_compliance"] = {
        "policy_present_and_controlled": policy_complete,
        "matrix_row_count": len(market_rows),
        "market_count": len(market_codes),
        "market_codes": market_codes,
        "workstreams_per_market": per_market_counts,
        "unique_matrix_ids": len(set(market_ids)),
        "not_assessed_row_count": not_assessed_count,
        "released_row_count": released_count,
        "market_release_authorized": False,
        "status": "NOT_ASSESSED" if not_assessed_count else "REQUIRES_EVIDENCE_REVIEW",
    }
    if not_assessed_count:
        blockers.append(f"Global compliance remains NOT_ASSESSED for {not_assessed_count} market/workstream rows; no country release is authorized by this tracker.")
    if released_count:
        blockers.append("One or more market matrix rows are marked RELEASED and require independent legal/conformity evidence review before any commercial release.")

    # Verify the reference-CAD topology matches the selected Architecture A development candidate.
    r04_geometry = json.loads(paths["r04_geometry"].read_text(encoding="utf-8"))
    r04_expected = {
        "drive_architecture": "A_DEVELOPMENT_CANDIDATE",
        "wheel_count": 4,
        "powered_fixed_wheel_count": 2,
        "passive_caster_wheel_count": 2,
        "drive_motor_reference_count": 2,
        "passive_caster_mount_reference_count": 2,
        "architecture_status": "DEVELOPMENT_CANDIDATE_NOT_FROZEN",
    }
    r04_mismatches = {key: {"expected": value, "actual": r04_geometry.get(key)}
                      for key, value in r04_expected.items() if r04_geometry.get(key) != value}
    report["r04_reference_geometry"] = {
        **{key: r04_geometry.get(key) for key in r04_expected},
        "topology_consistent": not r04_mismatches,
        "mismatches": r04_mismatches,
        "status": "REFERENCE_TOPOLOGY_PASS_NOT_PRODUCT_VALIDATION" if not r04_mismatches else "INPUT_ERROR",
    }
    if r04_mismatches:
        structural_errors.append("R04 reference CAD topology does not match the selected four-wheel Architecture A development candidate.")
    else:
        blockers.append("R04 Architecture A geometry is reference-only; motor/gearbox and caster mechanical interfaces, mass/CoG, dynamic clearance and physical performance remain unverified.")

    # Interfaces: exact expected interface inventory; PASS requires evidence and approval.
    _, interface_rows = read_csv(paths["interfaces"])
    interface_ids = [row.get("interface_id", "").strip() for row in interface_rows]
    interface_statuses = [row.get("status", "").strip().upper() for row in interface_rows]
    if set(interface_ids) != EXPECTED_INTERFACES or len(interface_ids) != len(EXPECTED_INTERFACES):
        structural_errors.append("Interface register must contain the seven required unique interface IDs.")
    if any(status not in ALLOWED_STATUS for status in interface_statuses):
        structural_errors.append("Interface register contains an unsupported status.")
    for row in interface_rows:
        if row.get("status", "").strip().upper() in {"PASS", "CLOSED", "APPROVED"} and not row.get("approval_ref", "").strip():
            structural_errors.append(f"{row.get('interface_id')}: PASS requires approval_ref.")
    report["interfaces"] = {
        "row_count": len(interface_rows),
        "required_row_count": 7,
        "unique_ids": len(set(interface_ids)),
        "status_counts": {status: interface_statuses.count(status) for status in sorted(set(interface_statuses))},
        "status": "HOLD" if any(s != "PASS" for s in interface_statuses) else "REQUIRES_INDEPENDENT_REVIEW",
    }
    if any(status != "PASS" for status in interface_statuses):
        blockers.append("Drive, caster, per-camera privacy and safety interfaces are not all approved and evidenced.")

    # BOM/provenance: header-only is a controlled intake state, not a complete BOM.
    bom_headers, bom_rows = read_csv(paths["bom_intake"])
    _, master_bom_rows = read_csv(paths["master_bom"])
    placeholders = [
        row for row in master_bom_rows        if row.get("part_id", "").strip() in {"TBD", ""}
        or row.get("manufacturer_part_number", "").strip() in {"TBD", ""}
    ]
    report["bom"] = {
        "provenance_intake_columns": len(bom_headers),
        "provenance_intake_rows": len(bom_rows),
        "master_bom_rows": len(master_bom_rows),
        "placeholder_rows": len(placeholders),
        "status": "HOLD" if not bom_rows or placeholders else "REQUIRES_PRIMARY_EVIDENCE_REVIEW",
    }
    if not bom_rows:
        blockers.append("Part-level BOM/provenance evidence intake is empty; no exact MPN or component is approved.")
    if placeholders:
        blockers.append(f"Master BOM still contains {len(placeholders)} placeholder rows.")

    # Physical verification: test definitions must exist; NOT_RUN is retained until real tests occur.
    _, evt_rows = read_csv(paths["physical_evt"])
    evt_ids = [row.get("test_id", "").strip() for row in evt_rows]
    evt_statuses = [row.get("status", "").strip().upper() for row in evt_rows]
    if set(evt_ids) != EXPECTED_EVT or len(evt_ids) != len(EXPECTED_EVT):
        structural_errors.append("Physical EVT matrix must contain the ten required unique test IDs.")
    if any(status not in ALLOWED_STATUS for status in evt_statuses):
        structural_errors.append("Physical EVT matrix contains an unsupported status.")
    for row in evt_rows:
        if row.get("status", "").strip().upper() == "PASS" and (
            not row.get("result", "").strip() or not row.get("evidence_ref", "").strip()
            or not row.get("reviewer", "").strip()
        ):
            structural_errors.append(f"{row.get('test_id')}: PASS requires result, evidence_ref and reviewer.")
    report["physical_evt"] = {
        "test_count": len(evt_rows),
        "required_test_count": 10,
        "status_counts": {status: evt_statuses.count(status) for status in sorted(set(evt_statuses))},
        "status": "NOT_RUN" if any(s in {"NOT_RUN", "NOT RUN"} for s in evt_statuses) else "REQUIRES_EVIDENCE_REVIEW",
    }
    if any(status in {"NOT_RUN", "NOT RUN"} for status in evt_statuses):
        blockers.append("Physical EVT tests remain NOT_RUN; no physical prototype evidence is present in this matrix.")


    # Preserve and audit all 37 original physical-verification procedures.
    _, pv_rows = read_csv(paths["physical_37"])
    pv_ids = [row.get("test_id", "").strip() for row in pv_rows]
    expected_pv_ids = [
        "PV-VIB-001", "PV-VIB-002", "PV-VIB-003", "PV-VIB-004", "PV-VIB-005", "PV-VIB-006",
        "PV-MOB-001", "PV-MOB-002", "PV-MOB-003",
        "PV-SAF-001", "PV-SAF-002", "PV-SAF-003", "PV-SAF-004", "PV-SAF-005", "PV-SAF-006", "PV-SAF-007", "PV-SAF-008",
        "PV-PRIV-001", "PV-PRIV-002", "PV-PRIV-003", "PV-PRIV-004",
        "PV-PWR-001", "PV-PWR-002", "PV-PWR-003", "PV-PWR-004", "PV-PWR-005", "PV-PWR-006",
        "PV-MECH-001", "PV-MECH-002", "PV-MECH-003", "PV-ENV-001",
        "PV-EMC-001", "PV-EMC-002", "PV-EMC-003", "PV-EMC-004",
        "PV-DUR-001", "PV-DUR-002",
    ]
    # Validate the cross-register links between the ten EVT summaries and 37 source PV tests.
    pv_id_set = set(pv_ids)
    evt_link_map: dict[str, list[str]] = {}
    for row in evt_rows:
        test_id = row.get("test_id", "").strip()
        links = [value.strip() for value in row.get("linked_pv_test_ids", "").split(";") if value.strip()]
        evt_link_map[test_id] = links
        if not links:
            structural_errors.append(f"{test_id}: at least one linked_pv_test_ids entry is required.")
        for linked_id in links:
            if linked_id not in pv_id_set:
                structural_errors.append(f"{test_id}: linked PV test {linked_id} does not exist in the 37-test register.")
        for field in ("test_name", "preconditions", "method", "acceptance_criteria_source",
                      "measurable_acceptance_criteria", "safety_precautions"):
            if not row.get(field, "").strip():
                structural_errors.append(f"{test_id}: required test-definition field {field} is empty.")
    linked_pv_ids = sorted({linked for links in evt_link_map.values() for linked in links})
    report["physical_evt"]["linked_pv_reference_count"] = sum(len(links) for links in evt_link_map.values())
    report["physical_evt"]["unique_linked_pv_count"] = len(linked_pv_ids)
    report["physical_evt"]["unlinked_source_pv_count"] = len(pv_id_set - set(linked_pv_ids))


    pv_statuses = [row.get("status", "").strip().upper() for row in pv_rows]
    if pv_ids != expected_pv_ids:
        structural_errors.append("The original physical-verification register must preserve all 37 PV test IDs in source order.")
    if any(status not in ALLOWED_STATUS for status in pv_statuses):
        structural_errors.append("The 37-test physical-verification register contains an unsupported status.")
    for row in pv_rows:
        if row.get("status", "").strip().upper() == "PASS" and (
            not row.get("actual_result", "").strip() or not row.get("evidence_ref", "").strip()
            or not row.get("reviewer", "").strip() or not row.get("evidence_sha256", "").strip()
        ):
            structural_errors.append(f"{row.get('test_id')}: physical PASS requires actual_result, evidence_ref, reviewer and evidence_sha256.")
    report["physical_verification_37"] = {
        "test_count": len(pv_rows),
        "required_test_count": 37,
        "status_counts": {status: pv_statuses.count(status) for status in sorted(set(pv_statuses))},
        "status": "NOT_RUN_OR_HOLD" if any(status in {"NOT RUN", "NOT_RUN", "HOLD"} for status in pv_statuses) else "REQUIRES_EVIDENCE_REVIEW",
    }
    if any(status in {"NOT RUN", "NOT_RUN", "HOLD"} for status in pv_statuses):
        blockers.append("The 37 original physical-verification procedures remain NOT RUN/HOLD; no physical prototype evidence is present.")
    for row in pv_rows:
        test_id = row.get("test_id", "").strip()
        for field in ("domain", "test_name", "setup_and_evidence_required", "acceptance_basis"):
            if not row.get(field, "").strip():
                structural_errors.append(f"{test_id}: required physical-test definition field {field} is empty.")
        linked_evt = [value.strip() for value in row.get("linked_evt_test_ids", "").split(";") if value.strip()]
        for evt_id in linked_evt:
            if evt_id not in EXPECTED_EVT:
                structural_errors.append(f"{test_id}: linked EVT test {evt_id} is not in the ten-test matrix.")
    # Require bidirectional consistency, not merely that each referenced ID exists.
    pv_by_id = {row.get("test_id", "").strip(): row for row in pv_rows}
    link_errors = []
    for evt_id, linked_ids in evt_link_map.items():
        if len(linked_ids) != len(set(linked_ids)):
            link_errors.append(f"{evt_id}: duplicate PV references are present.")
        for pv_id in linked_ids:
            pv_row = pv_by_id.get(pv_id)
            if pv_row is None:
                continue
            reverse = [value.strip() for value in pv_row.get("linked_evt_test_ids", "").split(";") if value.strip()]
            if evt_id not in reverse:
                link_errors.append(f"{evt_id} -> {pv_id}: reverse linked_evt_test_ids entry is missing.")
    for pv_id, pv_row in pv_by_id.items():
        reverse = [value.strip() for value in pv_row.get("linked_evt_test_ids", "").split(";") if value.strip()]
        if len(reverse) != len(set(reverse)):
            link_errors.append(f"{pv_id}: duplicate EVT references are present.")
        for evt_id in reverse:
            if pv_id not in evt_link_map.get(evt_id, []):
                link_errors.append(f"{pv_id} -> {evt_id}: reverse linked_pv_test_ids entry is missing.")
    structural_errors.extend(link_errors)
    report["physical_evt"]["bidirectional_link_integrity"] = "PASS" if not link_errors else "FAIL"
    report["physical_evt"]["bidirectional_link_error_count"] = len(link_errors)

    # Integrated gates: ensure the controlled gate matrix remains fail-closed.
    _, gate_rows = read_csv(paths["release_gates"])
    gate_statuses = [row.get("status", "").strip().upper() for row in gate_rows]
    report["integrated_gates"] = {
        "gate_count": len(gate_rows),
        "closed_gate_count": sum(status in {"PASS", "CLOSED", "APPROVED"} for status in gate_statuses),
        "status_counts": {status: gate_statuses.count(status) for status in sorted(set(gate_statuses))},
    }
    if len(gate_rows) != 13:
        structural_errors.append("Integrated release-gate matrix must retain its 13 controlled gates.")
    gate_ids = [row.get("gate_id", "").strip() for row in gate_rows]
    if len(gate_ids) != len(set(gate_ids)) or any(not value for value in gate_ids):
        structural_errors.append("Integrated release-gate IDs must be present and unique.")
    if any(status not in ALLOWED_STATUS and status not in {"OPEN", "PARTIAL_REFERENCE_ONLY",
            "PARTIAL_PUBLIC_CANDIDATE_ONLY", "PARTIAL_REQUIREMENTS_ONLY", "PARTIAL_PLAN_ONLY",
            "HOLD", "NOT_RUN"} for status in gate_statuses):
        structural_errors.append("Integrated release-gate matrix contains an unsupported status.")
    for row in gate_rows:
        gate_id = row.get("gate_id", "").strip()
        for field in ("workstream", "required_evidence", "verification_method", "acceptance_rule",
                      "release_effect", "remaining_gap", "next_action"):
            if not row.get(field, "").strip():
                structural_errors.append(f"{gate_id}: required release-gate field {field} is empty.")
    if report["integrated_gates"]["closed_gate_count"] != 0:
        blockers.append("One or more release gates are marked closed; this audit requires separate evidence review.")

    # Thirty-item factory/prototype deliverable register: presence and traceability only.
    _, deliverable_rows = read_csv(paths["deliverables"])
    deliverable_ids = [row.get("deliverable_id", "").strip() for row in deliverable_rows]
    expected_deliverables = [f"D{i:02d}" for i in range(1, 31)]
    deliverable_statuses = [row.get("status", "").strip().upper() for row in deliverable_rows]
    if deliverable_ids != expected_deliverables:
        structural_errors.append("Deliverable register must contain D01 through D30 exactly once and in controlled order.")
    for row in deliverable_rows:
        deliverable_id = row.get("deliverable_id", "").strip()
        for field in ("deliverable", "authoritative_source_paths", "current_evidence",
                      "status", "blocker", "acceptance_to_close"):
            if not row.get(field, "").strip():
                structural_errors.append(f"{deliverable_id}: required deliverable field {field} is empty.")
    if any(status not in ALLOWED_STATUS for status in deliverable_statuses):
        structural_errors.append("Deliverable register contains an unsupported status.")
    for row in deliverable_rows:
        if row.get("status", "").strip().upper() == "PASS" and (
            not row.get("evidence_ref", "").strip()
            or not row.get("reviewer", "").strip()
            or not row.get("approval_ref", "").strip()
        ):
            structural_errors.append(f"{row.get('deliverable_id')}: PASS requires evidence_ref, reviewer and approval_ref.")
    report["deliverables"] = {
        "deliverable_count": len(deliverable_rows),
        "required_deliverable_count": 30,
        "status_counts": {status: deliverable_statuses.count(status) for status in sorted(set(deliverable_statuses))},
        "status": "HOLD" if any(status != "PASS" for status in deliverable_statuses) else "REQUIRES_RELEASE_REVIEW",
    }
    if any(status != "PASS" for status in deliverable_statuses):
        blockers.append("One or more of the 30 prototype/manufacturing deliverables remains partial or on hold.")

    report["structural_status"] = "PASS" if not structural_errors else "FAIL"
    report["status"] = "HOLD" if not structural_errors else "INPUT_ERROR"
    report["blocker_count"] = len(blockers)
    report["structural_error_count"] = len(structural_errors)
    return report


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--root", type=Path, default=ROOT)
    args = parser.parse_args()
    try:
        result = audit(args.root.resolve())
    except (OSError, UnicodeError, csv.Error, ValueError) as exc:
        print(json.dumps({"status": "INPUT_ERROR", "error": str(exc)}, indent=2, ensure_ascii=False))
        return 3
    print(json.dumps(result, indent=2, ensure_ascii=False))
    return 0 if result["structural_status"] == "PASS" and result["status"] == "HOLD" else 2


if __name__ == "__main__":
    raise SystemExit(main())