import unittest

from pui89_home.motion_recovery_contracts import (
    compute_differential_drive_kinematics,
    evaluate_charge_start_preconditions,
    evaluate_manual_recovery_policy,
    select_obstacle_avoidance_candidate,
    validate_mechanical_inspection_record,
)


class MotionRecoveryContractTests(unittest.TestCase):
    def test_differential_drive_straight_line(self):
        r = compute_differential_drive_kinematics(linear_velocity_m_s=0.2,
            angular_velocity_rad_s=0, wheel_radius_m=0.05, track_width_m=0.3,
            max_wheel_speed_rad_s=10)
        self.assertEqual(r["left_wheel_rad_s"], 4.0)
        self.assertEqual(r["right_wheel_rad_s"], 4.0)
        self.assertFalse(r["motor_command_authority"])

    def test_differential_drive_turn(self):
        r = compute_differential_drive_kinematics(linear_velocity_m_s=0.2,
            angular_velocity_rad_s=1, wheel_radius_m=0.05, track_width_m=0.3,
            max_wheel_speed_rad_s=10)
        self.assertAlmostEqual(r["left_wheel_rad_s"], 1.0)
        self.assertAlmostEqual(r["right_wheel_rad_s"], 7.0)

    def test_differential_drive_rejects_speed_limit(self):
        r = compute_differential_drive_kinematics(linear_velocity_m_s=1,
            angular_velocity_rad_s=0, wheel_radius_m=0.05, track_width_m=0.3,
            max_wheel_speed_rad_s=10)
        self.assertEqual(r["state"], "HOLD")

    def test_differential_drive_rejects_invalid_geometry(self):
        r = compute_differential_drive_kinematics(linear_velocity_m_s=0,
            angular_velocity_rad_s=0, wheel_radius_m=0, track_width_m=0.3,
            max_wheel_speed_rad_s=10)
        self.assertEqual(r["state"], "HOLD")

    def test_differential_drive_rejects_nan(self):
        r = compute_differential_drive_kinematics(linear_velocity_m_s=float("nan"),
            angular_velocity_rad_s=0, wheel_radius_m=0.05, track_width_m=0.3,
            max_wheel_speed_rad_s=10)
        self.assertEqual(r["state"], "HOLD")

    def test_path_selector_chooses_highest_minimum_clearance(self):
        candidates = [
            {"path_id": "B", "segment_clearances_mm": [30, 25], "collision_free": True, "evidence_ref": "p://b"},
            {"path_id": "A", "segment_clearances_mm": [40, 35], "collision_free": True, "evidence_ref": "p://a"},
        ]
        r = select_obstacle_avoidance_candidate(candidates=candidates,
            required_clearance_mm=20, pose_confidence=0.9, minimum_pose_confidence=0.8,
            map_fresh=True, evidence_ref="map://1")
        self.assertEqual(r["path_id"], "A")
        self.assertFalse(r["motor_command_authority"])

    def test_path_selector_holds_if_no_safe_path(self):
        candidates = [{"path_id": "A", "segment_clearances_mm": [10], "collision_free": True, "evidence_ref": "p://a"}]
        r = select_obstacle_avoidance_candidate(candidates=candidates,
            required_clearance_mm=20, pose_confidence=0.9, minimum_pose_confidence=0.8,
            map_fresh=True, evidence_ref="map://1")
        self.assertEqual(r["state"], "HOLD")

    def test_path_selector_holds_on_stale_map(self):
        candidates = [{"path_id": "A", "segment_clearances_mm": [30], "collision_free": True, "evidence_ref": "p://a"}]
        r = select_obstacle_avoidance_candidate(candidates=candidates,
            required_clearance_mm=20, pose_confidence=0.9, minimum_pose_confidence=0.8,
            map_fresh=False, evidence_ref="map://1")
        self.assertEqual(r["state"], "HOLD")

    def test_path_selector_rejects_bad_candidate_schema(self):
        r = select_obstacle_avoidance_candidate(candidates=[{"path_id": "A"}],
            required_clearance_mm=20, pose_confidence=0.9, minimum_pose_confidence=0.8,
            map_fresh=True, evidence_ref="map://1")
        self.assertEqual(r["state"], "HOLD")

    def test_path_selector_rejects_clearance_nan(self):
        candidates = [{"path_id": "A", "segment_clearances_mm": [float("nan")], "collision_free": True, "evidence_ref": "p://a"}]
        r = select_obstacle_avoidance_candidate(candidates=candidates,
            required_clearance_mm=20, pose_confidence=0.9, minimum_pose_confidence=0.8,
            map_fresh=True, evidence_ref="map://1")
        self.assertEqual(r["state"], "HOLD")

    def test_charge_start_requires_all_preconditions(self):
        r = evaluate_charge_start_preconditions(local_request=True, dock_contact_reported=True,
            bms_ready_reported=True, thermal_ok_reported=True,
            charge_inhibit_clear_reported=True, evidence_ref="charge://1")
        self.assertEqual(r["state"], "CHARGE_PRECONDITIONS_REPORTED_READY_FOR_HARDWARE_REVIEW")
        self.assertFalse(r["charge_enable_authority"])

    def test_charge_start_denies_missing_local_request(self):
        r = evaluate_charge_start_preconditions(local_request=False, dock_contact_reported=True,
            bms_ready_reported=True, thermal_ok_reported=True,
            charge_inhibit_clear_reported=True, evidence_ref="charge://1")
        self.assertEqual(r["state"], "CHARGE_START_DENIED")

    def test_charge_start_holds_unknown_precondition(self):
        r = evaluate_charge_start_preconditions(local_request=True, dock_contact_reported=None,
            bms_ready_reported=True, thermal_ok_reported=True,
            charge_inhibit_clear_reported=True, evidence_ref="charge://1")
        self.assertEqual(r["state"], "HOLD")

    def test_inspection_record_complete_not_certification(self):
        r = validate_mechanical_inspection_record({
            "asset_id": "AIH-X1-001", "inspector_id": "operator-1",
            "observed_at": "2026-12-31T12:00:00Z",
            "findings": [{"item_id": "fastener-1", "status": "PASS", "evidence_ref": "photo://1"}],
        })
        self.assertEqual(r["state"], "INSPECTION_RECORDED_NOT_STRUCTURAL_CERTIFICATION")
        self.assertFalse(r["structural_integrity_verified"])

    def test_inspection_defect_is_reported(self):
        r = validate_mechanical_inspection_record({
            "asset_id": "AIH-X1-001", "inspector_id": "operator-1",
            "observed_at": "2026-12-31T12:00:00Z",
            "findings": [{"item_id": "fastener-1", "status": "DEFECT", "evidence_ref": "photo://1"}],
        })
        self.assertEqual(r["state"], "MECHANICAL_DEFECT_REPORTED")

    def test_inspection_unknown_is_not_pass(self):
        r = validate_mechanical_inspection_record({
            "asset_id": "AIH-X1-001", "inspector_id": "operator-1",
            "observed_at": "2026-12-31T12:00:00Z",
            "findings": [{"item_id": "fastener-1", "status": "UNKNOWN", "evidence_ref": "photo://1"}],
        })
        self.assertEqual(r["state"], "INSPECTION_RECORDED_WITH_UNKNOWN_FINDINGS")

    def test_inspection_requires_evidence(self):
        r = validate_mechanical_inspection_record({
            "asset_id": "AIH-X1-001", "inspector_id": "operator-1",
            "observed_at": "2026-12-31T12:00:00Z",
            "findings": [{"item_id": "fastener-1", "status": "PASS", "evidence_ref": " "}],
        })
        self.assertEqual(r["state"], "HOLD")

    def test_inspection_rejects_duplicate_items(self):
        f = {"item_id": "fastener-1", "status": "PASS", "evidence_ref": "photo://1"}
        r = validate_mechanical_inspection_record({"asset_id": "A", "inspector_id": "I",
            "observed_at": "2026-12-31T12:00:00Z", "findings": [f, f]})
        self.assertEqual(r["state"], "HOLD")

    def test_manual_recovery_review_only(self):
        r = evaluate_manual_recovery_policy(local_operator_present=True,
            drive_isolation_feedback_ok=True, brake_safe_for_manual_recovery=True,
            load_secured=True, area_clear=True, evidence_ref="recovery://1")
        self.assertEqual(r["state"], "MANUAL_RECOVERY_REVIEW_READY_NOT_TRANSPORT_AUTHORIZED")
        self.assertFalse(r["physical_recovery_authority"])

    def test_manual_recovery_denies_unsafe_brake_state(self):
        r = evaluate_manual_recovery_policy(local_operator_present=True,
            drive_isolation_feedback_ok=True, brake_safe_for_manual_recovery=False,
            load_secured=True, area_clear=True, evidence_ref="recovery://1")
        self.assertEqual(r["state"], "MANUAL_RECOVERY_DENIED")

    def test_manual_recovery_holds_unknown_isolation(self):
        r = evaluate_manual_recovery_policy(local_operator_present=True,
            drive_isolation_feedback_ok=None, brake_safe_for_manual_recovery=True,
            load_secured=True, area_clear=True, evidence_ref="recovery://1")
        self.assertEqual(r["state"], "HOLD")

    def test_path_selector_rejects_collision_flag_false(self):
        candidates = [{"path_id": "A", "segment_clearances_mm": [30], "collision_free": False, "evidence_ref": "p://a"}]
        r = select_obstacle_avoidance_candidate(candidates=candidates,
            required_clearance_mm=20, pose_confidence=0.9, minimum_pose_confidence=0.8,
            map_fresh=True, evidence_ref="map://1")
        self.assertEqual(r["state"], "HOLD")

    def test_path_selector_rejects_invalid_pose_confidence(self):
        r = select_obstacle_avoidance_candidate(candidates=[],
            required_clearance_mm=20, pose_confidence=1.1, minimum_pose_confidence=0.8,
            map_fresh=True, evidence_ref="map://1")
        self.assertEqual(r["state"], "HOLD")

    def test_inspection_rejects_unhashable_status(self):
        r = validate_mechanical_inspection_record({"asset_id": "A", "inspector_id": "I",
            "observed_at": "2026-12-31T12:00:00Z",
            "findings": [{"item_id": "x", "status": [], "evidence_ref": "photo://1"}]})
        self.assertEqual(r["state"], "HOLD")

    def test_manual_recovery_requires_evidence(self):
        r = evaluate_manual_recovery_policy(local_operator_present=True,
            drive_isolation_feedback_ok=True, brake_safe_for_manual_recovery=True,
            load_secured=True, area_clear=True, evidence_ref=" ")
        self.assertEqual(r["state"], "HOLD")


    def test_finite_inputs_with_overflowing_derived_speed_hold(self):
        result = compute_differential_drive_kinematics(
            linear_velocity_m_s=1.7e308, angular_velocity_rad_s=0.0,
            wheel_radius_m=1e-308, track_width_m=0.3, max_wheel_speed_rad_s=10.0,
        )
        self.assertEqual(result["state"], "HOLD")

if __name__ == "__main__":
    unittest.main()
