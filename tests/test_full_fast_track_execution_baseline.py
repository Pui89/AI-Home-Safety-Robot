"""Contract tests for the AI HOME full fast-track execution baseline."""
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
PLAN = ROOT / "docs" / "engineering" / "AI_HOME_PROTOTYPE1_FULL_FAST_TRACK_EXECUTION_BASELINE_20261231.md"


class FullFastTrackExecutionBaselineTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.text = PLAN.read_text(encoding="utf-8")

    def test_all_eight_work_packages_are_present(self):
        for package in (
            "FT-01", "FT-02", "FT-03", "FT-04",
            "FT-05", "FT-06", "FT-07", "FT-08",
        ):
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
        self.assertIn("Unknown or conflicting provenance = HOLD or reject", self.text)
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

    def test_ci_baseline_is_not_misrepresented_as_hardware_pass(self):
        self.assertIn("5/5 GitHub workflows successful", self.text)
        self.assertIn("84 unit tests successful", self.text)
        self.assertIn("This is the repository baseline only.", self.text)
        self.assertIn("It does not prove the newly defined fast-track packages are implemented", self.text)


if __name__ == "__main__":
    unittest.main(verbosity=2)
