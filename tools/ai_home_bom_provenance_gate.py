"""Fail-closed field completeness screen for AI HOME Non-China BOM CSV.

Presence checks do not authenticate declarations, establish actual COO, verify
ownership/control, or approve a supplier. Complete rows are sent to human
ZCOR-6 review only; this tool never auto-approves a BOM line.
"""
from pathlib import Path
import csv

REQUIRED = (
    "manufacturer", "manufacturer_part_number", "actual_country_of_origin",
    "manufacturing_site", "ownership_and_subtier_evidence",
    "official_datasheet_or_certificate", "cad_part_or_instance_id",
)
UNKNOWN = {"", "TBD", "UNKNOWN", "N/A", "NOT VERIFIED"}
CHINA_TERMS = ("china", "prc", "people's republic of china")


def audit_bom_provenance(path):
    with Path(path).open("r", encoding="utf-8-sig", newline="") as handle:
        rows = list(csv.DictReader(handle))
    results = []
    for row in rows:
        line_id = (row.get("line_id") or "").strip() or "UNKNOWN_LINE"
        missing = [
            field for field in REQUIRED
            if (row.get(field) or "").strip().upper() in UNKNOWN
        ]
        provenance = " ".join((row.get(field) or "") for field in (
            "actual_country_of_origin", "manufacturing_site",
            "ownership_and_subtier_evidence",
        )).lower()
        explicit_china = any(term in provenance for term in CHINA_TERMS)
        if explicit_china:
            disposition = "REJECT_REVIEW_REQUIRED"
        elif missing:
            disposition = "HOLD_MISSING_EVIDENCE"
        else:
            disposition = "ELIGIBLE_FOR_HUMAN_ZCOR6_REVIEW"
        results.append({
            "line_id": line_id,
            "disposition": disposition,
            "missing_fields": tuple(missing),
        })
    return {
        "line_count": len(results),
        "hold_count": sum(x["disposition"] == "HOLD_MISSING_EVIDENCE" for x in results),
        "reject_review_count": sum(x["disposition"] == "REJECT_REVIEW_REQUIRED" for x in results),
        "human_review_count": sum(x["disposition"] == "ELIGIBLE_FOR_HUMAN_ZCOR6_REVIEW" for x in results),
        "rows": tuple(results),
        "evidence_class": "CSV_FIELD_COMPLETENESS_SCREEN_ONLY",
        "auto_approval": False,
    }
