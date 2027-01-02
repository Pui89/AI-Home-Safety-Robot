"""Physical verification plan contract tests; not physical hardware tests."""
from pathlib import Path
import re
import unittest

ROOT = Path(__file__).resolve().parents[1]
PLAN = ROOT / "docs/engineering/AI_HOME_PROTOTYPE1_PHYSICAL_VERIFICATION_MASTER_PLAN_20261231.md"


class PhysicalVerificationPlanTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.text = PLAN.read_text(encoding="utf-8")
        cls.rows = [line for line in cls.text.splitlines()
                    if re.match(r"^\| PV-[A-Z]+-\d{3} \|", line)]

    def test_37_unique_physical_tests_registered(self):
        ids = [re.match(r"^\| (PV-[A-Z]+-\d{3}) \|", row).group(1) for row in self.rows]
        self.assertEqual(len(ids), 37)
        self.assertEqual(len(ids), len(set(ids)))

    def test_battery_standard_reference_is_correct_iec_62133_2(self):
        self.assertIn("IEC 62133-2:2017", self.text)
        self.assertIn("https://webstore.iec.ch/en/publication/70017", self.text)
        self.assertNotIn("IEC 62137-2", self.text)

    def test_all_hardware_domains_covered(self):
        domains = {re.match(r"^\| PV-([A-Z]+)-", row).group(1) for row in self.rows}
        self.assertTrue({"VIB", "MOB", "SAF", "PRIV", "PWR", "MECH", "ENV", "EMC", "DUR"}.issubset(domains))

    def test_every_test_starts_not_run_or_hold(self):
        for row in self.rows:
            self.assertIn(row.rsplit("|", 2)[1].strip(), {"NOT RUN", "HOLD"})

    def test_each_test_has_setup_and_acceptance_basis(self):
        for row in self.rows:
            cells = [cell.strip() for cell in row.strip("|").split("|")]
            self.assertGreaterEqual(len(cells), 6)
            self.assertTrue(cells[3])
            self.assertTrue(cells[4])
            self.assertIn(cells[5], {"NOT RUN", "HOLD"})

    def test_physical_pass_requires_raw_data_calibration_and_review(self):
        self.assertIn("PASS — PHYSICAL", self.text)
        self.assertIn("Raw data", self.text)
        self.assertIn("calibration", self.text.lower())
        self.assertIn("independent reviewer", self.text)

    def test_zero_cost_and_battery_abuse_controls_are_explicit(self):
        self.assertIn("No improvised cell/pack short-circuit", self.text)
        self.assertIn("qualified laboratory", self.text)
        self.assertIn("paid labs", self.text)

    def test_plan_never_claims_hardware_pass(self):
        self.assertIn("Physical tests run on a real AI HOME prototype: **0**", self.text)
        self.assertIn("Physical PASS: **0**", self.text)
        self.assertIn("PHYSICAL VERIFICATION NOT RUN", self.text)


if __name__ == "__main__":
    unittest.main(verbosity=2)
