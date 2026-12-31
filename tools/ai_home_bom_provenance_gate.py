"""Fail-closed BOM provenance completeness screen for AI HOME.

This checks CSV structure and declared fields only. It cannot authenticate
source documents, establish actual COO, verify beneficial ownership, or approve
a supplier. A complete row is routed to independent human ZCOR-6 review only.
"""
from __future__ import annotations

import csv
import re
from pathlib import Path

REQUIRED = (
    "manufacturer", "manufacturer_part_number", "actual_country_of_origin",
    "manufacturing_site", "ownership_and_subtier_evidence",
    "official_datasheet_or_certificate", "cad_part_or_instance_id",
)
REQUIRED_COLUMNS = {"line_id", *REQUIRED, "quantity", "status"}
UNKNOWN = {"", "TBD", "UNKNOWN", "N/A", "NOT VERIFIED", "NONE", "HOLD", "UNVERIFIED"}
COUNTRY_PROHIBITED = {
    "cn", "chn", "china", "prc", "p r c", "mainland china",
    "peoples republic of china", "people s republic of china",
    "hong kong", "hk", "hkg", "macao", "macau", "mo",
}
PROHIBITED_PATTERNS = (
    r"\bchina(?:[- ](?:origin|based|owned|controlled|manufactured|made))?\b",
    r"\bprc(?:[- ](?:controlled|owned|based))?\b",
    r"\bchn\b",
    r"\bcn[- ](?:controlled|owned|based)\b",
    r"\bcontrolled\s+by\s+cn\b",
    r"\bhong\s+kong(?:[- ]based)?\b",
    r"\bhkg\b",
    r"\bmacao(?:[- ]based)?\b",
    r"\bmacau(?:[- ]based)?\b",
    r"\bchinese[- ](?:owned|controlled|manufactured|parent)\b",
    r"\b(?:owned|controlled)\s+by\s+(?:china|prc)\b",
)
NEGATED_PROHIBITED = re.compile(
    r"\b(?:non[- ]china|not\s+china|no\s+china|without\s+china|"
    r"excluding\s+china|exclude\s+china|non[- ]prc|not\s+prc|no\s+prc)\b",
    re.IGNORECASE,
)
PATTERNS = tuple(re.compile(pattern, re.IGNORECASE) for pattern in PROHIBITED_PATTERNS)


class BomInputError(ValueError):
    """Raised when the BOM CSV schema or rows are malformed."""


def _normalise(value: str) -> str:
    return re.sub(r"[^a-z0-9]+", " ", value.strip().lower()).strip()


def _unknown(value: str) -> bool:
    return _normalise(value) in {_normalise(item) for item in UNKNOWN}


def _prohibited_country(value: str) -> bool:
    return _normalise(value) in {_normalise(item) for item in COUNTRY_PROHIBITED}


def _prohibited_control_or_site(value: str) -> bool:
    cleaned = NEGATED_PROHIBITED.sub(" ", value or "")
    return any(pattern.search(cleaned) for pattern in PATTERNS)


def _read_rows(path: Path) -> list[dict[str, str]]:
    with path.open("r", encoding="utf-8-sig", newline="") as handle:
        reader = csv.DictReader(handle)
        headers = reader.fieldnames or []
        if not headers or any(not item or item != item.strip() for item in headers):
            raise BomInputError("BOM CSV has blank or whitespace-padded headers")
        if len(headers) != len(set(headers)):
            raise BomInputError("BOM CSV has duplicate headers")
        missing = sorted(REQUIRED_COLUMNS - set(headers))
        if missing:
            raise BomInputError("BOM CSV missing required columns: " + ", ".join(missing))
        rows = list(reader)
    for line_number, row in enumerate(rows, start=2):
        if None in row or any(value is None for value in row.values()):
            raise BomInputError(f"BOM CSV malformed row {line_number}")
    if not rows:
        raise BomInputError("BOM CSV contains no line items")
    return rows


def audit_bom_provenance(path: str | Path) -> dict:
    rows = _read_rows(Path(path))
    ids = [row.get("line_id", "").strip().casefold() for row in rows]
    duplicate_ids = len(ids) != len(set(ids)) or any(not item for item in ids)
    results = []

    for row_number, row in enumerate(rows, start=2):
        line_id = row.get("line_id", "").strip() or f"ROW-{row_number}"
        missing = [field for field in REQUIRED if _unknown(row.get(field, ""))]
        try:
            quantity = int(row.get("quantity", "").strip())
            if quantity <= 0:
                raise ValueError
        except (TypeError, ValueError):
            missing.append("quantity_invalid_or_missing")

        prohibited_fields = []
        if _prohibited_country(row.get("actual_country_of_origin", "")):
            prohibited_fields.append("actual_country_of_origin")
        for field in ("manufacturing_site", "ownership_and_subtier_evidence"):
            if _prohibited_control_or_site(row.get(field, "")):
                prohibited_fields.append(field)

        raw_id = row.get("line_id", "").strip().casefold()
        duplicate_line_id = not raw_id or ids.count(raw_id) > 1
        if prohibited_fields:
            disposition = "REJECT_PROHIBITED_ORIGIN_OR_CONTROL"
        elif duplicate_line_id:
            disposition = "HOLD_DUPLICATE_OR_MISSING_LINE_ID"
        elif missing:
            disposition = "HOLD_MISSING_OR_INVALID_FIELDS"
        else:
            disposition = "COMPLETE_FIELDS_REQUIRES_HUMAN_ZCOR6_REVIEW"

        results.append({
            "line_id": line_id,
            "disposition": disposition,
            "missing_fields": tuple(sorted(set(missing))),
            "prohibited_fields": tuple(sorted(set(prohibited_fields))),
        })

    return {
        "line_count": len(results),
        "hold_count": sum(item["disposition"].startswith("HOLD_") for item in results),
        "reject_count": sum(item["disposition"] == "REJECT_PROHIBITED_ORIGIN_OR_CONTROL" for item in results),
        "human_review_count": sum(
            item["disposition"] == "COMPLETE_FIELDS_REQUIRES_HUMAN_ZCOR6_REVIEW"
            for item in results
        ),
        "duplicate_or_missing_line_ids": duplicate_ids,
        "rows": tuple(results),
        "evidence_class": "CSV_FIELD_COMPLETENESS_ONLY_NOT_AUTHENTICATED",
        "human_zcor6_review_required": True,
        "auto_approval": False,
        "supplier_approval": False,
    }
