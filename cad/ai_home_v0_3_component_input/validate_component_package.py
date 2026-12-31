#!/usr/bin/env python3
"""Fail-closed validator for the AI HOME controlled component-input package.

Exit codes: 0 = structurally complete and ready for independent engineering review;
2 = incomplete package / HOLD; 3 = malformed input/schema error.

This tool does not authenticate documents or validate engineering performance.
"""
from __future__ import annotations

import argparse
import csv
import hashlib
import json
import math
import re
import sys
from pathlib import Path, PurePosixPath

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))
from component_provenance_gate import ProvenanceGateError, verify_component_evidence

COMPONENT_COLUMNS = {
    "component_id", "part_id", "description", "manufacturer",
    "manufacturer_part_number", "manufacturer_revision", "quantity_per_robot",
    "mass_each_g", "dimensions_xyz_mm_json", "datum_reference",
    "actual_country_of_origin", "manufacturing_site", "ownership_control_result",
    "subtier_provenance_result", "native_cad_path", "native_cad_sha256",
    "step_path", "step_sha256", "datasheet_path", "datasheet_sha256",
    "evidence_ids", "status",
}
INTERFACE_COLUMNS = {
    "interface_id", "component_a_id", "component_b_id", "interface_type",
    "datum_definition", "dimensions_tolerance_json", "evidence_ids", "status",
}
EVIDENCE_COLUMNS = {
    "evidence_id", "subject_id", "evidence_type", "issuer", "document_number",
    "document_revision", "document_date", "document_path", "sha256",
    "review_status", "reviewer", "review_date", "claim_scope",
    "source_url", "manufacturer", "mpn", "country_of_origin", "manufacturing_site",
    "lot_or_serial", "legal_entity", "beneficial_owner_chain_json",
    "subtier_provenance_chain_json", "as_of_date", "approved_by",
    "approval_reference", "approved_at_utc", "test_fixture_only",
}
UNKNOWN = {"", "TBD", "UNKNOWN", "N/A", "NOT VERIFIED", "HOLD", "NONE"}
CHINA = {
    "CN", "CHN", "CHINA", "PRC", "P.R.C.", "MAINLAND CHINA",
    "PEOPLES REPUBLIC OF CHINA", "PEOPLE'S REPUBLIC OF CHINA",
    "CHINA PRC", "CHINA (PRC)", "PEOPLE'S REPUBLIC OF CHINA (PRC)",
}
SHA256 = re.compile(r"^[0-9a-fA-F]{64}$")
NATIVE_EXTENSIONS = {".fcstd", ".sldprt", ".sldasm", ".ipt", ".iam", ".prt", ".par", ".x_t"}
STEP_EXTENSIONS = {".step", ".stp"}


class PackageInputError(ValueError):
    pass


def text(row: dict, key: str) -> str:
    return (row.get(key) or "").strip()


def read_csv(path: Path, required: set[str]) -> list[dict]:
    if not path.is_file():
        raise PackageInputError(f"Missing required CSV: {path.name}")
    with path.open(newline="", encoding="utf-8-sig") as stream:
        reader = csv.DictReader(stream)
        headers = reader.fieldnames or []
        if any(not h or h != h.strip() for h in headers):
            raise PackageInputError(f"{path.name}: blank or whitespace-padded header")
        if len(headers) != len(set(headers)):
            raise PackageInputError(f"{path.name}: duplicate header")
        missing = sorted(required - set(headers))
        if missing:
            raise PackageInputError(f"{path.name}: missing columns: {', '.join(missing)}")
        rows = list(reader)
    for line, row in enumerate(rows, 2):
        if None in row or any(v is None for v in row.values()):
            raise PackageInputError(f"{path.name}: malformed CSV row {line}")
    return rows


def safe_file(package: Path, raw: str, label: str, blockers: list[str]) -> Path | None:
    if raw.strip().upper() in UNKNOWN:
        blockers.append(f"{label}: file path is unresolved")
        return None
    p = PurePosixPath(raw)
    if p.is_absolute() or ".." in p.parts or "\\" in raw:
        blockers.append(f"{label}: path must be a safe package-relative POSIX path")
        return None
    target = (package / Path(*p.parts)).resolve()
    try:
        target.relative_to(package.resolve())
    except ValueError:
        blockers.append(f"{label}: path escapes package root")
        return None
    if not target.is_file():
        blockers.append(f"{label}: referenced file does not exist")
        return None
    return target


def check_hash(path: Path | None, declared: str, label: str, blockers: list[str]) -> None:
    if path is None:
        return
    if not SHA256.fullmatch(declared):
        blockers.append(f"{label}: SHA-256 must be exactly 64 hexadecimal characters")
        return
    actual = hashlib.sha256(path.read_bytes()).hexdigest()
    if actual.lower() != declared.lower():
        blockers.append(f"{label}: SHA-256 does not match submitted file bytes")


