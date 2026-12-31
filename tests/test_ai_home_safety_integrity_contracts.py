import unittest

from pui89_home.safety_integrity_contracts import (
    evaluate_emc_resilience_telemetry,
    evaluate_estop_feedback,
    evaluate_motor_restart_interlock,
    evaluate_secure_boot_attestation,
    validate_cable_route_evidence,
)


class SafetyIntegrityContractsTests(unittest.TestCase):
    def test_estop_dual_channel_consistent_is_review_only(self):
        r = evaluate_estop_feedback(estop_channel_a_healthy=True,
            estop_channel_b_healthy=True, estop_actuator_released=True,
            feedback_timestamp_valid=True, feedback_evidence_ref="synthetic-estop-1")
        self.assertEqual(r["state"], "E_STOP_FEEDBACK_CONSISTENT_FOR_REVIEW")
        self.assertFalse(r["hardware_actuation_authority"])
        self.assertFalse(r["physical_verification"])

    def test_estop_channel_disagreement_latches_fault(self):
        r = evaluate_estop_feedback(estop_channel_a_healthy=True,
            estop_channel_b_healthy=False, estop_actuator_released=True,
            feedback_timestamp_valid=True, feedback_evidence_ref="e")
        self.assertEqual(r["state"], "E_STOP_FEEDBACK_FAULT_LATCH_REQUIRED")

    def test_estop_unknown_feedback_holds(self):
        r = evaluate_estop_feedback(estop_channel_a_healthy=None,
            estop_channel_b_healthy=True, estop_actuator_released=True,
            feedback_timestamp_valid=True, feedback_evidence_ref="e")
        self.assertEqual(r["state"], "HOLD")

    def test_restart_requires_local_reset_before_separate_start(self):
        r = evaluate_motor_restart_interlock(estop_feedback_healthy=True,
            drive_inhibit_feedback_asserted=True, brake_feedback_safe=True,
            fault_latched=True, local_reset_edge=False, separate_start_edge=False,
            all_safety_inputs_valid=True, power_recovery_seen=False, evidence_ref="e")
        self.assertEqual(r["state"], "LOCAL_RESET_REQUIRED")

    def test_restart_reset_does_not_start_motion(self):
        r = evaluate_motor_restart_interlock(estop_feedback_healthy=True,
            drive_inhibit_feedback_asserted=True, brake_feedback_safe=True,
            fault_latched=True, local_reset_edge=True, separate_start_edge=False,
            all_safety_inputs_valid=True, power_recovery_seen=False, evidence_ref="e")
        self.assertEqual(r["state"], "RESET_ACCEPTANCE_REQUIRES_HARDWARE_REVIEW")
        self.assertFalse(r["hardware_actuation_authority"])

    def test_restart_rejects_simultaneous_reset_and_start(self):
        r = evaluate_motor_restart_interlock(estop_feedback_healthy=True,
            drive_inhibit_feedback_asserted=True, brake_feedback_safe=True,
            fault_latched=True, local_reset_edge=True, separate_start_edge=True,
            all_safety_inputs_valid=True, power_recovery_seen=False, evidence_ref="e")
        self.assertEqual(r["state"], "HOLD")

    def test_restart_latches_after_power_recovery(self):
        r = evaluate_motor_restart_interlock(estop_feedback_healthy=True,
            drive_inhibit_feedback_asserted=True, brake_feedback_safe=True,
            fault_latched=False, local_reset_edge=False, separate_start_edge=False,
            all_safety_inputs_valid=True, power_recovery_seen=True, evidence_ref="e")
        self.assertEqual(r["state"], "RESTART_LATCHED_AFTER_POWER_RECOVERY")

    def test_cable_route_metrics_meet_declared_limits(self):
        segment = {"segment_id": "s1", "bend_radius_mm": 30.0,
            "edge_clearance_mm": 5.0, "strain_relief_at_start": True,
            "strain_relief_at_end": True, "abrasion_protection": True,
            "service_loop_mm": 20.0}
        r = validate_cable_route_evidence(route_id="harness-1", segments=[segment],
            min_bend_radius_mm=25, min_edge_clearance_mm=4,
            min_service_loop_mm=15, evidence_ref="route-evidence")
        self.assertEqual(r["state"], "ROUTE_EVIDENCE_MEETS_DECLARED_LIMITS_FOR_REVIEW")

    def test_cable_route_fails_bend_and_edge_clearance(self):
        segment = {"segment_id": "s1", "bend_radius_mm": 10.0,
            "edge_clearance_mm": 1.0, "strain_relief_at_start": True,
            "strain_relief_at_end": False, "abrasion_protection": False,
            "service_loop_mm": 20.0}
        r = validate_cable_route_evidence(route_id="harness-1", segments=[segment],
            min_bend_radius_mm=25, min_edge_clearance_mm=4,
            min_service_loop_mm=15, evidence_ref="route-evidence")
        self.assertEqual(r["state"], "ROUTE_EVIDENCE_REJECTED")
        self.assertEqual(len(r["failed_checks"]), 4)

    def test_cable_route_rejects_unknown_protection_state(self):
        segment = {"segment_id": "s1", "bend_radius_mm": 30.0,
            "edge_clearance_mm": 5.0, "strain_relief_at_start": None,
            "strain_relief_at_end": True, "abrasion_protection": True,
            "service_loop_mm": 20.0}
        r = validate_cable_route_evidence(route_id="harness-1", segments=[segment],
            min_bend_radius_mm=25, min_edge_clearance_mm=4,
            min_service_loop_mm=15, evidence_ref="route-evidence")
        self.assertEqual(r["state"], "HOLD")

    def test_cable_route_rejects_normalized_duplicate_segment_ids(self):
        base = {"segment_id": "Segment-A", "bend_radius_mm": 30.0,
            "edge_clearance_mm": 5.0, "strain_relief_at_start": True,
            "strain_relief_at_end": True, "abrasion_protection": True,
            "service_loop_mm": 20.0}
        alias = dict(base, segment_id=" segment-a ")
        result = validate_cable_route_evidence(
            route_id="harness-1", segments=[base, alias],
            min_bend_radius_mm=25, min_edge_clearance_mm=4,
            min_service_loop_mm=15, evidence_ref="route-evidence",
        )
        self.assertEqual(result["state"], "HOLD")
        self.assertIn("route_segment_id_missing_or_duplicate", result["reasons"])

    def test_emc_rejects_counter_values_above_signed_64_bit_range(self):
        keys = ("watchdog_reset_count", "controller_reset_count",
                "communication_crc_error_count", "sensor_dropout_count",
                "safety_input_disagreement_count")
        baseline = {key: 0 for key in keys}
        observed = dict(baseline, controller_reset_count=2**63)
        result = evaluate_emc_resilience_telemetry(
            baseline=baseline, observed=observed, evidence_ref="emc-log",
        )
        self.assertEqual(result["state"], "HOLD")
        self.assertIn("observed_counter_invalid:controller_reset_count", result["reasons"])

    def test_secure_boot_requires_all_platform_gates(self):
        r = evaluate_secure_boot_attestation(secure_boot_enabled=True,
            signature_chain_verified=True, measured_boot_verified=True,
            rollback_protection_enabled=True, hardware_root_of_trust_identified=True,
            boot_measurement_sha256="a"*64, firmware_version="1.0.0",
            target_hardware_id="AIH-X1-001", evidence_ref="attestation-evidence")
        self.assertEqual(r["state"], "ATTESTATION_CLAIMS_READY_FOR_INDEPENDENT_PLATFORM_REVIEW")
        self.assertFalse(r["cryptographic_signature_verified_by_this_module"])

    def test_secure_boot_rejects_missing_root_of_trust(self):
        r = evaluate_secure_boot_attestation(secure_boot_enabled=True,
            signature_chain_verified=True, measured_boot_verified=True,
            rollback_protection_enabled=True, hardware_root_of_trust_identified=False,
            boot_measurement_sha256="a"*64, firmware_version="1.0.0",
            target_hardware_id="AIH-X1-001", evidence_ref="e")
        self.assertEqual(r["state"], "BOOT_INTEGRITY_NOT_ESTABLISHED")

    def test_secure_boot_rejects_malformed_digest(self):
        r = evaluate_secure_boot_attestation(secure_boot_enabled=True,
            signature_chain_verified=True, measured_boot_verified=True,
            rollback_protection_enabled=True, hardware_root_of_trust_identified=True,
            boot_measurement_sha256="not-a-hash", firmware_version="1.0.0",
            target_hardware_id="AIH-X1-001", evidence_ref="e")
        self.assertEqual(r["state"], "HOLD")

    def test_emc_counter_increase_detects_symptoms(self):
        keys = ("watchdog_reset_count", "controller_reset_count",
                "communication_crc_error_count", "sensor_dropout_count",
                "safety_input_disagreement_count")
        baseline = {key: 0 for key in keys}
        observed = dict(baseline, communication_crc_error_count=2)
        r = evaluate_emc_resilience_telemetry(baseline=baseline, observed=observed,
            evidence_ref="emc-log")
        self.assertEqual(r["state"], "INTERFERENCE_SYMPTOMS_DETECTED")
        self.assertEqual(r["counter_deltas"]["communication_crc_error_count"], 2)

    def test_emc_clean_window_is_not_an_emc_pass(self):
        keys = ("watchdog_reset_count", "controller_reset_count",
                "communication_crc_error_count", "sensor_dropout_count",
                "safety_input_disagreement_count")
        counts = {key: 0 for key in keys}
        r = evaluate_emc_resilience_telemetry(baseline=counts, observed=counts,
            evidence_ref="emc-log")
        self.assertEqual(r["state"], "NO_COUNTER_ANOMALY_IN_SUPPLIED_WINDOW")
        self.assertFalse(r["physical_verification"])

    def test_emc_rejects_counter_reset(self):
        keys = ("watchdog_reset_count", "controller_reset_count",
                "communication_crc_error_count", "sensor_dropout_count",
                "safety_input_disagreement_count")
        baseline = {key: 3 for key in keys}
        observed = dict(baseline, controller_reset_count=0)
        r = evaluate_emc_resilience_telemetry(baseline=baseline, observed=observed,
            evidence_ref="emc-log")
        self.assertEqual(r["state"], "HOLD")


if __name__ == "__main__":
    unittest.main()
