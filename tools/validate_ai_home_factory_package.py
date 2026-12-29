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
    "mass_power": FACTORY / "AI_HOME_MASS_POWER_BUDGET_TEMPLATE_REV_A.csv",
    "hazards": FACTORY / "AI_HOME_PRELIMINARY_HAZARD_RISK_REGISTER_REV_A.csv",
    "supplier": FACTORY / "AI_HOME_SUPPLIER_ORIGIN_SCREENING_REGISTER_REV_A.csv",
    "acceptance": FACTORY / "AI_HOME_DELIVERABLE_ACCEPTANCE_CHECKLIST_REV_A.csv",
    "quotation": FACTORY / "AI_HOME_COSTED_QUOTATION_TEMPLATE_REV_A.csv",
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
        manifest = data["manifest"]
        mass_power, hazards, supplier = data["mass_power"], data["hazards"], data["supplier"]
        acceptance, quotation = data["acceptance"], data["quotation"]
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
        if len(tq) != 33:
            errors.append(f"expected 33 TQs; found {len(tq)}")
        for label, rows, expected in (("mass/power budget", mass_power, 10), ("hazard register", hazards, 18),
                                      ("supplier screening", supplier, 10), ("acceptance checklist", acceptance, 12),
                                      ("quotation template", quotation, 16), ("document manifest", manifest, 19)):
            if len(rows) != expected:
                errors.append(f"expected {expected} {label} rows; found {len(rows)}")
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
        if any(r.get("status") != "OPEN / HOLD" for r in mass_power):
            errors.append("mass/power budget must remain OPEN / HOLD until measured evidence exists")
        if any(r.get("risk_rating") != "NOT ASSESSED" or r.get("status") != "OPEN / HOLD" for r in hazards):
            errors.append("hazard ratings must remain NOT ASSESSED and OPEN / HOLD until formal risk review")
        if any(r.get("status") != "HOLD" for r in supplier):
            errors.append("supplier origin register must remain HOLD until primary evidence is reviewed")
        if any(r.get("current_status") != "NOT ACCEPTED" for r in acceptance):
            errors.append("deliverable acceptance checklist must remain NOT ACCEPTED until evidence review")
        if not all(token in package for token in ("NOT ISSUED", "NOT BUILD AUTHORISATION", "G4", "Non-China", "one prime contractor")):
            errors.append("factory package missing mandatory release/sourcing/authority language")
        result = {
            "status": "STRUCTURE_PASS_RELEASE_HOLD" if not errors else "STRUCTURE_FAIL",
            "counts": {"requirements": len(trace), "dvp_tests": len(dvp), "technical_queries": len(tq),
                       "cad_inputs": len(cad), "bom_placeholders": len(bom),
                       "assembly_placeholders": len(instances), "manifest_entries": len(manifest),
                       "mass_power_rows": len(mass_power), "hazard_rows": len(hazards),
                       "supplier_rows": len(supplier), "acceptance_rows": len(acceptance),
                       "quotation_rows": len(quotation)},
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
