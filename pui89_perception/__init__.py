"""PUI89 indoor perception and presence-fusion software foundation."""

from .indoor import (
    ActionProposal, Detection, FailureReport, IndoorFrame,
    PerceptionResult, ProposalKind, build_indoor_world_state,
)
from .presence import (
    ConnectionState, Modality, PresenceResult, PresenceState,
    SensorAssessment, SensorObservation, evaluate_presence,
)

__all__ = [
    "ActionProposal", "Detection", "FailureReport", "IndoorFrame",
    "PerceptionResult", "ProposalKind", "build_indoor_world_state",
    "ConnectionState", "Modality", "PresenceResult", "PresenceState",
    "SensorAssessment", "SensorObservation", "evaluate_presence",
]