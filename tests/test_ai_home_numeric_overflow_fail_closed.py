"""Regression coverage for oversized numeric inputs across AI HOME validators."""
import unittest
from datetime import datetime, timezone

from pui89_home.calibration_status import compare_calibration_sample
from pui89_home.communication_update_contracts import reconcile_multi_unit_events
from pui89_home.motion_recovery_contracts import compute_differential_drive_kinematics
from pui89_home.power_telemetry_guard import PowerLimits, PowerReadings, evaluate_power_telemetry
from pui89_home.safety_integrity_contracts import validate_cable_route_evidence
from pui89_home.sensor_obstruction import evaluate_sensor_obstruction
from pui89_home.zone_configuration import validate_zone_configuration
from pui89_home.vibration_features import VibrationInputError
from tools.ai_home_vibration_signal import VibrationInputError as SignalInputError, time_domain_features
from tools.drive_interface_contract import classify_gap
from cad.ai_home_v0_3_component_input.component_provenance_gate import _finite_number


HUGE = 10 ** 10000


class NumericOverflowFailClosedTests(unittest.TestCase):
    def test_multi_unit_age_limit_huge_integer_holds(self):
        result = reconcile_multi_unit_events(
            events=[], unit_registry_verified=True,
            now=datetime(2027, 1, 1, tzinfo=timezone.utc),
            max_age_seconds=HUGE,
        )
        self.assertEqual(result["state"], "HOLD")

    def test_cable_route_huge_acceptance_limit_holds(self):
        result = validate_cable_route_evidence(
            route_id="R-1", segments=[],
            min_bend_radius_mm=HUGE,
            min_edge_clearance_mm=1,
            min_service_loop_mm=1,
            evidence_ref="synthetic://route",
        )
        self.assertEqual(result["state"], "HOLD")

    def test_calibration_huge_measurement_holds(self):
        result = compare_calibration_sample(
            measured_value=HUGE, reference_value=1, tolerance=0.1, unit="mm"
        )
        self.assertEqual(result["state"], "HOLD")

    def test_zone_huge_coordinate_holds(self):
        config = {
            "map_id": "MAP-1", "floor_id": "F1", "coordinate_unit": "mm",
            "evidence_ref": "synthetic://map",
            "zones": [{
                "zone_id": "Z1", "mode": "ALLOWED",
                "polygon_mm": [[0, 0], [HUGE, 0], [10, 10]],
                "evidence_ref": "synthetic://zone",
            }],
        }
        self.assertEqual(validate_zone_configuration(config)["state"], "HOLD")

    def test_motion_kinematics_huge_input_holds(self):
        result = compute_differential_drive_kinematics(
            linear_velocity_m_s=HUGE, angular_velocity_rad_s=0,
            wheel_radius_m=0.1, track_width_m=0.3, max_wheel_speed_rad_s=10,
        )
        self.assertEqual(result["state"], "HOLD")

    def test_sensor_obstruction_huge_quality_holds(self):
        result = evaluate_sensor_obstruction(
            sensor_id="S1", self_test_ok=True, obstruction_detected=False,
            contamination_detected=False, signal_quality=HUGE,
            minimum_signal_quality=0.5,
        )
        self.assertEqual(result["state"], "HOLD")

    def test_power_telemetry_huge_reading_holds(self):
        limits = PowerLimits(
            min_pack_voltage_v=12, max_pack_voltage_v=16.8,
            max_charge_current_a=2, max_discharge_current_a=5,
            min_cell_voltage_v=3, max_cell_voltage_v=4.2,
            max_cell_imbalance_v=0.1, max_battery_temp_c=45,
            max_electronics_temp_c=70, evidence_status="SYNTHETIC_TEST_ONLY",
            evidence_ref="synthetic://limits",
        )
        readings = PowerReadings(
            pack_voltage_v=HUGE, charge_current_a=0, discharge_current_a=1,
            cell_voltages_v=(3.7, 3.7, 3.7, 3.7),
            battery_temp_c=25, electronics_temp_c=35,
            bms_healthy=True, charger_connected=False,
            charge_interlock_ok=True, telemetry_fresh=True,
        )
        self.assertEqual(evaluate_power_telemetry(readings, limits).state, "HOLD")

    def test_vibration_pipeline_huge_sample_raises_controlled_error(self):
        with self.assertRaises(SignalInputError):
            time_domain_features([0, HUGE])

    def test_geometry_interface_huge_measurement_raises_controlled_error(self):
        with self.assertRaises(ValueError):
            classify_gap(HUGE, 0, 0.01)

    def test_component_provenance_numeric_guard_rejects_huge_integer(self):
        self.assertFalse(_finite_number(HUGE))


if __name__ == "__main__":
    unittest.main(verbosity=2)
