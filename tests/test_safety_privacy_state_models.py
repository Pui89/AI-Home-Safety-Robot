"""Synthetic contract tests for software-only safety and privacy state models."""
import unittest

from pui89_home.camera_privacy_interlock import (CameraPrivacyInputs, evaluate_camera_privacy, validate_camera_privacy_inventory)
from pui89_home.safety_state_model import SafetyInputs, evaluate_safety_inputs, arbitrate_safety_command


def healthy_safety_inputs(**overrides):
    values = dict(
        estop_released=True, motor_inhibit_feedback_ok=True,
        watchdog_heartbeat_ok=True, brake_feedback_ok=True,
        cliff_clear=True, bumper_clear=True, tilt_safe=True,
        wheel_motion_consistent=True, localization_confident=True,
        sensors_fresh=True, service_cover_closed=True,
    )
    values.update(overrides)
    return SafetyInputs(**values)


def open_camera_inputs(**overrides):
    values = dict(
        camera_id="CAM-001", shutter_state="OPEN",
        hardware_capture_inhibit_asserted=False, startup_complete=True,
        sensor_state="HEALTHY", owner_capture_permission=True,
        remote_open_command=False,
    )
    values.update(overrides)
    return CameraPrivacyInputs(**values)


class SafetyStateModelTests(unittest.TestCase):
    def test_no_manual_reset_means_restart_remains_latched(self):
        result = evaluate_safety_inputs(healthy_safety_inputs())
        self.assertEqual(result.state, "PRECHECK_VALID_RESET_REQUIRED")
        self.assertFalse(result.motor_enable_command)
        self.assertFalse(result.execution_authority)

    def test_manual_reset_only_reaches_precheck_not_motor_enable(self):
        result = evaluate_safety_inputs(healthy_safety_inputs(), manual_reset_confirmed=True)
        self.assertEqual(result.state, "PRECHECK_READY_FOR_INDEPENDENT_HARDWARE_REVIEW")
        self.assertFalse(result.motor_enable_command)
        self.assertFalse(result.execution_authority)

    def test_prior_fault_requires_manual_reset(self):
        result = evaluate_safety_inputs(healthy_safety_inputs(), prior_fault_latched=True)
        self.assertEqual(result.state, "RESTART_LATCHED")

    def test_invalid_reset_and_latch_flags_fail_closed(self):
        for kwargs in (
            {"manual_reset_confirmed": 1},
            {"manual_reset_confirmed": "yes"},
            {"prior_fault_latched": None},
        ):
            with self.subTest(kwargs=kwargs):
                result = evaluate_safety_inputs(healthy_safety_inputs(), **kwargs)
                self.assertEqual(result.state, "HOLD")
                self.assertFalse(result.motor_enable_command)
                self.assertFalse(result.execution_authority)

    def test_estop_has_priority(self):
        result = evaluate_safety_inputs(healthy_safety_inputs(estop_released=False), manual_reset_confirmed=True)
        self.assertEqual(result.state, "E_STOP_ACTIVE")
        self.assertIn("physical_estop_not_released", result.reasons)

    def test_hardware_health_fault_latches(self):
        result = evaluate_safety_inputs(healthy_safety_inputs(watchdog_heartbeat_ok=False), manual_reset_confirmed=True)
        self.assertEqual(result.state, "FAULT_LATCHED")
        self.assertIn("watchdog_heartbeat_lost", result.reasons)

    def test_each_mobility_hazard_requires_safe_stop(self):
        for field in ("cliff_clear", "bumper_clear", "tilt_safe", "wheel_motion_consistent", "localization_confident"):
            with self.subTest(field=field):
                result = evaluate_safety_inputs(healthy_safety_inputs(**{field: False}), manual_reset_confirmed=True)
                self.assertEqual(result.state, "SAFE_STOP_REQUIRED")
                self.assertFalse(result.motor_enable_command)

    def test_stale_sensors_and_open_service_cover_hold(self):
        result = evaluate_safety_inputs(healthy_safety_inputs(sensors_fresh=False, service_cover_closed=False), manual_reset_confirmed=True)
        self.assertEqual(result.state, "SAFE_STOP_REQUIRED")
        self.assertIn("safety_sensor_stale_or_invalid", result.reasons)
        self.assertIn("service_cover_open", result.reasons)

    def test_unknown_input_fails_closed(self):
        result = evaluate_safety_inputs(healthy_safety_inputs(cliff_clear=None), manual_reset_confirmed=True)
        self.assertEqual(result.state, "HOLD")
        self.assertFalse(result.motor_enable_command)

    def test_each_safety_input_false_or_unknown_denies_execution(self):
        fields = (
            "motor_inhibit_feedback_ok", "watchdog_heartbeat_ok", "brake_feedback_ok",
            "cliff_clear", "bumper_clear", "tilt_safe", "wheel_motion_consistent",
            "localization_confident", "sensors_fresh", "service_cover_closed",
        )
        for field in fields:
            for value in (False, None):
                with self.subTest(field=field, value=value):
                    result = evaluate_safety_inputs(
                        healthy_safety_inputs(**{field: value}), manual_reset_confirmed=True
                    )
                    self.assertFalse(result.motor_enable_command)
                    self.assertFalse(result.execution_authority)
                    self.assertNotEqual(result.state, "PRECHECK_READY_FOR_INDEPENDENT_HARDWARE_REVIEW")

    def test_all_assessments_have_no_execution_authority(self):
        for result in (
            evaluate_safety_inputs(healthy_safety_inputs()),
            evaluate_safety_inputs(healthy_safety_inputs(estop_released=False)),
            evaluate_safety_inputs(healthy_safety_inputs(watchdog_heartbeat_ok=False)),
        ):
            self.assertFalse(result.motor_enable_command)
            self.assertFalse(result.execution_authority)


