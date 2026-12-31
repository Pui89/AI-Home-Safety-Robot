"""Fail-closed evidence gate for the AI HOME 13-row CAD input register.

Only repository-local evidence files are hash-verified. Remote references are
reported as unverified and cannot make an input eligible for review. Even a
complete, hash-matched package is only ready for independent review; this tool
does not prove geometry or close a physical engineering gate.
"""
from __future__ import annotations

import csv
import hashlib
import re
from datetime import date
from pathlib import Path, PurePosixPath

EVIDENCE_FIELDS = (
    "evidence_uri", "evidence_sha256", "reviewer",
    "approval_date", "approved_interface_ref",
)
REQUIRED_COLUMNS = {
    "input_id", "subsystem", "required_input", "minimum_evidence",
    "required_output", "blocking_gate", "status", "notes", *EVIDENCE_FIELDS,
}
UNKNOWN = {"", "TBD", "UNKNOWN", "N/A", "NOT VERIFIED", "NONE", "HOLD"}
SHA256 = re.compile(r"^[0-9a-fA-F]{64}$")


class CADInputError(ValueError):
    """Raised when the CAD input register is malformed."""


def _is_unknown(value: str) -> bool:
    return (value or "").strip().upper() in UNKNOWN


def _read_register(path: Path) -> list[dict[str, str]]:
    with path.open("r", encoding="utf-8-sig", newline="") as handle:
        reader = csv.DictReader(handle)
        headers = reader.fieldnames or []
        if not headers or any(not item or item != item.strip() for item in headers):
            raise CADInputError("CAD input register has blank or whitespace-padded headers")
        if len(headers) != len(set(headers)):
            raise CADInputError("CAD input register has duplicate headers")
        missing = sorted(REQUIRED_COLUMNS - set(headers))
        if missing:
            raise CADInputError("CAD input register missing required columns: " + ", ".join(missing))
        rows = list(reader)
    for line_number, row in enumerate(rows, start=2):
        if None in row or any(value is None for value in row.values()):
            raise CADInputError(f"CAD input register malformed row {line_number}")
    return rows


def _verify_repo_evidence(register: Path, uri: str, declared_hash: str) -> tuple[str | None, str | None]:
    if not uri.startswith("repo://"):
        return None, "evidence_uri_must_be_repo_local_for_hash_verification"
    raw = uri[len("repo://"):]
    relative = PurePosixPath(raw)
    if not raw or relative.is_absolute() or ".." in relative.parts or "\\" in raw:
        return None, "evidence_uri_path_is_unsafe"
    repository_root = register.resolve().parent.parent.parent
    target = (repository_root / Path(*relative.parts)).resolve()
    try:
        target.relative_to(repository_root)
    except ValueError:
        return None, "evidence_uri_escapes_repository_root"
    if not target.is_file():
        return None, "evidence_file_missing"
    if not SHA256.fullmatch(declared_hash or ""):
        return None, "evidence_sha256_must_be_64_hex_characters"
    actual = hashlib.sha256(target.read_bytes()).hexdigest()
    if actual.lower() != declared_hash.lower():
        return None, "evidence_sha256_mismatch"
    return actual, None


def audit_cad_input_closure(path: str | Path) -> dict:
    register = Path(path)
    rows = _read_register(register)
    ids = [row.get("input_id", "").strip() for row in rows]
    duplicate_ids = len(ids) != len(set(ids)) or any(not item for item in ids)
    results = []

    for row_number, row in enumerate(rows, start=2):
        input_id = row.get("input_id", "").strip() or f"ROW-{row_number}"
        blockers = []
        if _is_unknown(row.get("reviewer", "")):
            blockers.append("reviewer_missing_or_placeholder")
        if _is_unknown(row.get("approved_interface_ref", "")):
            blockers.append("approved_interface_ref_missing_or_placeholder")
        if row.get("status", "").strip().upper() != "CLOSED":
            blockers.append("status_not_closed")
        try:
            date.fromisoformat(row.get("approval_date", "").strip())
        except (TypeError, ValueError):
            blockers.append("approval_date_invalid")

        digest, evidence_error = _verify_repo_evidence(
            register, row.get("evidence_uri", "").strip(),
            row.get("evidence_sha256", "").strip(),
        )
        if evidence_error:
            blockers.append(evidence_error)
        results.append({
            "input_id": input_id,
            "missing": tuple(sorted(set(blockers))),
            "verified_evidence_sha256": digest,
        })

    eligible = (
        len(rows) == 13
        and not duplicate_ids
        and bool(rows)
        and all(not item["missing"] for item in results)
    )
    return {
        "row_count": len(rows),
        "expected_row_count": 13,
        "duplicate_or_missing_ids": duplicate_ids,
        "eligible_for_engineering_review": eligible,
        "state": "READY_FOR_INDEPENDENT_REVIEW_ONLY" if eligible else "HOLD",
        "rows": tuple(results),
        "hashes_verified": eligible,
        "physical_geometry_verified": False,
        "engineering_gate_closed": False,
        "auto_approval": False,
    }
