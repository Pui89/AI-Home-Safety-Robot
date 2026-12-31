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

    def test_pui89_retains_product_design_authority_and_factory_is_manufacturing_partner(self):
        self.assertIn("PUI89 + GPT own product requirements", self.text)
        self.assertIn("Manufacturing & Physical Validation Partner", self.text)
        self.assertIn("The factory does not create or take ownership of the product master assembly", self.text)
        self.assertIn("PUI89 + GPT update the master source after approval", self.text)
        self.assertIn("The factory is not commissioned to redo PUI89's product architecture", self.text)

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

    def test_every_camera_requires_its_own_manual_shutter_and_independent_hardware_inhibit(self):
        for relative_path in (
            "README.md",
            "README.th.md",
            "cad/r04_reproduction/README.md",
            "cad/ai_home_rev_x1_reference/README.md",
        ):
            content = (Path(__file__).resolve().parents[1] / relative_path).read_text(encoding="utf-8")
            with self.subTest(path=relative_path):
                self.assertRegex(content.lower(), r"(every image-capturing camera|กล้องแต่ละตัว|per camera)")
                self.assertRegex(content.lower(), r"hardware capture[- ]inhibit")

        self.assertIn("One dedicated physical lens shutter per image-capturing camera", self.text)
        self.assertIn("one independent hardware capture-inhibit path per camera", self.text.lower())
        self.assertIn("Camera privacy acceptance is 100% camera-by-camera", self.text)

    def test_camera_privacy_requires_fail_closed_and_no_remote_override(self):
        for phrase in (
            "CLOSED, UNKNOWN and FAULT states fail closed",
            "Attempts to override or reopen via AI, application, firmware command, voice, automation, remote operator or network must fail",
            "No overall privacy PASS is permitted unless every installed camera passes",
        ):
            self.assertIn(phrase, self.text)

    def test_factory_shortlist_includes_distinct_mechanical_and_robotics_specialists(self):
        for phrase in (
            "EMT Prototype / East Made Technology",
            "Simathai Automation Co., Ltd.",
            "CT Asia Robotics Co., Ltd.",
            "Nippon Kikai Engineering (NKE)",
            "Recommended practical supplier architecture",
            "Accountable prime candidate — Synergy Technology Co., Ltd.",
            "Mechanical prototype candidate — EMT Prototype",
            "Fallback if Synergy cannot accept prime accountability",
        ):
            with self.subTest(phrase=phrase):
                self.assertIn(phrase, self.text)

    def test_factory_candidates_remain_unapproved_and_non_china_gate_is_preserved(self):
        self.assertIn("none has been contacted, audited, quoted, appointed or approved", self.text)
        self.assertIn("no China-origin/control", self.text)
        self.assertIn("Any answer not evidenced remains HOLD", self.text)
        self.assertIn("customer ownership of all native CAD, drawings, source, tooling and test data", self.text)

    def test_phase1_is_zero_cost_and_blocks_all_external_contact(self):
        phase = (Path(__file__).resolve().parents[1] / "docs" / "engineering" /
                 "AI_HOME_PHASE1_ZERO_COST_PREPARATION_AND_PROTOTYPE1_SCOPE_20261231.md").read_text(encoding="utf-8")
        for phrase in (
            "ZERO COST / NO EXTERNAL CONTACT",
            "Contacting factories, suppliers, distributors, engineering-service providers or laboratories",
            "No price ceiling is currently approved",
            "Phase 1 completion does not authorize external contact",
            "NO PURCHASE / NO CONTRACT / NO CAD DISCLOSURE / NO PROTOTYPE BUILD / NO EVT",
        ):
            with self.subTest(phrase=phrase):
                self.assertIn(phrase, phase)

    def test_prototype1_is_limited_to_three_camera_independent_core_functions(self):
        phase = (Path(__file__).resolve().parents[1] / "docs" / "engineering" /
                 "AI_HOME_PHASE1_ZERO_COST_PREPARATION_AND_PROTOTYPE1_SCOPE_20261231.md").read_text(encoding="utf-8")
        for phrase in (
            "P1-F01 — Local home activity and appliance-state estimation",
            "P1-F02 — Hazard indication and sensor-health/fault detection",
            "P1-F03 — Local dashboard, alerts, offline operation and manual override",
            "Prototype 1 does not require a camera or face recognition",
            "every camera must have its own manually operated opaque physical lens shutter",
        ):
            with self.subTest(phrase=phrase):
                self.assertIn(phrase, phase)

    def test_r04_static_clearance_is_not_rev_x1_dynamic_or_manufacturing_validation(self):
        self.assertIn("R04 20-part/190-pair result as a static reference-only screen", self.text)
        self.assertIn("HOLD / NOT RUN", self.text)
        self.assertIn("HOLD / NOT VERIFIED", self.text)


if __name__ == "__main__":
    unittest.main()