def parse_json_object(raw: str, label: str, blockers: list[str]) -> dict | None:
    try:
        value = json.loads(raw)
    except (TypeError, json.JSONDecodeError):
        blockers.append(f"{label}: must be valid JSON")
        return None
    if not isinstance(value, dict):
        blockers.append(f"{label}: must be a JSON object")
        return None
    return value


def audit(package: Path, allow_test_fixtures: bool = False) -> dict:
    blockers: list[str] = []
    manifest_path = package / "manifest.json"
    if not manifest_path.is_file():
        raise PackageInputError("Missing manifest.json")
    try:
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    except (OSError, UnicodeError, json.JSONDecodeError) as exc:
        raise PackageInputError(f"Invalid manifest.json: {exc}") from exc
    if not isinstance(manifest, dict):
        raise PackageInputError("manifest.json: top-level value must be a JSON object")
    if manifest.get("package_id") != "PUI89-AIHOME-COMPONENT-INPUT":
        raise PackageInputError("manifest.json: unexpected package_id")
    if manifest.get("units") != {"length": "mm", "mass": "g", "angle": "deg"}:
        raise PackageInputError("manifest.json: units must be mm, g, deg")
    if manifest.get("release_authorization") is not False:
        blockers.append("Manifest must keep release_authorization=false")

    components = read_csv(package / "component_register.csv", COMPONENT_COLUMNS)
    interfaces = read_csv(package / "interface_register.csv", INTERFACE_COLUMNS)
    evidence = read_csv(package / "evidence_register.csv", EVIDENCE_COLUMNS)

    if not components:
        blockers.append("No physical components submitted")
    if not evidence:
        blockers.append("No primary-source evidence records submitted")
    if not interfaces:
        blockers.append("No component mating-interface records submitted")
    component_ids: set[str] = set()
    component_mpn_keys: set[tuple[str, str, str]] = set()
    evidence_ids: set[str] = set()
    evidence_by_id: dict[str, dict] = {}
    expected_subject_ids = {
        text(row, "component_id") for row in components if text(row, "component_id")
    } | {
        text(row, "interface_id") for row in interfaces if text(row, "interface_id")
    }

    for row_num, row in enumerate(evidence, 2):
        eid = text(row, "evidence_id")
        tag = f"Evidence row {row_num} ({eid or '?'})"
        if eid.upper() in UNKNOWN or eid in evidence_ids:
            blockers.append(f"{tag}: evidence_id missing or duplicated")
        evidence_ids.add(eid)
        if eid and eid not in evidence_by_id:
            evidence_by_id[eid] = row
        subject_id = text(row, "subject_id")
        if subject_id and subject_id not in expected_subject_ids:
            blockers.append(f"{tag}: subject_id must resolve to a registered component_id or interface_id")
        for field in ("subject_id", "evidence_type", "issuer", "document_number",
                      "document_revision", "document_date", "review_status",
                      "reviewer", "review_date", "claim_scope"):
            if text(row, field).upper() in UNKNOWN:
                blockers.append(f"{tag}: {field} unresolved")
        review_status = text(row, "review_status").upper()
        fixture_value = text(row, "test_fixture_only").lower()
        fixture_row = fixture_value == "true"
        if fixture_value not in {"true", "false"}:
            blockers.append(f"{tag}: test_fixture_only must be explicitly true or false")
        if review_status != "PRIMARY_SOURCE_REVIEWED":
            if not (allow_test_fixtures and fixture_row and review_status == "TEST_FIXTURE_ONLY"):
                blockers.append(f"{tag}: review_status must be PRIMARY_SOURCE_REVIEWED (or TEST_FIXTURE_ONLY in explicit test mode)")
        path = safe_file(package, text(row, "document_path"), tag + " document", blockers)
        check_hash(path, text(row, "sha256"), tag, blockers)

    def provenance_record(eid: str):
        source = evidence_by_id.get(eid)
        if source is None:
            return None
        def parse_chain(field: str):
            raw = text(source, field)
            try:
                return json.loads(raw) if raw else None
            except json.JSONDecodeError:
                return None
        return {
            "file": text(source, "document_path"), "sha256": text(source, "sha256"),
            "source_url": text(source, "source_url"), "issuer": text(source, "issuer"),
            "evidence_type": text(source, "evidence_type"), "document_date": text(source, "document_date"),
            "manufacturer": text(source, "manufacturer"), "mpn": text(source, "mpn"),
            "subject": text(source, "subject_id"),
            "test_fixture_only": text(source, "test_fixture_only").lower() == "true",
            "country_of_origin": text(source, "country_of_origin"),
            "manufacturing_site": text(source, "manufacturing_site"),
            "lot_or_serial": text(source, "lot_or_serial"),
            "legal_entity": text(source, "legal_entity"),
            "beneficial_owner_chain": parse_chain("beneficial_owner_chain_json"),
            "subtier_provenance_chain": parse_chain("subtier_provenance_chain_json"),
            "as_of_date": text(source, "as_of_date"),
            "approved_by": text(source, "approved_by"),
            "approval_reference": text(source, "approval_reference"),
            "approved_at_utc": text(source, "approved_at_utc"),
        }

    provenance_complete_count = 0
    for row in components:
        cid = text(row, "component_id")
        refs = {item.strip() for item in text(row, "evidence_ids").split(";") if item.strip()}
        def records(kind):
            return [
                provenance_record(eid) for eid in refs
                if eid in evidence_by_id and text(evidence_by_id[eid], "evidence_type") == kind
            ]
        def exactly_one(kind):
            matches = records(kind)
            if len(matches) != 1:
                blockers.append(f"Component {cid or '?'} provenance gate: requires exactly one {kind} record; found {len(matches)}")
            return matches[0] if len(matches) == 1 else None
        component_evidence = {
            "id": cid, "manufacturer": text(row, "manufacturer"),
            "mpn": text(row, "manufacturer_part_number"),
            "country_of_origin": text(row, "actual_country_of_origin"),
            "manufacturing_site": text(row, "manufacturing_site"),
            "datasheet_evidence": exactly_one("manufacturer_datasheet"),
            "step_evidence": exactly_one("manufacturer_step"),
            "origin_evidence": records("lot_country_of_origin"),
            "ownership_evidence": exactly_one("beneficial_ownership"),
            "approval_evidence": exactly_one("founder_approval"),
        }
        try:
            verify_component_evidence(component_evidence, package, allow_test_fixtures=allow_test_fixtures)
            provenance_complete_count += 1
        except ProvenanceGateError as exc:
            blockers.append(f"Component {cid or '?'} provenance gate: {exc}")

    for row_num, row in enumerate(components, 2):
        cid = text(row, "component_id")
        tag = f"Component row {row_num} ({cid or '?'})"
        if cid.upper() in UNKNOWN or cid in component_ids:
            blockers.append(f"{tag}: component_id missing or duplicated")
        component_ids.add(cid)
        manufacturer = " ".join(text(row, "manufacturer").casefold().split())
        mpn = " ".join(text(row, "manufacturer_part_number").casefold().split())
        revision = " ".join(text(row, "manufacturer_revision").casefold().split())
        if manufacturer and mpn and revision:
            identity = (manufacturer, mpn, revision)
            if identity in component_mpn_keys:
                blockers.append(f"{tag}: duplicate manufacturer + MPN + revision; use one component row with quantity_per_robot")
            component_mpn_keys.add(identity)
        for field in ("part_id", "description", "manufacturer", "manufacturer_part_number",
                      "manufacturer_revision", "datum_reference", "actual_country_of_origin",
                      "manufacturing_site", "ownership_control_result",
                      "subtier_provenance_result", "evidence_ids"):
            if text(row, field).upper() in UNKNOWN:
                blockers.append(f"{tag}: {field} unresolved")
        if text(row, "status").upper() != "SUBMITTED_FOR_REVIEW":
            blockers.append(f"{tag}: status must be SUBMITTED_FOR_REVIEW")
        country = " ".join(text(row, "actual_country_of_origin").upper().replace(",", " ").split())
        if country in CHINA:
            blockers.append(f"{tag}: China-origin component prohibited")
        if text(row, "ownership_control_result").upper() != "NON_CHINA_VERIFIED":
            blockers.append(f"{tag}: non-China ownership/control not verified")
        if text(row, "subtier_provenance_result").upper() != "NON_CHINA_VERIFIED":
            blockers.append(f"{tag}: sub-tier provenance not verified")
        for field in ("quantity_per_robot", "mass_each_g"):
            try:
                number = float(text(row, field))
                if not math.isfinite(number) or number <= 0 or (field == "quantity_per_robot" and not number.is_integer()):
                    raise ValueError
            except ValueError:
                blockers.append(f"{tag}: {field} must be a positive finite {'integer' if field == 'quantity_per_robot' else 'number'}")
        dimensions = parse_json_object(text(row, "dimensions_xyz_mm_json"), tag + " dimensions_xyz_mm_json", blockers)
        if dimensions is not None:
            if set(dimensions) != {"x", "y", "z"}:
                blockers.append(f"{tag}: dimensions must contain exactly x, y, z in mm")
            for axis in ("x", "y", "z"):
                try:
                    v = float(dimensions[axis])
                    if not math.isfinite(v) or v <= 0:
                        raise ValueError
                except (KeyError, TypeError, ValueError):
                    blockers.append(f"{tag}: dimension {axis} must be a positive finite number in mm")
        refs = {x.strip() for x in text(row, "evidence_ids").split(";") if x.strip()}
        if not refs or not refs.issubset(evidence_ids):
            blockers.append(f"{tag}: evidence_ids must resolve to evidence_register entries")
        for eid in refs & evidence_ids:
            if text(evidence_by_id[eid], "subject_id") != cid:
                blockers.append(f"{tag}: evidence {eid} subject_id must match this component_id")
        for path_field, hash_field, allowed, label in (
            ("native_cad_path", "native_cad_sha256", NATIVE_EXTENSIONS, "native CAD"),
            ("step_path", "step_sha256", STEP_EXTENSIONS, "STEP"),
            ("datasheet_path", "datasheet_sha256", None, "datasheet"),
        ):
            path = safe_file(package, text(row, path_field), tag + " " + label, blockers)
            if path is not None and allowed is not None and path.suffix.lower() not in allowed:
                blockers.append(f"{tag}: {label} file extension is not accepted")
            check_hash(path, text(row, hash_field), tag + " " + label, blockers)

    interface_ids: set[str] = set()
    for row_num, row in enumerate(interfaces, 2):
        iid = text(row, "interface_id")
        tag = f"Interface row {row_num} ({iid or '?'})"
        if iid.upper() in UNKNOWN or iid in interface_ids:
            blockers.append(f"{tag}: interface_id missing or duplicated")
        interface_ids.add(iid)
        for field in ("component_a_id", "component_b_id", "interface_type",
                      "datum_definition", "evidence_ids"):
            if text(row, field).upper() in UNKNOWN:
                blockers.append(f"{tag}: {field} unresolved")
        a, b = text(row, "component_a_id"), text(row, "component_b_id")
        if a not in component_ids or b not in component_ids or a == b:
            blockers.append(f"{tag}: both component IDs must resolve to two different registered components")
        spec = parse_json_object(text(row, "dimensions_tolerance_json"), tag + " dimensions_tolerance_json", blockers)
        if spec is not None:
            dimension_keys = [key for key in spec if key.lower().endswith("_mm") and "tol" not in key.lower()]
            tolerance_keys = [key for key in spec if key.lower().endswith("_mm") and "tol" in key.lower()]
            if not dimension_keys or not tolerance_keys:
                blockers.append(f"{tag}: interface specification needs at least one *_mm dimension and one *tol*_mm tolerance")
            for key, raw_value in spec.items():
                if not key.lower().endswith("_mm"):
                    blockers.append(f"{tag}: interface field {key!r} must state millimetre units with an _mm suffix")
                    continue
                try:
                    number = float(raw_value)
                    is_tolerance = "tol" in key.lower()
                    if not math.isfinite(number) or (number < 0 if is_tolerance else number <= 0):
                        raise ValueError
                except (TypeError, ValueError):
                    blockers.append(f"{tag}: interface field {key!r} must be a finite numeric millimetre value")
        refs = {x.strip() for x in text(row, "evidence_ids").split(";") if x.strip()}
        if not refs or not refs.issubset(evidence_ids):
            blockers.append(f"{tag}: evidence_ids must resolve to evidence_register entries")
        for eid in refs & evidence_ids:
            if text(evidence_by_id[eid], "subject_id") != iid:
                blockers.append(f"{tag}: evidence {eid} subject_id must match this interface_id")
        if text(row, "status").upper() != "SUBMITTED_FOR_REVIEW":
            blockers.append(f"{tag}: status must be SUBMITTED_FOR_REVIEW")

    return {
        "status": "HOLD" if blockers else "READY_FOR_INDEPENDENT_ENGINEERING_REVIEW",
        "component_rows": len(components),
        "interface_rows": len(interfaces),
        "evidence_rows": len(evidence),
        "provenance_required_evidence_groups": 5,
        "provenance_complete_component_count": provenance_complete_count,
        "test_fixture_mode": allow_test_fixtures,
        "blocker_count": len(blockers),
        "blockers": blockers,
        "limitations": [
            "A structurally complete package is not an engineering PASS or manufacturing release.",
            "File hashes prove byte integrity only; they do not authenticate issuers or document claims.",
            "COO, ownership/control and sub-tier provenance require independent primary-source review.",
            "CAD geometry, dimensions, exact-solid interference, FEA, electrical, safety and physical EVT are not validated.",
            "This validator never authorizes procurement, fabrication, energization, charging or powered motion."
        ]
    }


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--package", type=Path, default=ROOT)
    args = parser.parse_args()
    try:
        report = audit(args.package.resolve())
    except (OSError, UnicodeError, csv.Error, PackageInputError) as exc:
        print(json.dumps({"status": "INPUT_ERROR", "error": str(exc)}, indent=2))
        return 3
    print(json.dumps(report, indent=2))
    return 2 if report["blockers"] else 0


if __name__ == "__main__":
    raise SystemExit(main())
