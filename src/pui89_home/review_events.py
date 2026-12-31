"""Evidence-linked, human-review-only local event record primitives.

These are in-memory reference objects. They do not provide durable storage,
notifications, alarm certification, diagnosis, or device-control authority.
"""
from __future__ import annotations

from dataclasses import dataclass, replace
from enum import Enum


class Severity(str, Enum):
    INFO = "INFO"
    WARNING = "WARNING"
    URGENT = "URGENT"


class EventStatus(str, Enum):
    OPEN = "OPEN"
    ACKNOWLEDGED = "ACKNOWLEDGED"
    DISMISSED = "DISMISSED"


@dataclass(frozen=True)
class ReviewEvent:
    event_id: str
    event_type: str
    severity: Severity
    evidence_refs: tuple[str, ...]
    rationale: str
    status: EventStatus = EventStatus.OPEN
    human_review_required: bool = True
    execution_authority: bool = False
    reviewed_by: str = ""
    review_note: str = ""


def create_review_event(
    *,
    event_id: str,
    event_type: str,
    severity: Severity,
    evidence_refs: tuple[str, ...] | list[str],
    rationale: str,
) -> ReviewEvent:
    """Create a reviewable event only when its source evidence is referenced."""
    for field, value in (("event_id", event_id), ("event_type", event_type),
                         ("rationale", rationale)):
        if not isinstance(value, str) or not value.strip():
            raise ValueError(f"{field}_required")
    if not isinstance(severity, Severity):
        raise ValueError("severity_invalid")
    if not isinstance(evidence_refs, (tuple, list)) or not evidence_refs:
        raise ValueError("evidence_refs_required")
    refs = tuple(evidence_refs)
    if any(not isinstance(ref, str) or not ref.strip() for ref in refs):
        raise ValueError("evidence_ref_invalid")
    if len(set(refs)) != len(refs):
        raise ValueError("duplicate_evidence_ref")
    return ReviewEvent(
        event_id=event_id.strip(),
        event_type=event_type.strip(),
        severity=severity,
        evidence_refs=refs,
        rationale=rationale.strip(),
    )


def review_event(
    event: ReviewEvent,
    *,
    decision: str,
    reviewer: str,
    note: str,
) -> ReviewEvent:
    """Acknowledge or dismiss an open event; never deletes or executes it."""
    if not isinstance(event, ReviewEvent):
        raise ValueError("event_invalid")
    if event.status is not EventStatus.OPEN:
        raise ValueError("event_not_open")
    if not isinstance(decision, str) or decision not in {"ACKNOWLEDGE", "DISMISS"}:
        raise ValueError("review_decision_invalid")
    if not isinstance(reviewer, str) or not reviewer.strip():
        raise ValueError("reviewer_required")
    if not isinstance(note, str) or not note.strip():
        raise ValueError("review_note_required")
    return replace(
        event,
        status=(EventStatus.ACKNOWLEDGED if decision == "ACKNOWLEDGE"
                else EventStatus.DISMISSED),
        reviewed_by=reviewer.strip(),
        review_note=note.strip(),
        human_review_required=False,
        execution_authority=False,
    )
