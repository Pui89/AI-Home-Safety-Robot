"""AI HOME adapter for the pinned PUI89 Shared AI Core v0.1 contracts.

This module transforms caller-supplied records only. It does not load a model,
read sensors, infer hazards, control actuators, or establish product safety.
"""
from __future__ import annotations

from datetime import datetime, timezone

SCHEMA_VERSION = "0.1.0"
ALLOWED_MODALITIES = {
    "rgb", "depth", "thermal", "audio", "lidar", "radar", "imu", "gps",
    "xray", "chemical", "text", "other",
}
ALLOWED_QUALITY = {"usable", "degraded", "invalid", "unknown"}
ALLOWED_SEVERITY = {"informational", "low", "moderate", "high", "critical", "unknown"}
ALLOWED_RESPONSE = {"open", "contained", "investigating", "resolved", "unknown"}


def _timestamp(value: str, field: str = "timestamp") -> str:
    if not isinstance(value, str) or not value.strip():
        raise ValueError(f"{field} must be a non-empty ISO-8601 string")
    try:
        parsed = datetime.fromisoformat(value.replace("Z", "+00:00"))
    except ValueError as exc:
        raise ValueError(f"{field} must be valid ISO-8601") from exc
    if parsed.tzinfo is None or parsed.utcoffset() is None:
        raise ValueError(f"{field} must include a timezone")
    return value


def _nonempty(value, field: str) -> str:
    if not isinstance(value, str) or not value.strip():
        raise ValueError(f"{field} must be a non-empty string")
    return value


def _string_list(values, field: str, *, allow_empty: bool = True) -> list[str]:
    if not isinstance(values, list) or (not allow_empty and not values):
        raise ValueError(f"{field} must be a list")
    if any(not isinstance(item, str) or not item.strip() for item in values):
        raise ValueError(f"{field} items must be non-empty strings")
    if len(values) != len(set(values)):
        raise ValueError(f"{field} items must be unique")
    return list(values)


def build_home_v01_records(
    *, observation_id, source_ref, observed_at, detections,
    modality="rgb", model_id="unspecified", recorded_at=None,
):
    """Wrap caller-supplied model proposals as unverified advisory records."""
    observed_at = _timestamp(observed_at, "observed_at")
    recorded_at = _timestamp(recorded_at or observed_at, "recorded_at")
    observation_id = _nonempty(observation_id, "observation_id")
    source_ref = _nonempty(source_ref, "source_ref")
    model_id = _nonempty(model_id, "model_id")
    if modality not in ALLOWED_MODALITIES:
        raise ValueError("modality is not supported by Shared AI Core v0.1")
    if not isinstance(detections, list) or not detections:
        raise ValueError("detections must be a non-empty list of proposal objects")
    if not all(isinstance(item, dict) for item in detections):
        raise ValueError("detections must contain only proposal objects")

    observation = {
        "schema_version": SCHEMA_VERSION,
        "observation_id": observation_id,
        "observed_at": observed_at,
        "source": {
            "source_id": observation_id,
            "source_type": "software",
            "device_or_system": "PUI89 AI HOME vision adapter",
        },
        "modality": modality,
        "payload": {
            "model_id": model_id,
            "proposals": detections,
            "interpretation": "model_proposals_require_human_review",
        },
        "quality": {
            "status": "unknown",
            "notes": "No independent sensor verification, model accuracy validation, or safety validation is implied.",
        },
        "uncertainty": {
            "description": "Model proposals may be incorrect, incomplete, stale, or affected by occlusion and domain shift.",
        },
        "provenance": {"recorded_at": recorded_at, "dataset_or_file": source_ref},
    }
    proposal = {
        "schema_version": SCHEMA_VERSION,
        "proposal_id": f"home-vision-review:{observation_id}",
        "created_at": recorded_at,
        "objective": "Request human review of AI HOME vision proposals.",
        "actions": [{
            "action_id": f"review:{observation_id}",
            "description": "Ask a human reviewer to inspect the source image and model proposals.",
            "risk_level": "unknown",
            "preconditions": [
                "Confirm source permission and provenance.",
                "Treat model outputs as unverified proposals, not hazard findings.",
                "Use certified independent safety devices for smoke, fire, carbon monoxide, and electrical protection.",
            ],
            "expected_effect": "A human reviewer confirms, rejects, or requests more evidence.",
            "hazards": [
                "False positives and missed detections may occur.",
                "This record does not diagnose structural, electrical, fire, or health hazards.",
            ],
            "evidence_refs": [observation_id],
        }],
        "authority": {
            "mode": "advisory_only",
            "human_approval_required": True,
            "execution_authorized": False,
        },
        "uncertainties": [
            "No validated model accuracy or real-world safety performance is established.",
            "No robot movement, alarm, lock, valve, breaker, or appliance command is authorised.",
        ],
    }
    return {"observation": observation, "action_proposal": proposal}


