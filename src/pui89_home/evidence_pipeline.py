"""Fail-closed software path from gateway events to human review."""
from __future__ import annotations
from dataclasses import dataclass
from typing import Mapping, Sequence
from .fusion_safety_bridge import FusionReviewResult, evaluate_fusion_for_human_review
from .sensor_gateway import CanonicalSensorEvent, GatewayResult, SensorGateway
from .time_alignment import AlignmentReport, ClockSyncRecord, TimedEvidence, TimeAlignedEvidenceFusion

@dataclass(frozen=True)
class EvidencePipelineResult:
    status: str
    gateway_results: tuple[GatewayResult, ...]
    alignment_report: AlignmentReport | None
    review_result: FusionReviewResult | None
    reasons: tuple[str, ...]
    accepted_source_ids: tuple[str, ...]
    actuator_authority: bool = False

class AIHomeEvidencePipeline:
    def __init__(self, gateway: SensorGateway, aligner: TimeAlignedEvidenceFusion | None = None) -> None:
        if not isinstance(gateway, SensorGateway):
            raise TypeError("gateway must be a SensorGateway")
        if aligner is not None and not isinstance(aligner, TimeAlignedEvidenceFusion):
            raise TypeError("aligner must be a TimeAlignedEvidenceFusion")
        self.gateway = gateway
        self.aligner = aligner or TimeAlignedEvidenceFusion()

    def process(self, events: Sequence[CanonicalSensorEvent], timed_evidence: Sequence[TimedEvidence],
                clock_records: Mapping[str, ClockSyncRecord], *, now_s: float,
                action_category: str = "notify") -> EvidencePipelineResult:
        if not isinstance(events, (tuple, list)) or not events:
            return EvidencePipelineResult("HOLD", (), None, None, ("NO_SENSOR_EVENTS",), ())
        if not isinstance(timed_evidence, (tuple, list)) or not timed_evidence:
            return EvidencePipelineResult("HOLD", (), None, None, ("NO_TIMED_EVIDENCE",), ())
        if not isinstance(clock_records, Mapping):
            return EvidencePipelineResult("HOLD", (), None, None, ("CLOCK_RECORDS_INVALID",), ())
        gateway_results = tuple(self.gateway.ingest(event) for event in events)
        failed = tuple(f"gateway[{i}]:{result.reason}" for i, result in enumerate(gateway_results) if not result.accepted)
        accepted_sources = tuple(sorted({result.source_id for result in gateway_results if result.accepted and isinstance(result.source_id, str)}))
        if failed:
            return EvidencePipelineResult("HOLD", gateway_results, None, None, ("GATEWAY_REJECTED",) + failed, accepted_sources)

        # Bind every evidence record to the exact accepted source event's
        # calibration and clock domain before cross-modal alignment.
        event_by_source: dict[str, CanonicalSensorEvent] = {}
        for event in events:
            if not isinstance(event, CanonicalSensorEvent) or not isinstance(event.source_id, str):
                return EvidencePipelineResult("HOLD", gateway_results, None, None,
                    ("GATEWAY_EVENT_BINDING_INVALID",), accepted_sources)
            if event.source_id in event_by_source:
                return EvidencePipelineResult("HOLD", gateway_results, None, None,
                    ("DUPLICATE_GATEWAY_SOURCE_EVENT",), accepted_sources)
            event_by_source[event.source_id] = event

        evidence_sources = {item.source_id for item in timed_evidence if isinstance(item, TimedEvidence) and isinstance(item.source_id, str)}
        if evidence_sources != set(accepted_sources):
            return EvidencePipelineResult("HOLD", gateway_results, None, None, ("GATEWAY_EVIDENCE_SOURCE_SET_MISMATCH",), accepted_sources)
        for index, item in enumerate(timed_evidence):
            if not isinstance(item, TimedEvidence):
                continue  # The aligner records and rejects malformed evidence.
            event = event_by_source.get(item.source_id)
            if event is None or item.calibration_id != event.calibration_id or item.clock_domain != event.clock_domain:
                return EvidencePipelineResult("HOLD", gateway_results, None, None,
                    (f"GATEWAY_EVIDENCE_METADATA_MISMATCH[{index}]",), accepted_sources)

        try:
            alignment = self.aligner.assess(timed_evidence, clock_records, now_s=now_s)
        except (TypeError, ValueError):
            return EvidencePipelineResult("HOLD", gateway_results, None, None, ("ALIGNMENT_INPUT_INVALID",), accepted_sources)
        review = evaluate_fusion_for_human_review(alignment, action_category=action_category)
        reasons = tuple(review.reasons)
        if review.decision.value != "REVIEW_REQUIRED":
            return EvidencePipelineResult("HOLD", gateway_results, alignment, review,
                ("HUMAN_REVIEW_GATE_NOT_PASSED",) + reasons, accepted_sources)
        return EvidencePipelineResult("REVIEW_REQUIRED", gateway_results, alignment, review, reasons, accepted_sources, False)
