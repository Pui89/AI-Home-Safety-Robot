"""Fail-closed bridge from time-aligned evidence to human-review safety gate."""
from __future__ import annotations

from dataclasses import dataclass
from math import isfinite

from .safety_gate import ActionRequest, Decision, EvidenceStatus, evaluate_proposal
from .time_alignment import AlignmentReport, AlignedEvidence, KeyAssessment, KeyDisposition


@dataclass(frozen=True)
class FusionReviewResult:
    decision: Decision
    reasons: tuple[str, ...]
    evidence_source_count: int
    reviewed_key_count: int
    actuator_authority: bool = False


def evaluate_fusion_for_human_review(
    report: AlignmentReport,
    *,
    action_category: str,
    minimum_independent_sources: int = 2,
) -> FusionReviewResult:
    """Permit only a human-review request when every fused key is corroborated.

    A REVIEW_REQUIRED result is not permission to execute. The bridge does not
    add evidence or infer safety from absent modalities.
    """
    if type(minimum_independent_sources) is not int or minimum_independent_sources < 2:
        return FusionReviewResult(Decision.HOLD, ("INVALID_MINIMUM_SOURCE_POLICY",), 0, 0)
    if not isinstance(report, AlignmentReport):
        return FusionReviewResult(Decision.HOLD, ("INVALID_ALIGNMENT_REPORT",), 0, 0)
    if not isinstance(action_category, str) or not action_category.strip():
        return FusionReviewResult(Decision.BLOCKED, ("INVALID_ACTION_CATEGORY",), 0, 0)

    if (not isinstance(report.status, str)
            or not isinstance(report.assessments, (tuple, list))
            or type(report.actuator_authority) is not bool
            or report.actuator_authority):
        return FusionReviewResult(Decision.HOLD, ("INVALID_OR_AUTHORIZED_REPORT",), 0, 0)
    if any(not isinstance(a, KeyAssessment)
           or not isinstance(a.semantic_key, str) or not a.semantic_key.strip()
           or not isinstance(a.evidence, (tuple, list))
           or not isinstance(a.disposition, KeyDisposition)
           for a in report.assessments):
        return FusionReviewResult(Decision.HOLD, ("INVALID_KEY_ASSESSMENT",), 0, 0)
    if any(not isinstance(item, AlignedEvidence)
           or not isinstance(item.source_id, str) or not item.source_id.strip()
           or not isinstance(item.modality, str) or not item.modality.strip()
           or not isinstance(item.corrected_timestamp_s, (int, float))
           or isinstance(item.corrected_timestamp_s, bool)
           or not isfinite(item.corrected_timestamp_s)
           or not isinstance(item.clock_uncertainty_s, (int, float))
           or isinstance(item.clock_uncertainty_s, bool)
           or not isfinite(item.clock_uncertainty_s)
           or item.clock_uncertainty_s < 0
           for assessment in report.assessments for item in assessment.evidence):
        return FusionReviewResult(Decision.HOLD, ("INVALID_ALIGNED_EVIDENCE",), 0, 0)
    if not isinstance(report.rejected, (tuple, list)) or any(
        not isinstance(reason, str) for reason in report.rejected
    ):
        return FusionReviewResult(Decision.HOLD, ("INVALID_REJECTION_LOG",), 0, 0)
    assessments = report.assessments
    all_sources = {
        item.source_id
        for assessment in assessments
        for item in assessment.evidence
        if isinstance(item.source_id, str) and item.source_id.strip()
    }
    enough_sources = bool(assessments) and all(
        len({item.source_id for item in assessment.evidence}) >= minimum_independent_sources
        for assessment in assessments
    )
    all_agreed = bool(assessments) and all(
        assessment.disposition is KeyDisposition.AGREEMENT
        and assessment.representative_value is not None
        for assessment in assessments
    )
    no_rejected = not report.rejected
    has_timestamps = bool(assessments) and all(
        bool(assessment.evidence)
        and all(item.corrected_timestamp_s >= 0 for item in assessment.evidence)
        for assessment in assessments
    )
    has_provenance = bool(assessments) and all(
        bool(assessment.evidence)
        and all(isinstance(item.provenance_ref, str) and item.provenance_ref.strip()
                for item in assessment.evidence)
        for assessment in assessments
    )
    consistent = all_agreed and report.status == "ALIGNED_EVIDENCE"
    evidence = EvidenceStatus(
        source_present=enough_sources,
        timestamp_present=has_timestamps,
        provenance_present=has_provenance,
        sensor_healthy=enough_sources and no_rejected,
        evidence_fresh=has_timestamps,
        evidence_consistent=consistent,
        uncertainty_resolved=consistent,
    )
    decision, reasons = evaluate_proposal(
        evidence,
        ActionRequest(category=action_category, human_review_required=True,
                      execution_requested=False),
    )
    return FusionReviewResult(decision, reasons, len(all_sources), len(assessments), False)
