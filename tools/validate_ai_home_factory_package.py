#!/usr/bin/env python3
"""Structural gate for the AI HOME factory handoff package.

This checks completeness and fail-closed release states only. It does not
validate engineering calculations, CAD geometry, supplier evidence, safety,
regulatory compliance, or a physical prototype.
"""
from __future__ import annotations
import argparse
import csv
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FACTORY = ROOT / "docs" / "factory"
FILES = {
    "traceability": FACTORY / "AI_HOME_REQUIREMENT_TO_TEST_TRACEABILITY_REV_A.csv",
    "dvp": FACTORY / "AI_HOME_DESIGN_VERIFICATION_PLAN_DVP_R_REV_A.csv",
    "tq": FACTORY / "AI_HOME_TECHNICAL_QUERY_REGISTER_REV_A.csv",
    "manifest": FACTORY / "AI_HOME_FACTORY_DOCUMENT_MANIFEST_REV_A.csv",
    "package": FACTORY / "AI_HOME_FACTORY_HANDOFF_PACKAGE_REV_A.md",
    "cad_inputs": ROOT / "cad" / "ai_home_v0_2" / "CAD_INPUT_CLOSURE_REGISTER.csv",
    "bom": ROOT / "engineering" / "one-person-build" / "MASTER_BOM.csv",
    "instances": ROOT / "engineering" / "one-person-build" / "ASSEMBLY_INSTANCE_REGISTER.csv",
    "calculation_inputs": ROOT / "engineering" / "one-person-build" / "AI_HOME_ENGINEERING_CALCULATION_INPUT_REGISTER.csv",
}
EXPECTED_REQUIREMENTS = {
    *(f"HOME-REQ-{i:03d}" for i in range(1, 14)),
    *(f"HOME-SAF-{i:03d}" for i in range(1, 10)),
    *(f"HOME-CYB-{i:03d}" for i in range(1, 11)),
}

def read_csv(path: Path) -> list[dict[str, str]]:
    if not path.is_file():
        raise ValueError(f"missing file: {path.relative_to(ROOT)}")
    with path.open(newline="", encoding="utf-8-sig") as stream:
        reader = csv.DictReader(stream)
        if not reader.fieldnames:
            raise ValueError(f"missing CSV header: {path.relative_to(ROOT)}")
        rows = list(reader)
        if not rows:
            raise ValueError(f"empty CSV: {path.relative_to(ROOT)}")
        return rows

def unique_ids(rows: list[dict[str, str]], key: str, label: str) -> list[str]:
    values = [row.get(key, "").strip() for row in rows]
    errors = []
    if any(not value for value in values):
        errors.append(f"{label}: blank {key}")
    duplicates = sorted({value for value in values if values.count(value) > 1})
    if duplicates:
        errors.append(f"{label}: duplicate {key}: {', '.join(duplicates)}")
    return errors

