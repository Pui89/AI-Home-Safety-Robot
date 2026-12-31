"""Regression tests for AI HOME software-only reference layers.

These tests do not substitute for sensors, physical privacy controls, alarms,
persistent storage, robot motion, safety hardware or product qualification.
"""
import sys
import unittest
from datetime import datetime, timezone
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from pui89_home.observation import SensorObservation, assess_observation
from pui89_home.privacy import (
    CameraPrivacyEvidence, InhibitState, ShutterState, assess_camera_privacy,
)
from pui89_home.review_events import (
    EventStatus, Severity, create_review_event, review_event,
)


NOW = datetime(2027, 1, 1, 0, 0, tzinfo=timezone.utc)


def good_observation(**overrides):
    values = dict(
        sample_id="sample-001", sensor_id="sensor-001",
        source_ref="local-test-fixture", unit="degC",
        observed_at="2027-01-01T00:00:00+00:00",
        received_at="2027-01-01T00:00:00+00:00",
        value=25.0, uncertainty=0.2, sensor_healthy=True,
        calibration_valid=True, provenance_verified=True,
    )
    values.update(overrides)
    return SensorObservation(**values)


class ObservationContractTests(unittest.TestCase):
    def test_complete_fresh_observation_is_review_only(self):
        result = assess_observation(good_observation(), now=NOW, max_age_seconds=2)
        self.assertEqual(result.status, "ELIGIBLE_FOR_HUMAN_REVIEW")
        self.assertTrue(result.eligible_for_human_review)
        self.assertFalse(result.execution_authority)

    def test_stale_observation_holds(self):
        obs = good_observation(observed_at="2026-12-31T23:59:00+00:00",
                               received_at="2026-12-31T23:59:00+00:00")
        self.assertIn("observation_stale",
                      assess_observation(obs, now=NOW, max_age_seconds=2).reasons)

    def test_future_observation_holds(self):
        obs = good_observation(observed_at="2027-01-01T00:00:01+00:00",
                               received_at="2027-01-01T00:00:01+00:00")
        self.assertIn("observation_from_future",
                      assess_observation(obs, now=NOW, max_age_seconds=2).reasons)

    def test_future_receipt_holds_when_observation_is_current(self):
        obs = good_observation(received_at="2027-01-01T00:00:01+00:00")
        self.assertIn("receipt_from_future",
                      assess_observation(obs, now=NOW, max_age_seconds=2).reasons)

    def test_naive_timestamp_holds(self):
        obs = good_observation(observed_at="2027-01-01T00:00:00")
        self.assertIn("observed_at_timezone_missing",
                      assess_observation(obs, now=NOW, max_age_seconds=2).reasons)

    def test_invalid_timestamp_holds(self):
        obs = good_observation(observed_at="not-a-time")
        self.assertIn("observed_at_invalid",
                      assess_observation(obs, now=NOW, max_age_seconds=2).reasons)

    def test_received_before_observed_holds(self):
        obs = good_observation(received_at="2026-12-31T23:59:59+00:00")
        self.assertIn("received_before_observed",
                      assess_observation(obs, now=NOW, max_age_seconds=2).reasons)

    def test_missing_provenance_holds(self):
        obs = good_observation(provenance_verified=False)
        self.assertIn("provenance_verified_not_verified",
                      assess_observation(obs, now=NOW, max_age_seconds=2).reasons)

    def test_sensor_unhealthy_holds(self):
        obs = good_observation(sensor_healthy=False)
        self.assertIn("sensor_healthy_not_verified",
                      assess_observation(obs, now=NOW, max_age_seconds=2).reasons)

    def test_calibration_missing_holds(self):
        obs = good_observation(calibration_valid=False)
        self.assertIn("calibration_valid_not_verified",
                      assess_observation(obs, now=NOW, max_age_seconds=2).reasons)

    def test_boolean_numeric_value_is_rejected(self):
        obs = good_observation(value=True)
        self.assertIn("value_not_finite_numeric",
                      assess_observation(obs, now=NOW, max_age_seconds=2).reasons)

    def test_nan_value_is_rejected(self):
        obs = good_observation(value=float("nan"))
        self.assertIn("value_not_finite_numeric",
                      assess_observation(obs, now=NOW, max_age_seconds=2).reasons)

    def test_huge_integer_value_is_rejected_without_exception(self):
        obs = good_observation(value=10 ** 1000)
        self.assertIn("value_not_finite_numeric",
                      assess_observation(obs, now=NOW, max_age_seconds=2).reasons)

    def test_huge_uncertainty_is_rejected_without_exception(self):
        obs = good_observation(uncertainty=10 ** 1000)
        self.assertIn("uncertainty_invalid",
                      assess_observation(obs, now=NOW, max_age_seconds=2).reasons)

    def test_huge_max_age_is_rejected_without_exception(self):
        result = assess_observation(good_observation(), now=NOW, max_age_seconds=10 ** 1000)
        self.assertEqual(result.status, "HOLD")

    def test_negative_uncertainty_is_rejected(self):
        obs = good_observation(uncertainty=-0.1)
        self.assertIn("uncertainty_invalid",
                      assess_observation(obs, now=NOW, max_age_seconds=2).reasons)

    def test_invalid_max_age_holds(self):
        result = assess_observation(good_observation(), now=NOW, max_age_seconds=float("nan"))
        self.assertEqual(result.status, "HOLD")
        self.assertIn("max_age_invalid", result.reasons)

    def test_naive_now_holds(self):
        result = assess_observation(good_observation(),
                                    now=datetime(2027, 1, 1), max_age_seconds=2)
        self.assertIn("now_timezone_missing", result.reasons)

    def test_wrong_observation_type_holds(self):
        result = assess_observation(None, now=NOW, max_age_seconds=2)
        self.assertEqual(result.status, "HOLD")


