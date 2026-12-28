"""Deterministic time alignment and conservative cross-modal evidence assessment.

No sensor clocks are synchronized here. This module consumes externally measured
clock-offset records and abstains when timing, provenance, quality or agreement
requirements are not met. It never grants actuator authority.
"""
from __future__ import annotations

from dataclasses import dataclass
from enum import Enum
from math import isfinite
from typing import Mapping, Optional


class EvidenceQuality(str, Enum):
    VALID = "VALID"
    DEGRADED = "DEGRADED"
    INVALID = "INVALID"


class KeyDisposition(str, Enum):
    AGREEMENT = "AGREEMENT"
    CONSISTENT_WITHIN_TOLERANCE = "CONSISTENT_WITHIN_TOLERANCE"
    CONFLICT = "CONFLICT"
    UNKNOWN = "UNKNOWN"


@dataclass(frozen=True)
class ClockSyncRecord:
    source_id: str
    clock_domain: str
    offset_to_reference_s: float
    uncertainty_s: float
    measured_at_s: float
    valid_until_s: float
    synchronized: bool
    clock_sync_id: str


@dataclass(frozen=True)
class TimedEvidence:
    source_id: str
    modality: str
    semantic_key: str
    value: object
    timestamp_s: float
    unit: Optional[str]
    quality: EvidenceQuality
    provenance_ref: str
    calibration_id: str
    clock_domain: str
    clock_sync_id: str


@dataclass(frozen=True)
class AlignedEvidence:
    source_id: str
    modality: str
    semantic_key: str
    value: object
    corrected_timestamp_s: float
    clock_uncertainty_s: float
    unit: Optional[str]
    provenance_ref: str


@dataclass(frozen=True)
class KeyAssessment:
    semantic_key: str
    disposition: KeyDisposition
    evidence: tuple[AlignedEvidence, ...]
    reason: str
    representative_value: object = None
    unit: Optional[str] = None


@dataclass(frozen=True)
class AlignmentReport:
    status: str
    assessments: tuple[KeyAssessment, ...]
    rejected: tuple[str, ...]
    max_observed_skew_s: Optional[float]
    actuator_authority: bool = False


