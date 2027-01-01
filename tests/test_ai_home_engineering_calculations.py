import csv
import math
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))

from ai_home_engineering_calculations import (
    MASS_CSV_FIELDS, audit_mass_properties_csv, calculate_drive_demand,
    calculate_mass_properties, calculate_stopping_distance,
    calculate_thermal_margin, calculate_tolerance_stack, estimate_battery_runtime,
)


def row(cid="A", mass=100.0, xyz=(0, 0, 0), **overrides):
    result = {
        "component_id": cid, "coordinate_frame_id": "ROBOT_BASE_DATUM",
        "mass_g": mass, "x_mm": xyz[0], "y_mm": xyz[1], "z_mm": xyz[2],
        "mass_source": "validated_cad", "evidence_ref": f"evidence/{cid}.pdf",
        "evidence_sha256": "a" * 64, "review_status": "APPROVED",
        "reviewer": "TEST_REVIEWER", "review_date": "2027-01-01",
        "approval_reference": f"TEST-APPROVAL-{cid}",
    }
    result.update(overrides)
    return result


class EngineeringCalculationTests(unittest.TestCase):
    def test_mass_and_weighted_cog(self):
        r = calculate_mass_properties([row("A", 1000), row("B", 3000, (20, 10, 40))])
        self.assertEqual(r["total_mass_g"], 4000)
        self.assertEqual(r["centre_of_gravity_mm"], {"x_mm": 15, "y_mm": 7.5, "z_mm": 30})
        self.assertEqual(r["status"], "WITHIN_TARGET_BAND")

    def test_mass_outside_target_band_is_review_required(self):
        self.assertEqual(calculate_mass_properties([row(mass=7000)])["status"],
                         "OUTSIDE_TARGET_BAND_REVIEW_REQUIRED")

    def test_mass_over_10kg_is_hard_ceiling_failure(self):
        self.assertEqual(calculate_mass_properties([row(mass=10001)])["status"],
                         "FAIL_HARD_MASS_CEILING")

    def test_empty_mass_rows_rejected(self):
        with self.assertRaisesRegex(ValueError, "no component"):
            calculate_mass_properties([])

    def test_duplicate_ids_rejected(self):
        a = row()
        with self.assertRaisesRegex(ValueError, "duplicate"):
            calculate_mass_properties([a, a])

    def test_unapproved_row_rejected(self):
        with self.assertRaisesRegex(ValueError, "APPROVED"):
            calculate_mass_properties([row(review_status="HOLD")])

    def test_unknown_source_rejected(self):
        with self.assertRaisesRegex(ValueError, "mass_source"):
            calculate_mass_properties([row(mass_source="guess")])

    def test_bad_sha256_rejected(self):
        with self.assertRaisesRegex(ValueError, "SHA-256"):
            calculate_mass_properties([row(evidence_sha256="bad")])

    def test_mass_weighted_coordinate_overflow_rejected(self):
        with self.assertRaisesRegex(ValueError, "coordinate sum overflowed"):
            calculate_mass_properties([row(mass=10, xyz=(1e308, 0, 0))])

    def test_boolean_mass_rejected(self):
        with self.assertRaisesRegex(ValueError, "finite number"):
            calculate_mass_properties([row(mass=True)])

    def test_nonfinite_coordinate_rejected(self):
        with self.assertRaisesRegex(ValueError, "finite"):
            calculate_mass_properties([row(xyz=(0, float("nan"), 0))])

    def test_zero_and_negative_mass_rejected(self):
        for value in (0, -1):
            with self.subTest(value=value), self.assertRaisesRegex(ValueError, "> 0"):
                calculate_mass_properties([row(mass=value)])

    def test_mixed_coordinate_frames_rejected(self):
        with self.assertRaisesRegex(ValueError, "same coordinate_frame_id"):
            calculate_mass_properties([row(), row("B", coordinate_frame_id="OTHER")])

    def test_missing_review_reference_rejected(self):
        with self.assertRaisesRegex(ValueError, "approval_reference"):
            calculate_mass_properties([row(approval_reference="")])

    def test_drive_demand_formula(self):
        r = calculate_drive_demand(
            mass_kg=10, wheel_radius_m=0.05, driven_wheels=2, grade_deg=0,
            rolling_resistance_coefficient=0, acceleration_m_s2=1,
            speed_m_s=1, drivetrain_efficiency=1,
        )
        self.assertAlmostEqual(r["total_longitudinal_force_n"], 10)
        self.assertAlmostEqual(r["ideal_torque_per_driven_wheel_nm"], 0.25)
        self.assertAlmostEqual(r["ideal_mechanical_power_w"], 10)

    def test_drive_rejects_boolean_mass_and_efficiency_over_one(self):
        args = dict(wheel_radius_m=0.05, driven_wheels=2, grade_deg=0,
                    rolling_resistance_coefficient=0, acceleration_m_s2=1,
                    speed_m_s=1, drivetrain_efficiency=1)
        with self.assertRaises(ValueError):
            calculate_drive_demand(mass_kg=True, **args)
        with self.assertRaises(ValueError):
            calculate_drive_demand(mass_kg=10, **{**args, "drivetrain_efficiency": 1.1})

    def test_stopping_distance_separates_reaction_and_braking(self):
        r = calculate_stopping_distance(speed_m_s=1, response_time_s=0.2, deceleration_m_s2=0.5)
        self.assertAlmostEqual(r["reaction_distance_m"], 0.2)
        self.assertAlmostEqual(r["ideal_braking_distance_m"], 1.0)
        self.assertAlmostEqual(r["ideal_total_stopping_distance_m"], 1.2)

    def test_stopping_requires_positive_deceleration(self):
        with self.assertRaises(ValueError):
            calculate_stopping_distance(speed_m_s=1, response_time_s=0.2, deceleration_m_s2=0)

    def test_tolerance_worst_case_and_rss(self):
        self.assertAlmostEqual(calculate_tolerance_stack([0.1, 0.2, 0.3])["stack_magnitude_mm"], 0.6)
        self.assertAlmostEqual(calculate_tolerance_stack([0.1, 0.2, 0.3], method="rss")["stack_magnitude_mm"],
                               math.sqrt(0.14))

    def test_tolerance_rejects_empty_and_unknown_method(self):
        with self.assertRaises(ValueError):
            calculate_tolerance_stack([])
        with self.assertRaises(ValueError):
            calculate_tolerance_stack([0.1], method="average")

    def test_thermal_steady_state_estimate(self):
        r = calculate_thermal_margin(
            ambient_temperature_c=25, dissipated_power_w=4,
            thermal_resistance_c_per_w=3, maximum_component_temperature_c=70,
        )
        self.assertAlmostEqual(r["estimated_component_temperature_c"], 37)
        self.assertAlmostEqual(r["temperature_margin_c"], 33)

    def test_battery_runtime_energy_balance(self):
        r = estimate_battery_runtime(
            nominal_energy_wh=100, average_load_w=20,
            usable_fraction=0.8, conversion_efficiency=0.9,
        )
        self.assertAlmostEqual(r["estimated_runtime_h"], 3.6)
        self.assertAlmostEqual(r["estimated_runtime_min"], 216)

    def test_battery_rejects_impossible_fraction(self):
        with self.assertRaises(ValueError):
            estimate_battery_runtime(
                nominal_energy_wh=100, average_load_w=20,
                usable_fraction=1.1, conversion_efficiency=0.9,
            )

    def test_empty_register_is_hold_and_not_authorized(self):
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / "mass.csv"
            p.write_text(",".join(MASS_CSV_FIELDS) + "\n", encoding="utf-8")
            r = audit_mass_properties_csv(p)
            self.assertEqual(r["status"], "HOLD")
            self.assertFalse(r["manufacturing_release_authorized"])
            self.assertEqual(r["component_count"], 0)

    def test_approved_csv_values_are_parsed_as_numbers(self):
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / "mass.csv"
            with p.open("w", newline="", encoding="utf-8") as handle:
                writer = csv.DictWriter(handle, fieldnames=MASS_CSV_FIELDS)
                writer.writeheader()
                writer.writerow(row(mass=4000))
            r = audit_mass_properties_csv(p)
            self.assertEqual(r["total_mass_g"], 4000.0)
            self.assertFalse(r["manufacturing_release_authorized"])

    def test_repository_mass_register_remains_hold(self):
        r = audit_mass_properties_csv(
            ROOT / "engineering/one-person-build/AI_HOME_MASS_PROPERTIES_INPUT.csv"
        )
        self.assertEqual(r["status"], "HOLD")
        self.assertEqual(r["component_count"], 0)
        self.assertFalse(r["manufacturing_release_authorized"])

    def test_malformed_csv_header_rejected(self):
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / "mass.csv"
            p.write_text("component_id,mass\n", encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "headers"):
                audit_mass_properties_csv(p)


if __name__ == "__main__":
    unittest.main(verbosity=2)