class CameraPrivacyContractTests(unittest.TestCase):
    def evidence(self, **overrides):
        values = dict(
            camera_id="camera-01", shutter_state=ShutterState.OPEN,
            hardware_inhibit_state=InhibitState.INACTIVE,
            independent_hardware_inhibit_present=True,
            owner_physically_confirmed_open=True,
        )
        values.update(overrides)
        return CameraPrivacyEvidence(**values)

    def test_open_state_only_requests_hardware_verification(self):
        result = assess_camera_privacy(self.evidence())
        self.assertEqual(result.status, "SOFTWARE_PRECHECK_COMPLETE_HARDWARE_TEST_REQUIRED")
        self.assertFalse(result.capture_authorized)
        self.assertTrue(result.requires_hardware_verification)

    def test_closed_shutter_blocks(self):
        result = assess_camera_privacy(self.evidence(shutter_state=ShutterState.CLOSED))
        self.assertEqual(result.status, "BLOCKED")

    def test_unknown_shutter_blocks(self):
        result = assess_camera_privacy(self.evidence(shutter_state=ShutterState.UNKNOWN))
        self.assertEqual(result.status, "BLOCKED")

    def test_faulted_shutter_blocks(self):
        result = assess_camera_privacy(self.evidence(shutter_state=ShutterState.FAULT))
        self.assertEqual(result.status, "BLOCKED")

    def test_active_hardware_inhibit_blocks(self):
        result = assess_camera_privacy(self.evidence(hardware_inhibit_state=InhibitState.ACTIVE))
        self.assertEqual(result.status, "BLOCKED")

    def test_unknown_hardware_inhibit_blocks(self):
        result = assess_camera_privacy(self.evidence(hardware_inhibit_state=InhibitState.UNKNOWN))
        self.assertEqual(result.status, "BLOCKED")

    def test_missing_independent_hardware_inhibit_blocks(self):
        result = assess_camera_privacy(self.evidence(independent_hardware_inhibit_present=False))
        self.assertEqual(result.status, "BLOCKED")

    def test_missing_owner_physical_confirmation_blocks(self):
        result = assess_camera_privacy(self.evidence(owner_physically_confirmed_open=False))
        self.assertEqual(result.status, "BLOCKED")

    def test_invalid_camera_evidence_blocks(self):
        self.assertEqual(assess_camera_privacy(None).status, "BLOCKED")


class HumanReviewEventTests(unittest.TestCase):
    def event(self):
        return create_review_event(
            event_id="event-001", event_type="environmental_change",
            severity=Severity.WARNING, evidence_refs=("sample-001",),
            rationale="Configured observation changed; human review required.",
        )

    def test_event_requires_evidence_and_never_authorises_execution(self):
        event = self.event()
        self.assertEqual(event.status, EventStatus.OPEN)
        self.assertTrue(event.human_review_required)
        self.assertFalse(event.execution_authority)

    def test_event_requires_evidence_reference(self):
        with self.assertRaises(ValueError):
            create_review_event(event_id="e", event_type="x", severity=Severity.INFO,
                                evidence_refs=(), rationale="review")

    def test_duplicate_evidence_is_rejected(self):
        with self.assertRaises(ValueError):
            create_review_event(event_id="e", event_type="x", severity=Severity.INFO,
                                evidence_refs=("a", "a"), rationale="review")

    def test_invalid_severity_is_rejected(self):
        with self.assertRaises(ValueError):
            create_review_event(event_id="e", event_type="x", severity="URGENT",
                                evidence_refs=("a",), rationale="review")

    def test_acknowledgement_requires_reviewer_and_note(self):
        with self.assertRaises(ValueError):
            review_event(self.event(), decision="ACKNOWLEDGE", reviewer="", note="checked")

    def test_acknowledgement_is_recorded_without_execution_authority(self):
        event = review_event(self.event(), decision="ACKNOWLEDGE",
                             reviewer="owner", note="reviewed")
        self.assertEqual(event.status, EventStatus.ACKNOWLEDGED)
        self.assertFalse(event.human_review_required)
        self.assertFalse(event.execution_authority)

    def test_dismissal_is_recorded_without_deleting_event(self):
        event = review_event(self.event(), decision="DISMISS",
                             reviewer="owner", note="not relevant")
        self.assertEqual(event.status, EventStatus.DISMISSED)
        self.assertEqual(event.event_id, "event-001")
        self.assertFalse(event.execution_authority)

    def test_closed_event_cannot_be_reviewed_twice(self):
        event = review_event(self.event(), decision="ACKNOWLEDGE",
                             reviewer="owner", note="checked")
        with self.assertRaises(ValueError):
            review_event(event, decision="DISMISS", reviewer="owner", note="again")

    def test_invalid_decision_is_rejected(self):
        with self.assertRaises(ValueError):
            review_event(self.event(), decision="DELETE", reviewer="owner", note="no")

    def test_unhashable_or_non_string_decision_is_rejected_cleanly(self):
        for decision in ([], {}, None, 1):
            with self.subTest(decision=decision):
                with self.assertRaisesRegex(ValueError, "review_decision_invalid"):
                    review_event(self.event(), decision=decision, reviewer="owner", note="checked")

    def test_review_requires_note(self):
        with self.assertRaises(ValueError):
            review_event(self.event(), decision="DISMISS", reviewer="owner", note="")
