"""Contract tests for the AI HOME full fast-track baseline and evidence boundaries."""
from pathlib import Path
import csv
import unittest

ROOT = Path(__file__).resolve().parents[1]
PLAN = ROOT / "docs" / "engineering" / "AI_HOME_PROTOTYPE1_FULL_FAST_TRACK_EXECUTION_BASELINE_20261231.md"
STANDARDS = ROOT / "docs" / "engineering" / "AI_HOME_SAFETY_AND_BATTERY_STANDARDS_APPLICABILITY_SCREEN_20261231.md"
REGISTER = ROOT / "engineering" / "prototype-1" / "AI_HOME_PROTOTYPE_1_MASTER_FUNCTION_REGISTER_V1.0.md"
BOM = ROOT / "engineering" / "prototype-1" / "PROTOTYPE_1_PREMIUM_NON_CHINA_BOM.csv"
CAD_INPUTS = ROOT / "cad" / "ai_home_v0_2" / "CAD_INPUT_CLOSURE_REGISTER.csv"
SAFETY = ROOT / "docs" / "engineering" / "AI_HOME_PRELIMINARY_SAFETY_HAZARD_ANALYSIS_20261231.md"
PRIVACY = ROOT / "docs" / "engineering" / "AI_HOME_PER_CAMERA_PRIVACY_HARDWARE_INTERFACE_20261231.md"
POWER = ROOT / "docs" / "engineering" / "AI_HOME_POWER_BATTERY_THERMAL_ARCHITECTURE_20261231.md"
MECHANICAL = ROOT / "docs" / "engineering" / "AI_HOME_MECHANICAL_DYNAMIC_CLEARANCE_CLOSURE_PROTOCOL_20261231.md"
VIBRATION_RECORD = ROOT / "docs" / "engineering" / "AI_HOME_VIBRATION_RECORD_CONTRACT_V0.1.md"


class FullFastTrackExecutionBaselineTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.text = PLAN.read_text(encoding="utf-8")
        cls.standards = STANDARDS.read_text(encoding="utf-8")
        cls.register = REGISTER.read_text(encoding="utf-8")
        cls.bom = BOM.read_text(encoding="utf-8")
        cls.cad_inputs = CAD_INPUTS.read_text(encoding="utf-8")
        cls.safety = SAFETY.read_text(encoding="utf-8")
        cls.privacy = PRIVACY.read_text(encoding="utf-8")
        cls.power = POWER.read_text(encoding="utf-8")
        cls.mechanical = MECHANICAL.read_text(encoding="utf-8")

    def test_all_eight_work_packages_are_present(self):
        for package in ("FT-01", "FT-02", "FT-03", "FT-04", "FT-05", "FT-06", "FT-07", "FT-08"):
            self.assertIn(package, self.text)

    def test_parallel_execution_and_interface_dependencies_are_explicit(self):
        self.assertIn("All eight packages start in parallel.", self.text)
        self.assertIn("A dependency blocks only the affected output", self.text)
        self.assertIn("Integration checkpoints", self.text)

    def test_gpt_and_github_responsibilities_are_separated(self):
        self.assertIn("**GPT work:**", self.text)
        self.assertIn("**GitHub Actions work:**", self.text)
        self.assertIn("**Physical work boundary:**", self.text)

    def test_hardware_evidence_cannot_be_replaced_by_ci(self):
        self.assertIn("no AI or CI workflow can physically assemble", self.text)
        self.assertIn("Software simulation PASS does not equal hardware safety PASS", self.text)
        self.assertIn("EVT CLOSED / ENGINEERING HOLD / NOT FOR MANUFACTURE", self.text)

    def test_non_china_and_zero_cost_controls_are_binding(self):
        self.assertIn("Unknown/conflicting provenance = HOLD or reject", self.text)
        self.assertIn("paid APIs/services", self.text)
        self.assertIn("Do not initiate supplier outreach", self.text)

    def test_each_subsystem_has_explicit_current_blockers(self):
        for phrase in (
            "no approved sensor MPN",
            "no physical E-stop chain",
            "no native per-camera shutter subassemblies",
            "no approved cell/pack/BMS/charger MPN",
            "no approved native FreeCAD master assembly",
            "28-line Premium Non-China BOM is 28/28 HOLD",
            "13/13 CAD inputs HOLD",
        ):
            self.assertIn(phrase, self.text)

    def test_latest_regression_evidence_is_scoped_to_exact_commit(self):
        self.assertIn("344664e41af3402d446f4f24e71681e059ec6788", self.text)
        self.assertIn("801 tests", self.text)
        self.assertIn("6/6 GitHub Actions workflows SUCCESS", self.text)
        self.assertIn("Rev 3.2", self.text)
        self.assertIn("Any later commit, including documentation-only changes, requires exact-head regression", self.text)
        self.assertIn("EVT remains CLOSED", self.text)

    def test_standards_screen_covers_robot_e_stop_safety_control_and_batteries(self):
        for standard in ("ISO 13482:2014", "ISO 12100:2010", "ISO 13850:2015", "ISO 13849-1:2023", "IEC 60204-1", "IEC 62133-2", "IEC 62619:2022"):
            self.assertIn(standard, self.standards)
        self.assertIn("NOT A COMPLIANCE ASSESSMENT", self.standards)
        self.assertNotIn("IEC 62137-2", self.standards)
        self.assertIn("APPLICABILITY REVIEW REQUIRED", self.standards)

    def test_master_function_register_contains_95_unique_function_ids(self):
        import re
        ids = re.findall(r"\| (MFR-\d{3}) \|", self.register)
        self.assertEqual(len(ids), 95)
        self.assertEqual(len(set(ids)), 95)
        self.assertEqual(ids, [f"MFR-{i:03d}" for i in range(1, 96)])

    def test_all_28_premium_bom_lines_remain_hold_until_evidence_closure(self):
        rows = [line for line in self.bom.splitlines()[1:] if line.strip()]
        self.assertEqual(len(rows), 28)
        self.assertTrue(all(',"HOLD",' in row for row in rows))

    def test_new_subsystem_architecture_documents_cover_all_fast_track_gaps(self):
        for phrase in ("H-001", "H-020", "SF-01 E-stop", "PLr", "watchdog"):
            self.assertIn(phrase, self.safety)
        for phrase in ("PRIV-n-01", "PRIV-n-03", "no frame", "one-to-one"):
            self.assertIn(phrase.lower(), self.privacy.lower())
        for phrase in ("PWR-01", "BMS", "reverse polarity", "thermal", "charge_enable_authority"):
            self.assertIn(phrase.lower(), self.power.lower())
        for phrase in ("IF-01", "swept volume", "NOT COMPUTABLE", "42 mm", "no-guess"):
            self.assertIn(phrase.lower(), self.mechanical.lower())

    def test_vibration_record_contract_separates_robot_and_ambient_modes(self):
        text = VIBRATION_RECORD.read_text(encoding="utf-8")
        self.assertIn("ROBOT_SELF", text)
        self.assertIn("AMBIENT_FIXED_NODE", text)
        self.assertIn("not a motor, gearbox, bearing", text.lower())
        self.assertIn("MFR-051", text)
        self.assertIn("MFR-054", text)

    def test_all_13_cad_inputs_remain_hold_until_real_inputs_are_verified(self):
        rows = list(csv.DictReader(self.cad_inputs.splitlines()))
        self.assertEqual(len(rows), 13)
        self.assertTrue(all(row["status"].strip() == "HOLD" for row in rows))
        mobility = next(row for row in rows if row["input_id"] == "AIH-IN-002")
        self.assertIn("Architecture A", mobility["subsystem"])
        self.assertIn("two powered fixed wheels + two passive casters", mobility["required_input"])
        self.assertIn("WHL-FL, WHL-FR, WHL-RL, WHL-RR", mobility["notes"])


if __name__ == "__main__":
    unittest.main(verbosity=2)