class TimeAlignedEvidenceFusion:
    """Align evidence to a reference clock and preserve disagreements."""

    def __init__(
        self,
        *,
        max_age_s: float = 0.5,
        max_skew_s: float = 0.05,
        max_clock_uncertainty_s: float = 0.01,
        conflict_tolerances: Optional[Mapping[str, float]] = None,
    ) -> None:
        for name, value in (
            ("max_age_s", max_age_s),
            ("max_skew_s", max_skew_s),
            ("max_clock_uncertainty_s", max_clock_uncertainty_s),
        ):
            if (isinstance(value, bool) or not isinstance(value, (int, float))
                    or not isfinite(value) or value <= 0):
                raise ValueError(f"{name} must be finite and positive")
        self.max_age_s = float(max_age_s)
        self.max_skew_s = float(max_skew_s)
        self.max_clock_uncertainty_s = float(max_clock_uncertainty_s)
        self.conflict_tolerances = dict(conflict_tolerances or {})
        for key, tolerance in self.conflict_tolerances.items():
            if (not isinstance(key, str) or not key.strip()
                    or isinstance(tolerance, bool)
                    or not isinstance(tolerance, (int, float))
                    or not isfinite(tolerance) or tolerance < 0):
                raise ValueError("conflict tolerances require non-empty keys and finite non-negative values")

    @staticmethod
    def _finite(value: object) -> bool:
        return (not isinstance(value, bool) and isinstance(value, (int, float))
                and isfinite(value))

    def assess(
        self,
        evidence: tuple[TimedEvidence, ...] | list[TimedEvidence],
        clock_records: Mapping[str, ClockSyncRecord],
        *,
        now_s: float,
    ) -> AlignmentReport:
        if not self._finite(now_s) or now_s < 0:
            raise ValueError("now_s must be finite and non-negative")
        if not isinstance(evidence, (tuple, list)) or not isinstance(clock_records, Mapping):
            raise TypeError("evidence must be a sequence and clock_records a mapping")

        rejected: list[str] = []
        aligned: list[AlignedEvidence] = []
        for index, item in enumerate(evidence):
            tag = f"evidence[{index}]"
            if not isinstance(item, TimedEvidence):
                rejected.append(f"{tag}:INVALID_RECORD_TYPE")
                continue
            if (not isinstance(item.source_id, str) or not item.source_id.strip()
                    or not isinstance(item.modality, str) or not item.modality.strip()
                    or not isinstance(item.semantic_key, str) or not item.semantic_key.strip()):
                rejected.append(f"{tag}:INVALID_IDENTITY")
                continue
            if item.quality is not EvidenceQuality.VALID:
                rejected.append(f"{tag}:QUALITY_NOT_VALID")
                continue
            if (not isinstance(item.provenance_ref, str) or not item.provenance_ref.strip()
                    or not isinstance(item.calibration_id, str) or not item.calibration_id.strip()):
                rejected.append(f"{tag}:PROVENANCE_OR_CALIBRATION_MISSING")
                continue
            if not self._finite(item.timestamp_s) or item.timestamp_s < 0:
                rejected.append(f"{tag}:INVALID_TIMESTAMP")
                continue
            if not isinstance(item.value, (str, bool, int, float)):
                rejected.append(f"{tag}:UNSUPPORTED_OR_UNKNOWN_VALUE")
                continue
            if isinstance(item.value, float) and not isfinite(item.value):
                rejected.append(f"{tag}:NONFINITE_VALUE")
                continue
            if item.unit is not None and (not isinstance(item.unit, str) or not item.unit.strip()):
                rejected.append(f"{tag}:INVALID_UNIT")
                continue
            if (not isinstance(item.clock_domain, str) or not item.clock_domain.strip()
                    or not isinstance(item.clock_sync_id, str) or not item.clock_sync_id.strip()):
                rejected.append(f"{tag}:CLOCK_IDENTITY_MISSING")
                continue
            record = clock_records.get(item.source_id)
            if not isinstance(record, ClockSyncRecord):
                rejected.append(f"{tag}:CLOCK_RECORD_MISSING")
                continue
            if (record.source_id != item.source_id
                    or not isinstance(record.clock_domain, str) or not record.clock_domain.strip()
                    or not isinstance(record.clock_sync_id, str) or not record.clock_sync_id.strip()
                    or record.clock_sync_id != item.clock_sync_id
                    or record.clock_domain != item.clock_domain
                    or not isinstance(item.calibration_id, str) or not item.calibration_id.strip()
                    or type(record.synchronized) is not bool or not record.synchronized):
                rejected.append(f"{tag}:CLOCK_SYNC_NOT_VALID")
                continue
            numeric_clock_fields = (
                record.offset_to_reference_s, record.uncertainty_s,
                record.measured_at_s, record.valid_until_s,
            )
            if any(not self._finite(v) for v in numeric_clock_fields):
                rejected.append(f"{tag}:INVALID_CLOCK_METADATA")
                continue
            if (record.uncertainty_s < 0
                    or record.uncertainty_s > self.max_clock_uncertainty_s
                    or record.measured_at_s > now_s
                    or record.valid_until_s < record.measured_at_s
                    or record.valid_until_s < now_s):
                rejected.append(f"{tag}:CLOCK_SYNC_EXPIRED_OR_UNCERTAIN")
                continue
            corrected = float(item.timestamp_s) + float(record.offset_to_reference_s)
            age = now_s - corrected
            if age < -self.max_skew_s:
                rejected.append(f"{tag}:FUTURE_EVIDENCE")
                continue
            if age > self.max_age_s:
                rejected.append(f"{tag}:STALE_EVIDENCE")
                continue
            aligned.append(AlignedEvidence(
                item.source_id, item.modality, item.semantic_key, item.value,
                corrected, float(record.uncertainty_s), item.unit, item.provenance_ref,
            ))

        groups: dict[str, list[AlignedEvidence]] = {}
        for item in aligned:
            groups.setdefault(item.semantic_key, []).append(item)

        assessments: list[KeyAssessment] = []
        max_skew: Optional[float] = None
        for key, group in sorted(groups.items()):
            times = [item.corrected_timestamp_s for item in group]
            skew = max(times) - min(times)
            max_skew = skew if max_skew is None else max(max_skew, skew)
            if skew > self.max_skew_s:
                assessments.append(KeyAssessment(
                    key, KeyDisposition.UNKNOWN, tuple(group), "INTER_MODAL_SKEW_EXCEEDED",
                ))
                continue
            units = {item.unit for item in group}
            if len(units) != 1:
                assessments.append(KeyAssessment(
                    key, KeyDisposition.UNKNOWN, tuple(group), "UNIT_MISMATCH",
                ))
                continue
            values = [item.value for item in group]
            numeric = all(self._finite(value) for value in values)
            if numeric:
                tolerance = float(self.conflict_tolerances.get(key, 0.0))
                spread = max(float(v) for v in values) - min(float(v) for v in values)
                if spread > tolerance:
                    disposition = KeyDisposition.CONFLICT
                    reason = "NUMERIC_EVIDENCE_CONFLICT"
                    representative = None
                elif len(set(values)) == 1:
                    disposition = KeyDisposition.AGREEMENT
                    reason = "EXACT_NUMERIC_AGREEMENT"
                    representative = values[0]
                else:
                    disposition = KeyDisposition.CONSISTENT_WITHIN_TOLERANCE
                    reason = "WITHIN_CONFIGURED_TOLERANCE_NO_AVERAGING"
                    representative = None
            else:
                types = {type(value) for value in values}
                if len(types) != 1:
                    disposition = KeyDisposition.UNKNOWN
                    reason = "VALUE_TYPE_MISMATCH"
                    representative = None
                elif len(set(values)) == 1:
                    disposition = KeyDisposition.AGREEMENT
                    reason = "EXACT_VALUE_AGREEMENT"
                    representative = values[0]
                else:
                    disposition = KeyDisposition.CONFLICT
                    reason = "CATEGORICAL_EVIDENCE_CONFLICT"
                    representative = None
            assessments.append(KeyAssessment(
                key, disposition, tuple(group), reason, representative,
                next(iter(units)),
            ))

        if not aligned:
            status = "UNKNOWN"
        elif any(a.disposition in (KeyDisposition.CONFLICT, KeyDisposition.UNKNOWN)
                 for a in assessments):
            status = "PARTIAL_WITH_CONFLICT_OR_UNKNOWN"
        elif rejected:
            status = "PARTIAL_EVIDENCE_REJECTED"
        else:
            status = "ALIGNED_EVIDENCE"
        return AlignmentReport(status, tuple(assessments), tuple(rejected), max_skew, False)
