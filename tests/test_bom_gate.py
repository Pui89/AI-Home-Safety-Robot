import pytest

from pui89_home.bom_gate import BomEvidence, assess_bom_evidence


def candidate(**changes):
    values = dict(
        manufacturer="Example Maker", exact_part_number="ABC-123",
        country_of_manufacture="Thailand",
        country_of_origin_evidence="origin-declaration.pdf#sha256:abc",
        upstream_origin_evidence="upstream-traceability.csv#sha256:def",
        ownership_screen_evidence="ownership-review.md#sha256:ghi",
        datasheet_evidence="datasheet.pdf#sha256:jkl",
        safety_evidence="safety-report.pdf#sha256:mno",
        licence_evidence="licence.txt#sha256:pqr",
    )
    values.update(changes)
    return BomEvidence(**values)


def test_complete_record_is_only_eligible_for_human_review():
    result = assess_bom_evidence(candidate())
    assert result.status == "ELIGIBLE_FOR_HUMAN_REVIEW"
    assert "not_independently_verified" in result.reasons[0]


def test_china_origin_is_rejected():
    result = assess_bom_evidence(candidate(country_of_manufacture="China"))
    assert result.status == "REJECT"
    assert "prohibited_country_of_manufacture" in result.reasons


@pytest.mark.parametrize("field", [
    "country_of_origin_evidence", "upstream_origin_evidence",
    "ownership_screen_evidence", "datasheet_evidence",
    "safety_evidence", "licence_evidence",
])
def test_missing_evidence_fails_closed(field):
    result = assess_bom_evidence(candidate(**{field: ""}))
    assert result.status == "HOLD"


def test_unknown_origin_holds_for_missing_evidence():
    result = assess_bom_evidence(candidate(
        country_of_manufacture="UNKNOWN", country_of_origin_evidence=""
    ))
    assert result.status == "HOLD"
