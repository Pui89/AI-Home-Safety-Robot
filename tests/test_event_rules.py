"""Tests for deterministic AI HOME event-rule contracts."""
import unittest
from pui89_home.event_rules import (
    FallLikeWindow, evaluate_contact_event, evaluate_fall_like_window,
    evaluate_prolonged_inactivity, validate_audio_model_evidence,
)


class EventRuleTests(unittest.TestCase):
    def test_fall_like_multi_cue_candidate(self):
        r = evaluate_fall_like_window(FallLikeWindow(3.0, 55.0, 0.02, 8.0),
            impact_threshold_g=2.5, orientation_threshold_deg=45,
            post_motion_max_g=0.1, min_stillness_seconds=5)
        self.assertEqual(r.status, "CANDIDATE_REQUIRES_HUMAN_CHECK")
        self.assertFalse(r.execution_authorized)

    def test_fall_like_single_cue_not_enough(self):
        r = evaluate_fall_like_window(FallLikeWindow(3.0, 10.0, 0.02, 8.0),
            impact_threshold_g=2.5, orientation_threshold_deg=45,
            post_motion_max_g=0.1, min_stillness_seconds=5)
        self.assertEqual(r.status, "NO_CANDIDATE_IN_THIS_WINDOW")

    def test_fall_like_physical_source_fails_closed(self):
        r = evaluate_fall_like_window(FallLikeWindow(3, 55, 0.02, 8, "physical"),
            impact_threshold_g=2.5, orientation_threshold_deg=45,
            post_motion_max_g=0.1, min_stillness_seconds=5)
        self.assertEqual(r.status, "INSUFFICIENT_EVIDENCE")

    def test_fall_like_nan_rejected(self):
        r = evaluate_fall_like_window(FallLikeWindow(float("nan"), 55, 0.02, 8),
            impact_threshold_g=2.5, orientation_threshold_deg=45,
            post_motion_max_g=0.1, min_stillness_seconds=5)
        self.assertEqual(r.status, "INSUFFICIENT_EVIDENCE")

    def test_unrepresentably_large_numbers_fail_closed(self):
        huge = 10 ** 10000
        result = evaluate_fall_like_window(FallLikeWindow(huge, 55, 0.02, 8),
            impact_threshold_g=2.5, orientation_threshold_deg=45,
            post_motion_max_g=0.1, min_stillness_seconds=5)
        self.assertEqual(result.status, "INSUFFICIENT_EVIDENCE")
        with self.assertRaisesRegex(ValueError, "thresholds_must_be_finite_numbers"):
            evaluate_fall_like_window(FallLikeWindow(3, 55, 0.02, 8),
                impact_threshold_g=huge, orientation_threshold_deg=45,
                post_motion_max_g=0.1, min_stillness_seconds=5)

    def test_inactivity_requires_occupancy(self):
        r = evaluate_prolonged_inactivity(occupancy_confirmed=None,
            seconds_since_activity=900, configured_limit_seconds=600)
        self.assertEqual(r.status, "INSUFFICIENT_EVIDENCE")

    def test_inactivity_candidate_requires_human(self):
        r = evaluate_prolonged_inactivity(occupancy_confirmed=True,
            seconds_since_activity=900, configured_limit_seconds=600)
        self.assertEqual(r.status, "CANDIDATE_REQUIRES_HUMAN_CHECK")
        self.assertFalse(r.execution_authorized)

    def test_inactivity_below_limit(self):
        r = evaluate_prolonged_inactivity(occupancy_confirmed=True,
            seconds_since_activity=100, configured_limit_seconds=600)
        self.assertEqual(r.status, "NO_CANDIDATE_IN_THIS_WINDOW")

    def test_contact_open_state(self):
        r = evaluate_contact_event(contact_closed=False, source_type="simulation",
            sensor_id="sim-contact-1", calibrated=True, label="door")
        self.assertEqual(r.reason, "open_state_observed_from_simulation")

    def test_contact_physical_requires_provenance_and_calibration(self):
        r = evaluate_contact_event(contact_closed=True, source_type="physical",
            sensor_id="c1", calibrated=False, manufacturer="Maker", model="M1")
        self.assertEqual(r.status, "INSUFFICIENT_EVIDENCE")
    def test_contact_malformed_types_fail_closed(self):
        for contact in ([], 1, "false"):
            with self.subTest(contact=contact):
                r = evaluate_contact_event(contact_closed=contact, source_type="simulation",
                    sensor_id="c1", calibrated=True)
                self.assertEqual(r.status, "INSUFFICIENT_EVIDENCE")
        for source in ([], {}):
            with self.subTest(source=source):
                r = evaluate_contact_event(contact_closed=True, source_type=source,
                    sensor_id="c1", calibrated=True)
                self.assertEqual(r.status, "INSUFFICIENT_EVIDENCE")

    def test_physical_contact_requires_literal_true_calibration_and_text_provenance(self):
        for calibrated, manufacturer, model in ((1, "Maker", "M1"), (True, [], "M1"), (True, "Maker", {})):
            with self.subTest(calibrated=calibrated, manufacturer=manufacturer, model=model):
                r = evaluate_contact_event(contact_closed=True, source_type="physical",
                    sensor_id="c1", calibrated=calibrated, manufacturer=manufacturer, model=model)
                self.assertEqual(r.status, "INSUFFICIENT_EVIDENCE")

    def test_audio_blocked_without_permission(self):
        r = validate_audio_model_evidence(model_id="m", weights_sha256="a"*64,
            validation_status="VALIDATED", capture_authorized=False, class_scores={"alarm": 0.9})
        self.assertEqual(r.status, "BLOCKED")

    def test_audio_not_validated(self):
        r = validate_audio_model_evidence(model_id="m", weights_sha256="a"*64,
            validation_status="NOT_VALIDATED", capture_authorized=True, class_scores={"alarm": 0.9})
        self.assertEqual(r.status, "NOT_AVAILABLE")

    def test_audio_invalid_hash(self):
        r = validate_audio_model_evidence(model_id="m", weights_sha256="bad",
            validation_status="VALIDATED", capture_authorized=True, class_scores={"alarm": 0.9})
        self.assertEqual(r.status, "INSUFFICIENT_EVIDENCE")

    def test_audio_invalid_score(self):
        r = validate_audio_model_evidence(model_id="m", weights_sha256="a"*64,
            validation_status="VALIDATED", capture_authorized=True, class_scores={"alarm": 1.2})
        self.assertEqual(r.status, "INSUFFICIENT_EVIDENCE")

    def test_audio_class_score_mapping_is_bounded(self):
        too_many = {f"class-{i}": 0.1 for i in range(101)}
        for scores in (too_many, {"x" * 129: 0.1}):
            with self.subTest(size=len(scores)):
                r = validate_audio_model_evidence(model_id="m", weights_sha256="a"*64,
                    validation_status="VALIDATED", capture_authorized=True, class_scores=scores)
                self.assertEqual(r.status, "INSUFFICIENT_EVIDENCE")


if __name__ == "__main__":
    unittest.main()
