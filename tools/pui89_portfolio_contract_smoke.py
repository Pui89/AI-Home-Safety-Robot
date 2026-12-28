"""Cross-product policy smoke checks; not product implementation or physical validation."""
from __future__ import annotations

PRODUCT_POLICIES = {
    "AI HOME": {
        "authority": "human_review_only",
        "forbidden": ("actuator_control", "replace_certified_alarm", "face_identification"),
    },
    "AI NOMAD": {
        "authority": "user_directed_supervised",
        "forbidden": ("autonomous_follow_claim", "unsupervised_mobility", "airline_approval_claim"),
    },
    "Sentinel": {
        "authority": "human_supervised_inspection",
        "forbidden": ("hazardous_atmosphere_entry", "autonomous_enforcement", "all_terrain_guarantee"),
    },
    "Global SUV": {
        "authority": "driver_advisory_only",
        "forbidden": ("automatic_braking", "steering_control", "propulsion_control"),
    },
    "Step-Through Scooter": {
        "authority": "rider_advisory_only",
        "forbidden": ("throttle_control", "steering_control", "braking_control"),
    },
    "Coconut Harvest AI": {
        "authority": "human_reviewed_decision_support",
        "forbidden": ("biological_maturity_claim", "human_label_dependency", "unverified_cut_command"),
    },
}

def evaluate_evidence_record(record: object) -> str:
    """Return HOLD for incomplete/untrusted records; otherwise REVIEW_ONLY."""
    if not isinstance(record, dict):
        return "HOLD"
    required = ("source_id", "timestamp", "provenance", "quality", "human_authority")
    if any(key not in record for key in required):
        return "HOLD"
    if any(not isinstance(record[key], str) or not record[key].strip()
           for key in ("source_id", "timestamp", "provenance")):
        return "HOLD"
    if record["quality"] != "verified" or record["human_authority"] is not True:
        return "HOLD"
    return "REVIEW_ONLY"
