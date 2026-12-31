import hashlib
import unittest
from datetime import datetime, timezone

from pui89_home.communication_update_contracts import (
    build_remote_notification_intent,
    reconcile_multi_unit_events,
    validate_rollback_plan,
    verify_update_package_preflight,
)


NOW = datetime(2027, 1, 1, 0, 0, tzinfo=timezone.utc)


class CommunicationUpdateContractTests(unittest.TestCase):
    def notification(self):
        return {"event_id": "evt-1", "event_type": "water_presence",
                "severity": "WARNING", "summary": "Water presence reported.",
                "evidence_refs": ["sensor-observation-1"]}

    def test_notification_intent_requires_all_security_and_consent_gates(self):
        r = build_remote_notification_intent(owner_opt_in=True,
            destination_authenticated=True, transport_encryption_verified=True,
            notification=self.notification(), evidence_ref="review-event-1")
        self.assertEqual(r["state"], "NOTIFICATION_INTENT_READY_FOR_TRANSPORT_REVIEW")
        self.assertFalse(r["remote_transport_authority"])
        self.assertFalse(r["notification_delivery_verified"])

    def test_notification_denied_without_owner_opt_in(self):
        r = build_remote_notification_intent(owner_opt_in=False,
            destination_authenticated=True, transport_encryption_verified=True,
            notification=self.notification(), evidence_ref="review-event-1")
        self.assertEqual(r["state"], "NOTIFICATION_DENIED")

    def test_notification_holds_on_unknown_authentication(self):
        r = build_remote_notification_intent(owner_opt_in=True,
            destination_authenticated=None, transport_encryption_verified=True,
            notification=self.notification(), evidence_ref="review-event-1")
        self.assertEqual(r["state"], "HOLD")

    def test_notification_rejects_extra_payload_fields(self):
        payload = self.notification(); payload["raw_image"] = "not-allowed"
        r = build_remote_notification_intent(owner_opt_in=True,
            destination_authenticated=True, transport_encryption_verified=True,
            notification=payload, evidence_ref="review-event-1")
        self.assertEqual(r["state"], "HOLD")

    def test_notification_rejects_long_summary(self):
        payload = self.notification(); payload["summary"] = "x" * 241
        r = build_remote_notification_intent(owner_opt_in=True,
            destination_authenticated=True, transport_encryption_verified=True,
            notification=payload, evidence_ref="review-event-1")
        self.assertEqual(r["state"], "HOLD")

    def test_notification_requires_evidence(self):
        r = build_remote_notification_intent(owner_opt_in=True,
            destination_authenticated=True, transport_encryption_verified=True,
            notification=self.notification(), evidence_ref=" ")
        self.assertEqual(r["state"], "HOLD")

    def event(self, unit, event_id, seq, time):
        return {"unit_id": unit, "event_id": event_id, "sequence": seq,
                "observed_at": time, "event_type": "environmental_change",
                "severity": "INFO", "evidence_ref": "evidence://" + event_id}

    def test_multi_unit_merge_is_deterministic_and_review_only(self):
        events = [self.event("unit-b", "evt-b", 1, "2027-01-01T00:00:02Z"),
                  self.event("unit-a", "evt-a", 1, "2027-01-01T00:00:01Z")]
        r = reconcile_multi_unit_events(events=events, unit_registry_verified=True,
            now=NOW + __import__("datetime").timedelta(seconds=5), max_age_seconds=10)
        self.assertEqual(r["events"][0]["event_id"], "evt-a")
        self.assertFalse(r["coordination_authority"])

    def test_multi_unit_merge_holds_without_verified_registry(self):
        r = reconcile_multi_unit_events(events=[self.event("u", "e", 1, "2027-01-01T00:00:00Z")],
            unit_registry_verified=False, now=NOW, max_age_seconds=10)
        self.assertEqual(r["state"], "HOLD")

    def test_multi_unit_merge_rejects_duplicate_event_ids(self):
        events = [self.event("a", "same", 1, "2027-01-01T00:00:00Z"),
                  self.event("b", "same", 1, "2027-01-01T00:00:00Z")]
        r = reconcile_multi_unit_events(events=events, unit_registry_verified=True,
            now=NOW, max_age_seconds=10)
        self.assertEqual(r["state"], "HOLD")

    def test_multi_unit_merge_rejects_duplicate_sequence_per_unit(self):
        events = [self.event("a", "e1", 1, "2027-01-01T00:00:00Z"),
                  self.event("a", "e2", 1, "2027-01-01T00:00:00Z")]
        r = reconcile_multi_unit_events(events=events, unit_registry_verified=True,
            now=NOW, max_age_seconds=10)
        self.assertEqual(r["state"], "HOLD")

    def test_multi_unit_merge_rejects_case_and_whitespace_aliases(self):
        variants = [
            [self.event("unit-a", "evt-1", 1, "2027-01-01T00:00:00Z"),
             self.event(" UNIT-A ", "evt-2", 1, "2027-01-01T00:00:00Z")],
            [self.event("unit-a", "evt-1", 1, "2027-01-01T00:00:00Z"),
             self.event("unit-b", " EVT-1 ", 1, "2027-01-01T00:00:00Z")],
            [self.event("unit-a", "evt-1", 1, "2027-01-01T00:00:00Z"),
             self.event("unit-b", "EVT-1", 2, "2027-01-01T00:00:00Z")],
        ]
        for events in variants:
            with self.subTest(events=events):
                result = reconcile_multi_unit_events(
                    events=events, unit_registry_verified=True,
                    now=NOW, max_age_seconds=10,
                )
                self.assertEqual(result["state"], "HOLD")
                self.assertIn("duplicate_event_id_or_unit_sequence", result["reasons"])

    def test_multi_unit_merge_rejects_stale_event(self):
        r = reconcile_multi_unit_events(events=[self.event("a", "e", 1, "2026-12-31T23:00:00Z")],
            unit_registry_verified=True, now=NOW, max_age_seconds=10)
        self.assertEqual(r["state"], "HOLD")

    def test_multi_unit_merge_rejects_future_event(self):
        r = reconcile_multi_unit_events(events=[self.event("a", "e", 1, "2027-01-01T00:00:10Z")],
            unit_registry_verified=True, now=NOW, max_age_seconds=10)
        self.assertEqual(r["state"], "HOLD")

    def manifest(self, payload):
        return {"package_id": "pkg-1", "version": "1.1.0",
                "target_hardware_id": "AIH-X1-001",
                "payload_sha256": hashlib.sha256(payload).hexdigest(),
                "rollback_version": "1.0.0",
                "rollback_payload_sha256": "a" * 64,
                "evidence_ref": "release-evidence-1"}

    def test_update_preflight_checks_hash_target_and_version_only(self):
        payload = b"synthetic update bytes"
        r = verify_update_package_preflight(manifest=self.manifest(payload), payload=payload,
            current_version="1.0.0", target_hardware_id="AIH-X1-001")
        self.assertEqual(r["state"], "UPDATE_PACKAGE_INTEGRITY_PREFLIGHT_ONLY")
        self.assertFalse(r["cryptographic_signature_verified"])
        self.assertFalse(r["firmware_install_authority"])

    def test_update_preflight_rejects_hash_mismatch(self):
        payload = b"actual"
        manifest = self.manifest(payload); manifest["payload_sha256"] = "0" * 64
        r = verify_update_package_preflight(manifest=manifest, payload=payload,
            current_version="1.0.0", target_hardware_id="AIH-X1-001")
        self.assertEqual(r["state"], "HOLD")

    def test_update_preflight_rejects_wrong_hardware_target(self):
        payload = b"actual"
        r = verify_update_package_preflight(manifest=self.manifest(payload), payload=payload,
            current_version="1.0.0", target_hardware_id="OTHER")
        self.assertEqual(r["state"], "HOLD")

    def test_update_preflight_rejects_downgrade(self):
        payload = b"actual"
        manifest = self.manifest(payload); manifest["version"] = "0.9.0"
        r = verify_update_package_preflight(manifest=manifest, payload=payload,
            current_version="1.0.0", target_hardware_id="AIH-X1-001")
        self.assertEqual(r["state"], "HOLD")

    def test_update_preflight_requires_rollback_to_current(self):
        payload = b"actual"
        manifest = self.manifest(payload); manifest["rollback_version"] = "0.8.0"
        r = verify_update_package_preflight(manifest=manifest, payload=payload,
            current_version="1.0.0", target_hardware_id="AIH-X1-001")
        self.assertEqual(r["state"], "HOLD")

    def test_rollback_plan_metadata_is_review_only(self):
        r = validate_rollback_plan(current_version="1.1.0", rollback_version="1.0.0",
            last_known_good_version="1.0.0", rollback_payload_sha256="a" * 64,
            recovery_evidence_ref="recovery-evidence", rollback_test_evidence_ref="rollback-test",
            boot_slot_configuration_known=True)
        self.assertEqual(r["state"], "ROLLBACK_PLAN_METADATA_VALID_NOT_EXECUTED")
        self.assertFalse(r["rollback_execution_authority"])

    def test_rollback_plan_rejects_unknown_boot_slot(self):
        r = validate_rollback_plan(current_version="1.1.0", rollback_version="1.0.0",
            last_known_good_version="1.0.0", rollback_payload_sha256="a" * 64,
            recovery_evidence_ref="recovery-evidence", rollback_test_evidence_ref="rollback-test",
            boot_slot_configuration_known=False)
        self.assertEqual(r["state"], "HOLD")

    def test_multi_unit_merge_rejects_sequence_outside_signed_64_bit_range(self):
        result = reconcile_multi_unit_events(
            events=[self.event("unit-a", "event-a", 2**63, "2027-01-01T00:00:00Z")],
            unit_registry_verified=True, now=NOW, max_age_seconds=10,
        )
        self.assertEqual(result["state"], "HOLD")
        self.assertIn("multi_unit_sequence_out_of_range", result["reasons"])
        self.assertFalse(result["coordination_authority"])

    def test_multi_unit_merge_rejects_nonfinite_age_limit(self):
        r = reconcile_multi_unit_events(
            events=[self.event("a", "e", 1, "2027-01-01T00:00:00Z")],
            unit_registry_verified=True, now=NOW, max_age_seconds=float("nan"))
        self.assertEqual(r["state"], "HOLD")

    def test_update_preflight_normalizes_version_component_lengths(self):
        payload = b"actual"
        manifest = self.manifest(payload)
        manifest["rollback_version"] = "1.0"
        r = verify_update_package_preflight(manifest=manifest, payload=payload,
            current_version="1.0.0", target_hardware_id="AIH-X1-001")
        self.assertEqual(r["state"], "UPDATE_PACKAGE_INTEGRITY_PREFLIGHT_ONLY")

    def test_update_preflight_holds_on_unparseable_extreme_version_component(self):
        payload = b"actual"
        manifest = self.manifest(payload)
        manifest["version"] = "9" * 5000 + ".0"
        result = verify_update_package_preflight(
            manifest=manifest, payload=payload, current_version="1.0.0",
            target_hardware_id="AIH-X1-001",
        )
        self.assertEqual(result["state"], "HOLD")
        self.assertIn("version_component_out_of_numeric_range", result["reasons"])

    def test_rollback_plan_holds_on_unparseable_extreme_version_component(self):
        result = validate_rollback_plan(
            current_version="9" * 5000 + ".0", rollback_version="1.0.0",
            last_known_good_version="1.0.0", rollback_payload_sha256="a" * 64,
            recovery_evidence_ref="recovery-evidence",
            rollback_test_evidence_ref="rollback-test",
            boot_slot_configuration_known=True,
        )
        self.assertEqual(result["state"], "HOLD")
        self.assertIn("rollback_version_component_out_of_numeric_range", result["reasons"])

    def test_update_preflight_requires_ascii_version_digits(self):
        payload = b"actual"
        for version in ("1.١.0", "1.0.0\\n"):
            manifest = self.manifest(payload)
            manifest["version"] = version
            result = verify_update_package_preflight(
                manifest=manifest, payload=payload, current_version="1.0.0",
                target_hardware_id="AIH-X1-001",
            )
            self.assertEqual(result["state"], "HOLD")
            self.assertIn("version_format_invalid", result["reasons"])

    def test_update_preflight_rejects_unbounded_version_components(self):
        payload = b"actual"
        for version in ("9" * 5000 + ".1", "2147483648.0"):
            manifest = self.manifest(payload)
            manifest["version"] = version
            result = verify_update_package_preflight(
                manifest=manifest, payload=payload, current_version="1.0.0",
                target_hardware_id="AIH-X1-001")
            self.assertEqual(result["state"], "HOLD")

    def test_rollback_plan_rejects_unbounded_version_components(self):
        result = validate_rollback_plan(
            current_version="9" * 5000 + ".1", rollback_version="1.0.0",
            last_known_good_version="1.0.0", rollback_payload_sha256="a" * 64,
            recovery_evidence_ref="recovery", rollback_test_evidence_ref="test",
            boot_slot_configuration_known=True)
        self.assertEqual(result["state"], "HOLD")

    def test_rollback_plan_rejects_unicode_and_out_of_range_components(self):
        for version in ("1.١.0", "2147483648.0", "99999999999.0"):
            result = validate_rollback_plan(
                current_version="2.0.0", rollback_version=version,
                last_known_good_version=version, rollback_payload_sha256="a" * 64,
                recovery_evidence_ref="recovery", rollback_test_evidence_ref="test",
                boot_slot_configuration_known=True,
            )
            self.assertEqual(result["state"], "HOLD")

    def test_update_preflight_rejects_out_of_range_integer_component(self):
        payload = b"actual"
        manifest = self.manifest(payload)
        manifest["version"] = "2147483648.0"
        result = verify_update_package_preflight(
            manifest=manifest, payload=payload, current_version="1.0.0",
            target_hardware_id="AIH-X1-001",
        )
        self.assertEqual(result["state"], "HOLD")
        self.assertIn("version_component_out_of_numeric_range", result["reasons"])

    def test_rollback_plan_rejects_non_older_target(self):
        r = validate_rollback_plan(current_version="1.1.0", rollback_version="1.2.0",
            last_known_good_version="1.2.0", rollback_payload_sha256="a" * 64,
            recovery_evidence_ref="recovery-evidence", rollback_test_evidence_ref="rollback-test",
            boot_slot_configuration_known=True)
        self.assertEqual(r["state"], "HOLD")


if __name__ == "__main__":
    unittest.main()