def audit(root: Path = ROOT) -> dict:
    global ROOT, FACTORY, FILES
    original = (ROOT, FACTORY, FILES)
    ROOT = root
    FACTORY = root / "docs" / "factory"
    FILES = {key: (FACTORY / path.name if path.parent == original[1] else root / path.relative_to(original[0]))
             for key, path in original[2].items()}
    errors: list[str] = []
    try:
        data = {key: read_csv(path) for key, path in FILES.items() if key != "package"}
        package_path = FILES["package"]
        if not package_path.is_file():
            errors.append("missing factory handoff package")
            package = ""
        else:
            package = package_path.read_text(encoding="utf-8")
        trace, dvp, tq = data["traceability"], data["dvp"], data["tq"]
        cad, bom, instances = data["cad_inputs"], data["bom"], data["instances"]
        calc = data["calculation_inputs"]
        manifest = data["manifest"]
        errors += unique_ids(trace, "requirement_id", "traceability")
        errors += unique_ids(dvp, "test_id", "DVP&R")
        errors += unique_ids(tq, "query_id", "TQ")
        errors += unique_ids(manifest, "document_id", "manifest")
        actual_requirements = {r["requirement_id"].strip() for r in trace}
        missing = sorted(EXPECTED_REQUIREMENTS - actual_requirements)
        extra = sorted(actual_requirements - EXPECTED_REQUIREMENTS)
        if missing or extra:
            errors.append(f"requirement coverage mismatch; missing={missing}; extra={extra}")
        test_ids = {r["test_id"].strip() for r in dvp}
        for row in trace:
            refs = [item.strip() for item in row.get("verification_test_ids", "").split(";") if item.strip()]
            if not refs:
                errors.append(f"{row.get('requirement_id')}: no verification test linked")
            for ref in refs:
                if ref not in test_ids:
                    errors.append(f"{row.get('requirement_id')}: unknown test id {ref}")
        if len(trace) != 32:
            errors.append(f"expected 32 requirements; found {len(trace)}")
        if len(dvp) != 58:
            errors.append(f"expected 58 DVP&R tests; found {len(dvp)}")
        if len(cad) != 13:
            errors.append(f"expected 13 CAD closure inputs; found {len(cad)}")
        if len(bom) != 10:
            errors.append(f"expected 10 BOM lines; found {len(bom)}")
        if len(instances) != 10:
            errors.append(f"expected 10 assembly placeholders; found {len(instances)}")
        if len(calc) != 30:
            errors.append(f"expected 30 calculation input rows; found {len(calc)}")
        required_bom_fields = {"manufacturer_datasheet_revision", "manufacturer_site_evidence_ref",
                               "subtier_origin_evidence_ref", "raw_material_origin_evidence_ref",
                               "beneficial_ownership_evidence_ref", "lifecycle_status_and_notice",
                               "dated_quote_ref", "coo_document_ref", "non_china_screen_status"}
        if not required_bom_fields.issubset(set(data["bom"][0].keys())):
            errors.append("Master BOM missing mandatory supplier provenance/cost evidence fields")
        required_cad_fields = {"priority", "gpt_pre_factory_work", "factory_physical_work_only",
                               "minimum_closure_evidence", "prohibited_assumption", "founder_cost_avoidance"}
        if not required_cad_fields.issubset(set(data["cad_inputs"][0].keys())):
            errors.append("CAD input register missing GPT/factory work split and closure evidence fields")
        if any(r.get("status") != "HOLD" for r in calc):
            errors.append("calculation inputs must remain HOLD until sourced and reviewed")
        if any(not r.get("minimum_evidence", "").strip() for r in calc):
            errors.append("calculation input rows must specify minimum evidence")
        if len(tq) != 33:
            errors.append(f"expected 33 TQs; found {len(tq)}")
        if any(r.get("execution_status") != "NOT_RUN" for r in trace):
            errors.append("traceability execution status must remain NOT_RUN until evidenced")
        if any(r.get("status") != "NOT_RUN" for r in dvp):
            errors.append("DVP&R status must remain NOT_RUN until evidenced")
        if any("HOLD" not in r.get("status", "").upper() for r in cad):
            errors.append("CAD closure inputs must remain HOLD until evidence is accepted")
        if any(r.get("status") != "HOLD" for r in bom):
            errors.append("BOM placeholders must remain HOLD until evidence is accepted")
        if any(r.get("status") != "HOLD" for r in instances):
            errors.append("assembly placeholders must remain HOLD until CAD/BOM closure")
        if not all(token in package for token in ("NOT ISSUED", "NOT BUILD AUTHORISATION", "G4", "Non-China", "one prime contractor")):
            errors.append("factory package missing mandatory release/sourcing/authority language")
        result = {
            "status": "STRUCTURE_PASS_RELEASE_HOLD" if not errors else "STRUCTURE_FAIL",
            "counts": {"requirements": len(trace), "dvp_tests": len(dvp), "technical_queries": len(tq),
                       "cad_inputs": len(cad), "bom_placeholders": len(bom),
                       "assembly_placeholders": len(instances), "calculation_inputs": len(calc), "manifest_entries": len(manifest)},
            "requirements_complete": actual_requirements == EXPECTED_REQUIREMENTS,
            "test_references_resolve": not any("unknown test id" in e for e in errors),
            "release_authorized": False,
            "errors": errors,
            "limitations": ["No native CAD geometry check", "No supplier/origin evidence verification",
                            "No engineering calculation or safety approval", "No physical prototype/test verification"]
        }
        return result
    except (OSError, UnicodeError, csv.Error, ValueError, KeyError) as exc:
        return {"status": "STRUCTURE_FAIL", "errors": [str(exc)], "release_authorized": False}
    finally:
        ROOT, FACTORY, FILES = original

def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--root", type=Path, default=ROOT)
    args = parser.parse_args()
    result = audit(args.root.resolve())
    print(json.dumps(result, indent=2))
    return 0 if result["status"] == "STRUCTURE_PASS_RELEASE_HOLD" else 2

if __name__ == "__main__":
    raise SystemExit(main())
