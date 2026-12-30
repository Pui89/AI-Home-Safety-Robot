"""Contract tests for the controlled AI HOME factory verification package.

These tests validate that required gate definitions remain present in the
repository. They do not validate hardware, suppliers, factory capability,
FreeCAD execution, safety, or manufacturing readiness.
"""
import unittest
from pathlib import Path


PACKAGE = (
    Path(__file__).resolve().parents[1]
    / "docs"
    / "engineering"
    / "AI_HOME_FACTORY_VERIFICATION_AND_GAP_CLOSURE_PLAN_20261231.md"
)


class FactoryPackageContractTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.text = PACKAGE.read_text(encoding="utf-8")

    def test_package_declares_pre_evt_hold_and_no_manufacturing_authority(self):
        self.assertIn("PRE-EVT / HOLD_NOT_FOR_MANUFACTURE", self.text)
        self.assertIn("NOT AN RFQ AWARD, PURCHASE ORDER, EVT AUTHORIZATION OR MANUFACTURING RELEASE", self.text)
        self.assertIn("No deposit or production payment is implied", self.text)

    def test_all_six_physical_interfaces_are_defined(self):
        for interface_id in (
            "IF-01", "IF-02", "IF-03", "IF-04", "IF-05", "IF-06"
        ):
            with self.subTest(interface_id=interface_id):
                self.assertIn(interface_id, self.text)
        for name in (
            "WheelContactAndAxis",
            "DriveMotorMounting",
            "BatteryPackEnvelope",
            "ComputeAndControl",
            "SensorMounting",
            "ServiceAccess",
        ):
            with self.subTest(interface=name):
                self.assertIn(name, self.text)

    def test_non_china_origin_and_control_gate_is_explicit(self):
        self.assertIn("China-origin or China-controlled parts are rejected", self.text)
        self.assertIn("Unknown, contradictory or unverifiable origin/control is HOLD", self.text)
        self.assertIn("100% of proposed purchased BOM lines", self.text)

    def test_factory_capability_and_subcontracting_disclosure_is_required(self):
        for status in ("IN-HOUSE", "SUBCONTRACTED", "NOT AVAILABLE"):
            with self.subTest(status=status):
                self.assertIn(status, self.text)
        self.assertIn("independent competent test provider", self.text)

    def test_dynamic_clearance_and_tolerance_are_not_conflated_with_static_screen(self):
        self.assertIn("Full wheel rotation and steering/suspension swept-volume checks", self.text)
        self.assertIn("Worst-case tolerance stack", self.text)
        self.assertIn("static 3.0 mm reference screen is not a substitute", self.text)

    def test_mass_and_evt_acceptance_require_physical_evidence(self):
        self.assertIn("Target complete mass 4–6 kg", self.text)
        self.assertIn("absolute design ceiling 10 kg", self.text)
        self.assertIn("Physical weighing record", self.text)
        self.assertIn("one controlled engineering prototype", self.text)

    def test_release_states_and_stop_work_rules_are_present(self):
        for state in ("PASS", "FAIL", "HOLD", "NOT_RUN", "NOT_APPLICABLE"):
            with self.subTest(state=state):
                self.assertIn(f"`{state}`", self.text)
        self.assertIn("No purchase, fabrication, battery assembly, charging, energizing or powered movement", self.text)


if __name__ == "__main__":
    unittest.main()
