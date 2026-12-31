#!/usr/bin/env python3
"""Fail-closed completeness audit for the AI HOME integrated engineering gate matrix."""
from __future__ import annotations
import argparse
import csv
import json
import re
from pathlib import Path
from urllib.parse import urlparse

REQUIRED = {
    "gate_id", "workstream", "required_evidence", "verification_method",
    "acceptance_rule", "status", "evidence_ref", "release_effect",
}
PASS = {"PASS", "CLOSED", "APPROVED"}
PARTIAL_PREFIX = "PARTIAL_"
SHA256_FRAGMENT = re.compile(r"(?:^|&)sha256=([0-9a-fA-F]{64})(?:&|$)")


def valid_evidence_ref(value: str) -> bool:
    """Require an HTTPS evidence URL carrying a full SHA-256 digest fragment."""
    try:
        candidate = value.strip()
        parsed = urlparse(candidate)
        hostname = parsed.hostname
        _ = parsed.port  # Reject malformed ports, including non-numeric/out-of-range values.
        return (
            parsed.scheme == "https"
            and bool(hostname)
            and parsed.username is None
            and parsed.password is None
            and not any(char.isspace() for char in candidate)
            and SHA256_FRAGMENT.search(parsed.fragment) is not None
        )
    except ValueError:
        return False


def audit(path: Path):
    with path.open(newline="", encoding="utf-8-sig") as f:
        reader = csv.DictReader(f)
        headers = reader.fieldnames or []
        malformed_headers = [name for name in headers if not name or name != name.strip()]
        if malformed_headers:
            raise ValueError("Blank or whitespace-padded CSV header")
        missing = sorted(REQUIRED - set(headers))
        duplicates = sorted({name for name in headers if headers.count(name) > 1})
        if missing:
            raise ValueError("Missing columns: " + ", ".join(missing))
        if duplicates:
            raise ValueError("Duplicate columns: " + ", ".join(duplicates))
        rows = list(reader)
        for line, row in enumerate(rows, 2):
            if None in row or any(value is None for value in row.values()):
                raise ValueError(f"Malformed CSV row {line}: column count mismatch")

    if not rows:
        raise ValueError("Gate matrix is empty")

    ids = set()
    blockers = []
    for n, row in enumerate(rows, 2):
        gid = (row.get("gate_id") or "").strip()
        if not gid or gid in ids:
            blockers.append(f"row {n}: missing/duplicate gate_id")
        ids.add(gid)

        for field in (
            "workstream", "required_evidence", "verification_method",
            "acceptance_rule", "release_effect", "current_evidence",
            "remaining_gap", "next_action",
        ):
            if not (row.get(field) or "").strip():
                blockers.append(f"{gid}: {field} missing")

        status = (row.get("status") or "").strip().upper()
        evidence = (row.get("evidence_ref") or "").strip()
        if status not in PASS:
            blockers.append(f"{gid}: status={status or 'EMPTY'}")
        if status in PASS and not evidence:
            blockers.append(f"{gid}: PASS requires evidence_ref")
        elif status in PASS and not valid_evidence_ref(evidence):
            blockers.append(
                f"{gid}: evidence_ref must be HTTPS and include a full SHA-256 fragment"
            )

    return {
        "status": "HOLD" if blockers else "PASS_MATRIX_ONLY",
        "gate_count": len(rows),
        "closed_gate_count": sum(
            (r.get("status") or "").strip().upper() in PASS for r in rows
        ),
        "partial_gate_count": sum(
            (r.get("status") or "").strip().upper().startswith(PARTIAL_PREFIX) for r in rows
        ),
        "blocker_count": len(blockers),
        "blockers": blockers,
        "limitation": (
            "This audit validates register structure and evidence-reference syntax only. "
            "It does not fetch evidence, recompute referenced file hashes, or execute CAD, "
            "FEA, electrical, supplier, safety or physical tests."
        ),
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--matrix",
        type=Path,
        default=Path(__file__).with_name("AI_HOME_INTEGRATED_RELEASE_GATE_MATRIX.csv"),
    )
    args = parser.parse_args()
    try:
        result = audit(args.matrix)
    except (OSError, UnicodeError, csv.Error, ValueError) as exc:
        print(json.dumps({"status": "INPUT_ERROR", "error": str(exc)}, indent=2))
        return 3
    print(json.dumps(result, indent=2))
    return 2 if result["blockers"] else 0


if __name__ == "__main__":
    raise SystemExit(main())
