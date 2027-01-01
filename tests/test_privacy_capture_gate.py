"""Adversarial tests for AI HOME camera privacy software gate.

No test here proves physical shutter occlusion, electrical isolation or absence
of camera frames. Hardware verification remains a separate required gate.
"""
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from pui89_home.privacy_capture_gate import (
    CameraPrivacyBinding,
    assess_camera_capture_eligibility,
    validate_camera_privacy_bindings,
)


BINDINGS = (
    CameraPrivacyBinding("CAM-01", "SHUT-01", "INHIBIT-01"),
    CameraPrivacyBinding("CAM-02", "SHUT-02", "INHIBIT-02"),
)


class CameraPrivacyCaptureGateTests(unittest.TestCase):
    def assess(self, **overrides):
        values = dict(
            camera_id="CAM-01",
            shutter_state="OPEN",
            hardware_inhibit_active=False,
            bindings=BINDINGS,
        )
        values.update(overrides)
        return assess_camera_capture_eligibility(**values)

    def test_open_and_inhibit_inactive_is_software_eligible_only(self):
        result = self.assess()
        self.assertEqual(result.status, "SOFTWARE_ELIGIBLE_ONLY")
        self.assertTrue(result.software_capture_eligible)
        self.assertFalse(result.hardware_safety_verified)

    def test_closed_shutter_disables_capture(self):
        result = self.assess(shutter_state="CLOSED")
        self.assertEqual(result.status, "HOLD_CAPTURE_DISABLED")
        self.assertIn("shutter_closed", result.reasons)

    def test_unknown_shutter_disables_capture(self):
        result = self.assess(shutter_state="UNKNOWN")
        self.assertIn("shutter_unknown", result.reasons)

    def test_faulted_shutter_disables_capture(self):
        result = self.assess(shutter_state="FAULT")
        self.assertIn("shutter_fault", result.reasons)

    def test_active_hardware_inhibit_disables_capture(self):
        result = self.assess(hardware_inhibit_active=True)
        self.assertIn("hardware_inhibit_active", result.reasons)

    def test_missing_or_invalid_hardware_inhibit_fails_closed(self):
        for value in (None, 0, "false"):
            with self.subTest(value=value):
                result = self.assess(hardware_inhibit_active=value)
                self.assertIn("hardware_inhibit_state_invalid", result.reasons)

    def test_invalid_shutter_state_fails_closed(self):
        result = self.assess(shutter_state="OPEN_WITH_OVERRIDE")
        self.assertIn("shutter_state_invalid", result.reasons)

    def test_unknown_camera_fails_closed(self):
        result = self.assess(camera_id="CAM-UNKNOWN")
        self.assertIn("camera_binding_missing", result.reasons)

    def test_empty_camera_id_fails_closed(self):
        result = self.assess(camera_id=" ")
        self.assertIn("camera_id_missing", result.reasons)

    def test_duplicate_camera_mapping_fails_closed(self):
        duplicate = BINDINGS + (
            CameraPrivacyBinding("CAM-01", "SHUT-03", "INHIBIT-03"),
        )
        self.assertIn("camera_id_not_unique", validate_camera_privacy_bindings(duplicate))
        self.assertEqual(
            self.assess(bindings=duplicate).status,
            "HOLD_CAPTURE_DISABLED",
        )

    def test_duplicate_shutter_mapping_fails_closed(self):
        duplicate = BINDINGS + (
            CameraPrivacyBinding("CAM-03", "SHUT-01", "INHIBIT-03"),
        )
        self.assertIn("shutter_id_not_unique", validate_camera_privacy_bindings(duplicate))

    def test_duplicate_inhibit_mapping_fails_closed(self):
        duplicate = BINDINGS + (
            CameraPrivacyBinding("CAM-03", "SHUT-03", "INHIBIT-01"),
        )
        self.assertIn("capture_inhibit_id_not_unique", validate_camera_privacy_bindings(duplicate))

    def test_empty_binding_register_fails_closed(self):
        self.assertIn("bindings_empty", validate_camera_privacy_bindings(()))

    def test_malformed_binding_fails_closed(self):
        reasons = validate_camera_privacy_bindings((object(),))
        self.assertIn("binding_0_invalid_type", reasons)

    def test_missing_binding_fields_fail_closed(self):
        reasons = validate_camera_privacy_bindings((
            CameraPrivacyBinding("CAM-01", "", "INHIBIT-01"),
        ))
        self.assertIn("binding_0_shutter_id_missing", reasons)

    def test_capture_eligibility_never_claims_hardware_safety(self):
        result = self.assess()
        self.assertFalse(result.hardware_safety_verified)

    def test_generator_bindings_are_materialized_once(self):
        result = self.assess(bindings=(row for row in BINDINGS))
        self.assertEqual(result.status, "SOFTWARE_ELIGIBLE_ONLY")

    def test_invalid_binding_container_fails_closed_without_exception(self):
        result = self.assess(bindings=None)
        self.assertEqual(result.status, "HOLD_CAPTURE_DISABLED")
        self.assertIn("bindings_invalid", result.reasons)


if __name__ == "__main__":
    unittest.main()