class CameraPrivacyInterlockTests(unittest.TestCase):
    def test_nominal_software_precheck_never_authorizes_capture_or_frame_path(self):
        result = evaluate_camera_privacy(open_camera_inputs())
        self.assertFalse(result.capture_allowed)
        self.assertFalse(result.frame_path_allowed)
        self.assertEqual(result.state, "POLICY_PRECHECK_COMPLETE_HARDWARE_VERIFICATION_REQUIRED")
        self.assertEqual(result.camera_id, "CAM-001")

    def test_closed_unknown_or_fault_shutter_blocks_capture(self):
        for state in ("CLOSED", "UNKNOWN", "FAULT"):
            with self.subTest(state=state):
                result = evaluate_camera_privacy(open_camera_inputs(shutter_state=state))
                self.assertFalse(result.capture_allowed)
                self.assertFalse(result.frame_path_allowed)

    def test_hardware_inhibit_blocks_even_when_shutter_reports_open(self):
        result = evaluate_camera_privacy(open_camera_inputs(hardware_capture_inhibit_asserted=True))
        self.assertFalse(result.capture_allowed)
        self.assertIn("hardware_capture_inhibit_asserted", result.reasons)

    def test_unknown_hardware_inhibit_fails_closed(self):
        result = evaluate_camera_privacy(open_camera_inputs(hardware_capture_inhibit_asserted=None))
        self.assertFalse(result.capture_allowed)
        self.assertEqual(result.state, "HOLD")

    def test_startup_and_owner_permission_are_mandatory(self):
        for overrides in ({"startup_complete": False}, {"owner_capture_permission": False}):
            with self.subTest(overrides=overrides):
                result = evaluate_camera_privacy(open_camera_inputs(**overrides))
                self.assertFalse(result.capture_allowed)

    def test_remote_open_command_is_rejected(self):
        result = evaluate_camera_privacy(open_camera_inputs(remote_open_command=True))
        self.assertEqual(result.state, "REMOTE_COMMAND_REJECTED")
        self.assertFalse(result.capture_allowed)

    def test_invalid_remote_command_state_fails_closed(self):
        for value in (None, 0, "false"):
            with self.subTest(value=value):
                result = evaluate_camera_privacy(open_camera_inputs(remote_open_command=value))
                self.assertEqual(result.state, "HOLD")
                self.assertFalse(result.capture_allowed)

    def test_invalid_shutter_and_sensor_types_fail_closed(self):
        for overrides in ({"shutter_state": None}, {"sensor_state": None}, {"sensor_state": True}):
            with self.subTest(overrides=overrides):
                result = evaluate_camera_privacy(open_camera_inputs(**overrides))
                self.assertEqual(result.state, "HOLD")
                self.assertFalse(result.capture_allowed)

    def test_missing_camera_id_fails_closed(self):
        result = evaluate_camera_privacy(open_camera_inputs(camera_id=" "))
        self.assertFalse(result.capture_allowed)
        self.assertEqual(result.camera_id, "UNKNOWN")

    def test_inventory_requires_unique_one_to_one_camera_shutter_inhibit_ids(self):
        valid = [
            {"camera_id": "CAM-001", "shutter_id": "SHUT-001", "inhibit_id": "INH-001"},
            {"camera_id": "CAM-002", "shutter_id": "SHUT-002", "inhibit_id": "INH-002"},
        ]
        result = validate_camera_privacy_inventory(valid)
        self.assertEqual(result["state"], "INVENTORY_CONTRACT_COMPLETE")
        self.assertEqual(result["camera_count"], 2)
        self.assertFalse(result["hardware_verified"])

    def test_inventory_rejects_case_and_whitespace_identity_aliases(self):
        valid = [
            {"camera_id": "CAM-001", "shutter_id": "SHUT-001", "inhibit_id": "INH-001"},
            {"camera_id": "CAM-002", "shutter_id": "SHUT-002", "inhibit_id": "INH-002"},
        ]
        for field in ("camera_id", "shutter_id", "inhibit_id"):
            with self.subTest(field=field):
                alias = dict(valid[1])
                alias[field] = " " + valid[0][field].lower() + " "
                result = validate_camera_privacy_inventory([valid[0], alias])
                self.assertEqual(result["state"], "HOLD")
                self.assertEqual(result["reason"], "duplicate_" + field)

    def test_missing_or_duplicate_camera_privacy_inventory_fails_closed(self):
        self.assertEqual(validate_camera_privacy_inventory([])["state"], "HOLD")
        duplicate = [
            {"camera_id": "CAM-001", "shutter_id": "SHUT-001", "inhibit_id": "INH-001"},
            {"camera_id": "CAM-002", "shutter_id": "SHUT-001", "inhibit_id": "INH-002"},
        ]
        self.assertEqual(validate_camera_privacy_inventory(duplicate)["reason"], "duplicate_shutter_id")

    def test_each_camera_is_evaluated_independently(self):
        first = evaluate_camera_privacy(open_camera_inputs(camera_id="CAM-001"))
        second = evaluate_camera_privacy(open_camera_inputs(camera_id="CAM-002", shutter_state="CLOSED"))
        self.assertFalse(first.capture_allowed)
        self.assertFalse(first.frame_path_allowed)
        self.assertFalse(second.capture_allowed)
        self.assertFalse(second.frame_path_allowed)
        self.assertNotEqual(first.camera_id, second.camera_id)

    def test_inventory_rejects_non_mapping_record(self):
        result = validate_camera_privacy_inventory([None])
        self.assertEqual(result["state"], "HOLD")
        self.assertEqual(result["reason"], "invalid_inventory_record")

    def test_inventory_rejects_missing_or_non_string_identifiers(self):
        for record in (
            {"camera_id": "CAM-001", "shutter_id": "SHUT-001"},
            {"camera_id": "CAM-001", "shutter_id": "SHUT-001", "inhibit_id": 7},
        ):
            with self.subTest(record=record):
                result = validate_camera_privacy_inventory([record])
                self.assertEqual(result["state"], "HOLD")
                self.assertEqual(result["reason"], "camera_shutter_inhibit_id_missing")

    def test_inventory_rejects_duplicate_hardware_inhibit_identifier(self):
        records = [
            {"camera_id": "CAM-001", "shutter_id": "SHUT-001", "inhibit_id": "INH-001"},
            {"camera_id": "CAM-002", "shutter_id": "SHUT-002", "inhibit_id": "INH-001"},
        ]
        result = validate_camera_privacy_inventory(records)
        self.assertEqual(result["state"], "HOLD")
        self.assertEqual(result["reason"], "duplicate_inhibit_id")

    def test_positive_camera_result_remains_denied_pending_hardware_verification(self):
        result = evaluate_camera_privacy(open_camera_inputs())
        self.assertEqual(result.state, "POLICY_PRECHECK_COMPLETE_HARDWARE_VERIFICATION_REQUIRED")
        self.assertFalse(result.capture_allowed)
        self.assertFalse(result.frame_path_allowed)
        self.assertIn("independent_hardware_inhibit_and_frame_path_not_verified", result.reasons)

    def test_all_camera_precheck_results_keep_capture_and_frame_path_denied(self):
        cases = (
            open_camera_inputs(),
            open_camera_inputs(shutter_state="CLOSED"),
            open_camera_inputs(shutter_state="UNKNOWN"),
            open_camera_inputs(shutter_state="FAULT"),
            open_camera_inputs(hardware_capture_inhibit_asserted=True),
            open_camera_inputs(hardware_capture_inhibit_asserted=None),
            open_camera_inputs(owner_capture_permission=False),
            open_camera_inputs(startup_complete=False),
            open_camera_inputs(remote_open_command=True),
        )
        for result in (evaluate_camera_privacy(item) for item in cases):
            self.assertFalse(result.capture_allowed)
            self.assertFalse(result.frame_path_allowed)


    def test_safety_command_arbitration_priority_and_no_authority(self):
        base = dict(estop_released=True, watchdog_heartbeat_ok=True,
                    motor_inhibit_feedback_ok=True, brake_feedback_ok=True,
                    protective_stop=False, safety_inputs_valid=True,
                    motion_request_present=True)
        cases = [
            ({"estop_released": False, "watchdog_heartbeat_ok": False},
             "E_STOP_PRIORITY", 1),
            ({"watchdog_heartbeat_ok": False}, "HARDWARE_FAULT_PRIORITY", 2),
            ({"protective_stop": True}, "PROTECTIVE_STOP_PRIORITY", 3),
            ({"safety_inputs_valid": False}, "SAFETY_INPUTS_INVALID", 4),
            ({"motion_request_present": False}, "NO_MOTION_REQUEST", 5),
            ({}, "MOTION_REQUEST_HELD_FOR_HARDWARE_REVIEW", 6),
        ]
        for changes, state, priority in cases:
            with self.subTest(changes=changes):
                result = arbitrate_safety_command(**(base | changes))
                self.assertEqual(result["state"], state)
                self.assertEqual(result["priority"], priority)
                self.assertFalse(result["motion_permitted"])
                self.assertFalse(result["hardware_override_verified"])

    def test_safety_command_arbitration_unknown_fails_closed(self):
        result = arbitrate_safety_command(
            estop_released=True, watchdog_heartbeat_ok=None,
            motor_inhibit_feedback_ok=True, brake_feedback_ok=True,
            protective_stop=False, safety_inputs_valid=True,
            motion_request_present=True)
        self.assertEqual(result["state"], "HOLD")
        self.assertIn("unknown_or_invalid:watchdog_heartbeat_ok", result["reasons"])
        self.assertFalse(result["motion_permitted"])


if __name__ == "__main__":
    unittest.main(verbosity=2)
