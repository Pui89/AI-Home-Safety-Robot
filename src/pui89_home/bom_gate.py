"""Fail-closed evidence completeness gate for AI HOME BOM candidates.

This module never approves a supplier or part. It only determines whether a
record is complete enough for a human review; incomplete/ambiguous records HOLD.
"""
from dataclasses import dataclass


@dataclass(frozen=True)
class BomEvidence:
    manufacturer: str
    exact_part_number: str
    country_of_manufacture: str
    country_of_origin_evidence: str
    upstream_origin_evidence: str
    ownership_screen_evidence: str
    datasheet_evidence: str
    safety_evidence: str
    licence_evidence: str


@dataclass(frozen=True)
class BomGateResult:
    status: str
    reasons: tuple[str, ...]


def assess_bom_evidence(record: BomEvidence) -> BomGateResult:
    if not isinstance(record, BomEvidence):
        return BomGateResult("HOLD", ("invalid_record_type",))
    fields = {
        "manufacturer": record.manufacturer,
        "exact_part_number": record.exact_part_number,
        "country_of_manufacture": record.country_of_manufacture,
        "country_of_origin_evidence": record.country_of_origin_evidence,
        "upstream_origin_evidence": record.upstream_origin_evidence,
        "ownership_screen_evidence": record.ownership_screen_evidence,
        "datasheet_evidence": record.datasheet_evidence,
        "safety_evidence": record.safety_evidence,
        "licence_evidence": record.licence_evidence,
    }
    missing = tuple(f"missing_{key}" for key, value in fields.items()
                    if not isinstance(value, str) or not value.strip())
    if missing:
        return BomGateResult("HOLD", missing)
    country = record.country_of_manufacture.strip().casefold()
    if country in {"china", "prc", "people's republic of china", "中国"}:
        return BomGateResult("REJECT", ("prohibited_country_of_manufacture",))
    # This is intentionally not an approval: upstream provenance and corporate
    # screening must be independently checked by a reviewer against source records.
    return BomGateResult(
        "ELIGIBLE_FOR_HUMAN_REVIEW",
        ("evidence_references_present_not_independently_verified",),
    )
