import json
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "pui89_models"))
from pui89_shared_core_v01 import (
    assess_observation_evidence,
    build_failure_report,
    build_home_v01_records,
    build_world_state,
)


class HomeSharedCoreV01Tests(unittest.TestCase):
    def make_bundle(self):
        return build_home_v01_records(
            observation_id="home-fixture-001",
            source_ref="synthetic://home/vision/001",
            observed_at="2026-11-01T00:00:00Z",
            recorded_at="2026-11-01T00:00:01Z",
            model_id="test-fixture-not-a-model",
            detections=[{
                "label": "possible water stain",
                "score": 0.62,
                "box_xyxy": [1.0, 2.0, 3.0, 4.0],
                "status": "MODEL_PROPOSAL_REQUIRES_REVIEW",
            }],
        )

    def test_vision_proposals_remain_unverified_and_advisory(self):
        bundle = self.make_bundle()
        self.assertEqual(bundle["observation"]["schema_version"], "0.1.0")
        self.assertEqual(bundle["observation"]["source"]["source_type"], "software")
        self.assertEqual(bundle["observation"]["quality"]["status"], "unknown")
        self.assertEqual(bundle["observation"]["payload"]["proposals"][0]["status"], "MODEL_PROPOSAL_REQUIRES_REVIEW")
        authority = bundle["action_proposal"]["authority"]
        self.assertEqual(authority["mode"], "advisory_only")
        self.assertIs(authority["human_approval_required"], True)
        self.assertIs(authority["execution_authorized"], False)

    def test_invalid_time_and_modality_are_rejected(self):
        args = dict(observation_id="x", source_ref="synthetic://x",
                    observed_at="2026-11-01T00:00:00Z", detections=[{"label": "x"}])
        with self.assertRaises(ValueError):
            build_home_v01_records(**{**args, "observed_at": "2026-11-01T00:00:00"})
        with self.assertRaises(ValueError):
            build_home_v01_records(**{**args, "modality": "ultrasound"})

    def test_shared_core_schema_required_fields_match(self):
        schema_dir = ROOT / "schemas" / "v0.1"
        bundle = self.make_bundle()
        for key, filename in (("observation", "observation.schema.json"), ("action_proposal", "action-proposal.schema.json")):
            schema = json.loads((schema_dir / filename).read_text(encoding="utf-8"))
            self.assertEqual(schema["properties"]["schema_version"]["const"], "0.1.0")
            self.assertTrue(set(schema["required"]).issubset(bundle[key].keys()))

    def test_world_state_preserves_unknowns_and_provenance(self):
        state = build_world_state(
            state_id="ws-001",
            updated_at="2026-11-01T00:00:00Z",
            evidence_refs=["obs-001"],
            entities=[{"entity_id": "room-1", "category": "room", "state": {"water_presence": "unknown"},
                       "evidence_refs": ["obs-001"], "confidence": 0.4}],
            unknowns=["Leak source is not established."],
            conflicts=["Two channels disagree."],
        )
        self.assertEqual(state["evidence_refs"], ["obs-001"])
        self.assertEqual(state["unknowns"], ["Leak source is not established."])
        self.assertEqual(state["entities"][0]["confidence"], 0.4)
        schema = json.loads((ROOT / "schemas/v0.1/world-state.schema.json").read_text(encoding="utf-8"))
        self.assertTrue(set(schema["required"]).issubset(state.keys()))

    def test_world_state_rejects_invalid_confidence_and_duplicate_entity(self):
        base = dict(state_id="ws", updated_at="2026-11-01T00:00:00Z", evidence_refs=[],
                    unknowns=[], entities=[{"entity_id": "x", "category": "room", "state": "unknown", "confidence": 1.1}])
        with self.assertRaises(ValueError):
            build_world_state(**base)
        duplicate = {**base, "entities": [
            {"entity_id": "x", "category": "room", "state": "unknown"},
            {"entity_id": "x", "category": "room", "state": "unknown"},
        ]}
        with self.assertRaises(ValueError):
            build_world_state(**duplicate)

    def test_failure_report_contract_and_validation(self):
        report = build_failure_report(
            failure_id="fail-001",
            occurred_at="2026-11-01T00:00:00Z",
            system_or_component="synthetic-sensor",
            severity="moderate",
            summary="Synthetic sensor timeout.",
            observed_result="No sample received.",
            expected_result="A timestamped sample.",
            evidence_refs=["fixture-001"],
            response_status="open",
        )
        schema = json.loads((ROOT / "schemas/v0.1/failure-report.schema.json").read_text(encoding="utf-8"))
        self.assertTrue(set(schema["required"]).issubset(report.keys()))
        with self.assertRaises(ValueError):
            build_failure_report(
                failure_id="x", occurred_at="2026-11-01T00:00:00Z",
                system_or_component="x", severity="impossible", summary="x",
                observed_result="x", evidence_refs=[],
            )

    def test_uncertain_stale_or_missing_observations_abstain(self):
        now = "2026-11-01T00:10:00Z"
        good = {"observation_id": "o1", "observed_at": "2026-11-01T00:09:00Z",
                "quality": {"status": "usable"}}
        stale = {"observation_id": "o2", "observed_at": "2026-11-01T00:00:00Z",
                 "quality": {"status": "usable"}}
        unknown = {"observation_id": "o3", "observed_at": "2026-11-01T00:09:00Z",
                   "quality": {"status": "unknown"}}
        self.assertEqual(assess_observation_evidence(observations=[good], now=now)["decision"],
                         "eligible_for_downstream_review")
        self.assertEqual(assess_observation_evidence(observations=[stale], now=now)["decision"], "abstain")
        self.assertEqual(assess_observation_evidence(observations=[unknown], now=now)["decision"], "abstain")
        self.assertEqual(assess_observation_evidence(observations=[], now=now)["decision"], "abstain")

    def test_invalid_limits_and_future_observations_are_rejected_or_abstained(self):
        with self.assertRaises(ValueError):
            assess_observation_evidence(observations=[], now="2026-11-01T00:00:00Z", max_age_seconds=-1)
        future = {"observation_id": "future", "observed_at": "2026-11-01T00:01:00Z",
                  "quality": {"status": "usable"}}
        self.assertEqual(assess_observation_evidence(
            observations=[future], now="2026-11-01T00:00:00Z")["decision"], "abstain")


if __name__ == "__main__":
    unittest.main()