def build_world_state(
    *, state_id, updated_at, evidence_refs, entities, unknowns,
    valid_until=None, conflicts=None, notes=None,
):
    """Build a provenance-linked state container from explicit caller facts.

    No inference or entity state is generated here. Unknowns must remain explicit.
    """
    state_id = _nonempty(state_id, "state_id")
    updated_at = _timestamp(updated_at, "updated_at")
    if valid_until is not None:
        valid_until = _timestamp(valid_until, "valid_until")
    evidence_refs = _string_list(evidence_refs, "evidence_refs")
    unknowns = _string_list(unknowns, "unknowns")
    conflicts = _string_list(conflicts or [], "conflicts")
    if not isinstance(entities, list) or not all(isinstance(item, dict) for item in entities):
        raise ValueError("entities must be a list of entity objects")

    normalised_entities = []
    all_refs = list(evidence_refs)
    seen_ids = set()
    for entity in entities:
        entity_id = _nonempty(entity.get("entity_id"), "entity.entity_id")
        category = _nonempty(entity.get("category"), "entity.category")
        if entity_id in seen_ids:
            raise ValueError("entity_id values must be unique")
        seen_ids.add(entity_id)
        if "state" not in entity:
            raise ValueError("entity.state is required; use an explicit unknown state when needed")
        confidence = entity.get("confidence")
        if confidence is not None and (
            isinstance(confidence, bool) or not isinstance(confidence, (int, float))
            or not 0 <= confidence <= 1
        ):
            raise ValueError("entity.confidence must be between 0 and 1")
        refs = _string_list(entity.get("evidence_refs", []), "entity.evidence_refs")
        for ref in refs:
            if ref not in all_refs:
                all_refs.append(ref)
        item = {
            "entity_id": entity_id,
            "category": category,
            "state": entity["state"],
        }
        if confidence is not None:
            item["confidence"] = float(confidence)
        if refs:
            item["evidence_refs"] = refs
        normalised_entities.append(item)

    result = {
        "schema_version": SCHEMA_VERSION,
        "state_id": state_id,
        "updated_at": updated_at,
        "evidence_refs": all_refs,
        "entities": normalised_entities,
        "unknowns": unknowns,
    }
    if valid_until is not None:
        result["valid_until"] = valid_until
    if conflicts:
        result["conflicts"] = conflicts
    if notes is not None:
        if not isinstance(notes, str):
            raise ValueError("notes must be a string")
        result["notes"] = notes
    return result


def build_failure_report(
    *, failure_id, occurred_at, system_or_component, severity, summary,
    observed_result, evidence_refs, response_status="open",
    expected_result=None, suspected_causes=None, corrective_actions=None,
    verified_by=None, verification_evidence_refs=None,
):
    """Create a traceable failure/near-miss record; never suppresses a failure."""
    failure_id = _nonempty(failure_id, "failure_id")
    occurred_at = _timestamp(occurred_at, "occurred_at")
    system_or_component = _nonempty(system_or_component, "system_or_component")
    summary = _nonempty(summary, "summary")
    if not isinstance(observed_result, str):
        raise ValueError("observed_result must be a string")
    if severity not in ALLOWED_SEVERITY:
        raise ValueError("severity is not allowed")
    if response_status not in ALLOWED_RESPONSE:
        raise ValueError("response_status is not allowed")
    result = {
        "schema_version": SCHEMA_VERSION,
        "failure_id": failure_id,
        "occurred_at": occurred_at,
        "system_or_component": system_or_component,
        "severity": severity,
        "summary": summary,
        "observed_result": observed_result,
        "evidence_refs": _string_list(evidence_refs, "evidence_refs"),
        "response_status": response_status,
    }
    if expected_result is not None:
        if not isinstance(expected_result, str):
            raise ValueError("expected_result must be a string")
        result["expected_result"] = expected_result
    for key, values in (
        ("suspected_causes", suspected_causes or []),
        ("corrective_actions", corrective_actions or []),
        ("verification_evidence_refs", verification_evidence_refs or []),
    ):
        checked = _string_list(values, key)
        if checked:
            result[key] = checked
    if verified_by is not None:
        result["verified_by"] = _nonempty(verified_by, "verified_by")
    return result


def assess_observation_evidence(*, observations, now, max_age_seconds=300):
    """Deterministic freshness/quality gate; eligible means reviewable, not safe."""
    now_value = datetime.fromisoformat(_timestamp(now, "now").replace("Z", "+00:00"))
    if isinstance(max_age_seconds, bool) or not isinstance(max_age_seconds, int) or max_age_seconds < 0:
        raise ValueError("max_age_seconds must be a non-negative integer")
    if not isinstance(observations, list) or not observations:
        return {"decision": "abstain", "reasons": ["no_observations"], "observation_ids": []}

    reasons = []
    ids = []
    for index, observation in enumerate(observations):
        if not isinstance(observation, dict):
            reasons.append(f"observation_{index}_malformed")
            continue
        obs_id = observation.get("observation_id")
        if isinstance(obs_id, str) and obs_id.strip():
            ids.append(obs_id)
        quality = observation.get("quality")
        if not isinstance(quality, dict) or quality.get("status") != "usable":
            reasons.append(f"observation_{index}_quality_not_usable")
        try:
            observed = datetime.fromisoformat(_timestamp(observation.get("observed_at"), "observed_at").replace("Z", "+00:00"))
            age = (now_value - observed).total_seconds()
            if age < 0:
                reasons.append(f"observation_{index}_from_future")
            elif age > max_age_seconds:
                reasons.append(f"observation_{index}_stale")
        except (TypeError, ValueError):
            reasons.append(f"observation_{index}_timestamp_invalid")

    if reasons:
        return {"decision": "abstain", "reasons": reasons, "observation_ids": ids}
    return {
        "decision": "eligible_for_downstream_review",
        "reasons": [],
        "observation_ids": ids,
        "limitation": "Fresh usable inputs only; this is not hazard detection, a safety decision, or actuation authority.",
    }
