"""Strict evidence gate for AI HOME component provenance and Founder approval."""
from __future__ import annotations
from datetime import date, datetime, timedelta
from pathlib import Path
from urllib.parse import urlparse
import hashlib
import math
import re

class ProvenanceGateError(ValueError):
    pass

def prohibited_origin(value):
    tokens = re.sub(r"[^a-z0-9]+", " ", str(value).strip().lower()).split()
    prohibited = {"china", "chinese", "prc", "chn", "cn", "hk", "hkg", "mo", "mac", "macao", "macau"}
    return any(token in prohibited for token in tokens) or any(
        tokens[index:index + 2] == ["hong", "kong"]
        for index in range(max(0, len(tokens) - 1))
    )

def _require(condition, message):
    if not condition:
        raise ProvenanceGateError(message)

def _finite_number(value):
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        return False
    try:
        return math.isfinite(float(value))
    except (OverflowError, TypeError, ValueError):
        return False

def _sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()

def _inside(base, raw, label):
    root = Path(base).resolve()
    relative = Path(str(raw))
    _require(not relative.is_absolute() and ".." not in relative.parts,
             label + ": path must remain inside component-input package")
    path = (root / relative).resolve()
    _require(path.is_relative_to(root), label + ": path escapes package directory")
    _require(path.is_file(), label + ": evidence file missing")
    return path

def _valid_date(value, label):
    try:
        date.fromisoformat(str(value))
    except (TypeError, ValueError):
        raise ProvenanceGateError(label + ": date must be YYYY-MM-DD")

def _valid_utc(value, label):
    try:
        parsed = datetime.fromisoformat(str(value).replace("Z", "+00:00"))
    except (TypeError, ValueError):
        raise ProvenanceGateError(label + ": approved_at_utc must be ISO-8601")
    _require(parsed.tzinfo is not None and parsed.utcoffset() == timedelta(0),
             label + ": approved_at_utc must include an explicit UTC timezone")

def verify_evidence_record(record, base, kind, component, allow_test_fixtures=False):
    label = f"{component.get('id', 'unnamed')} {kind}"
    _require(isinstance(record, dict), label + ": evidence record must be an object")
    required = {
        "file", "sha256", "source_url", "issuer", "evidence_type", "document_date",
        "manufacturer", "mpn", "subject", "test_fixture_only",
    }
    _require(required.issubset(record),
             label + ": missing evidence metadata: " + ", ".join(sorted(required - set(record))))
    _require(record["evidence_type"] == kind, label + ": wrong evidence type")
    _require(record["manufacturer"] == component.get("manufacturer"), label + ": manufacturer mismatch")
    _require(record["mpn"] == component.get("mpn"), label + ": exact MPN mismatch")
    _require(record["subject"] == component.get("id"), label + ": subject must match exact component_id")
    _require(isinstance(record["issuer"], str) and record["issuer"].strip(), label + ": issuer missing")
    try:
        parsed_url = urlparse(record["source_url"])
        _ = parsed_url.port
    except (TypeError, ValueError):
        parsed_url = None
    _require(parsed_url is not None and parsed_url.scheme == "https"
             and bool(parsed_url.hostname) and parsed_url.username is None
             and parsed_url.password is None
             and not any(char.isspace() for char in record["source_url"]),
             label + ": valid HTTPS source URL with hostname required")
    _valid_date(record["document_date"], label + " document_date")
    _require(isinstance(record.get("test_fixture_only"), bool), label + ": test_fixture_only must be boolean")
    fixture = record["test_fixture_only"]
    if fixture:
        _require(allow_test_fixtures, label + ": TEST_FIXTURE_ONLY evidence cannot enter production")
        _require(record["issuer"] == "PUI89 TEST FIXTURE", label + ": invalid test fixture issuer")
    else:
        _require(record["issuer"] != "PUI89 TEST FIXTURE", label + ": test fixture issuer cannot be production evidence")

    if kind == "manufacturer_step":
        path_suffixes = {".step", ".stp"}
    elif kind == "manufacturer_datasheet":
        path_suffixes = {".pdf", ".pdfa"}
    else:
        path_suffixes = None

    if kind == "lot_country_of_origin":
        for key in ("country_of_origin", "manufacturing_site", "lot_or_serial"):
            _require(isinstance(record.get(key), str) and record[key].strip(),
                     label + ": " + key + " required")
        _require(record["country_of_origin"] == component.get("country_of_origin"),
                 label + ": COO evidence does not match declared component COO")
        _require(record["manufacturing_site"] == component.get("manufacturing_site"),
                 label + ": manufacturing site evidence does not match component register")
        _require(not prohibited_origin(record["country_of_origin"]),
                 label + ": prohibited China/Hong Kong/Macao origin")
        _require(not prohibited_origin(record["manufacturing_site"]),
                 label + ": prohibited China/Hong Kong/Macao manufacturing site")
    elif kind == "beneficial_ownership":
        _require(record.get("legal_entity") == component.get("manufacturer"),
                 label + ": legal entity does not match manufacturer")
        owner_chain = record.get("beneficial_owner_chain")
        subtier_chain = record.get("subtier_provenance_chain")
        owner_fields = {"legal_entity", "jurisdiction", "ownership_percent", "control_basis", "evidence_reference"}
        _require(isinstance(owner_chain, list) and bool(owner_chain),
                 label + ": beneficial owner/control chain incomplete")
        for item in owner_chain:
            _require(isinstance(item, dict) and owner_fields.issubset(item),
                     label + ": each beneficial-owner entry needs legal_entity, jurisdiction, ownership_percent, control_basis and evidence_reference")
            for key in ("legal_entity", "jurisdiction", "control_basis", "evidence_reference"):
                _require(isinstance(item.get(key), str) and item[key].strip(),
                         label + ": beneficial-owner " + key + " required")
            percent = item.get("ownership_percent")
            _require(percent is None or (
                _finite_number(percent) and 0.0 <= float(percent) <= 100.0
            ), label + ": ownership_percent must be null or finite 0..100")
            _require(not any(prohibited_origin(item[key]) for key in ("legal_entity", "jurisdiction", "control_basis")),
                     label + ": China/Hong Kong/Macao ownership/control detected")
        subtier_fields = {"entity", "jurisdiction", "material_or_service", "evidence_reference"}
        _require(isinstance(subtier_chain, list) and bool(subtier_chain),
                 label + ": sub-tier provenance chain incomplete")
        for item in subtier_chain:
            _require(isinstance(item, dict) and subtier_fields.issubset(item),
                     label + ": each sub-tier entry needs entity, jurisdiction, material_or_service and evidence_reference")
            for key in subtier_fields:
                _require(isinstance(item.get(key), str) and item[key].strip(),
                         label + ": sub-tier " + key + " required")
            _require(not any(prohibited_origin(item[key]) for key in subtier_fields),
                     label + ": China/Hong Kong/Macao sub-tier provenance detected")
        _valid_date(record.get("as_of_date", ""), label + " ownership as_of_date")
    elif kind == "founder_approval":
        if fixture:
            _require(record.get("approved_by") == "PUI89 TEST FIXTURE",
                     label + ": test fixture must not impersonate Founder approval")
            _require(str(record.get("approval_reference", "")).startswith("TEST-ONLY-"),
                     label + ": test fixture approval reference must be explicitly non-authoritative")
        else:
            _require(record.get("approved_by") == "PUI89 Founder",
                     label + ": approval must identify PUI89 Founder")
            _require(isinstance(record.get("approval_reference"), str)
                     and record["approval_reference"].strip(),
                     label + ": Founder approval reference required")
        _valid_utc(record.get("approved_at_utc", ""), label)
    else:
        _require(kind in {"manufacturer_datasheet", "manufacturer_step"},
                 label + ": unsupported provenance evidence type")

    digest = record["sha256"]
    _require(isinstance(digest, str) and re.fullmatch(r"[0-9a-fA-F]{64}", digest) is not None,
             label + ": SHA-256 must be 64 hexadecimal characters")
    path = _inside(base, record["file"], label)
    if path_suffixes is not None:
        _require(path.suffix.lower() in path_suffixes,
                 label + ": file extension does not match evidence type")
    actual = _sha256(path)
    _require(actual.lower() == digest.lower(), label + ": evidence SHA-256 mismatch")
    return {"file": str(record["file"]), "sha256": actual, "source_url": record["source_url"],
            "issuer": record["issuer"], "evidence_type": kind, "document_date": record["document_date"],
            "test_fixture_only": fixture}

def verify_component_evidence(component, base, allow_test_fixtures=False):
    required = ("datasheet_evidence", "step_evidence", "origin_evidence", "ownership_evidence", "approval_evidence")
    missing = [key for key in required if not component.get(key)]
    _require(not missing,
             f"{component.get('id', 'unnamed')}: missing required evidence groups: " + ", ".join(missing))
    origins = component["origin_evidence"]
    _require(isinstance(origins, list) and bool(origins),
             f"{component.get('id', 'unnamed')}: COO evidence list empty")
    verified = {
        "datasheet_evidence": verify_evidence_record(component["datasheet_evidence"], base, "manufacturer_datasheet", component, allow_test_fixtures),
        "step_evidence": verify_evidence_record(component["step_evidence"], base, "manufacturer_step", component, allow_test_fixtures),
        "origin_evidence": [verify_evidence_record(item, base, "lot_country_of_origin", component, allow_test_fixtures) for item in origins],
        "ownership_evidence": verify_evidence_record(component["ownership_evidence"], base, "beneficial_ownership", component, allow_test_fixtures),
        "approval_evidence": verify_evidence_record(component["approval_evidence"], base, "founder_approval", component, allow_test_fixtures),
    }
    flags = [verified["datasheet_evidence"]["test_fixture_only"], verified["step_evidence"]["test_fixture_only"],
             *[item["test_fixture_only"] for item in verified["origin_evidence"]],
             verified["ownership_evidence"]["test_fixture_only"], verified["approval_evidence"]["test_fixture_only"]]
    _require(len(set(flags)) == 1, f"{component.get('id', 'unnamed')}: mixed production and test-fixture provenance evidence")
    return {**verified, "test_fixture_only": flags[0], "required_evidence_group_count": 5}
