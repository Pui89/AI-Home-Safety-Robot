"""Regression tests for the Founder-directed AI HOME Prototype 1 scope policy."""
from pathlib import Path
import unittest

SCOPE = Path(__file__).parents[1] / (
    "docs/engineering/AI_HOME_PHASE1_ZERO_COST_PREPARATION_AND_PROTOTYPE1_SCOPE_20261231.md"
)


class PrototypeOneScopePolicyTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.text = SCOPE.read_text(encoding="utf-8")

    def test_three_top_level_groups_are_not_a_three_function_cap(self):
        self.assertIn("three high-level capability groups, not a three-function cap", self.text)
        self.assertIn("The maximum of three applies only to functions formally deferred", self.text)
        self.assertNotIn("maximum three core product functions", self.text)
        self.assertNotIn("limited to these three functions", self.text)

    def test_scope_requires_maximum_implementation_and_complete_inventory(self):
        self.assertIn("implement as many already-planned, technically achievable product functions as practicable", self.text)
        self.assertIn("complete function-level register", self.text)
        self.assertIn("no more than three functions are formally deferred", self.text)

    def test_deferrals_require_reason_and_founder_review(self):
        self.assertIn("documented technical reason", self.text)
        self.assertIn("planned disposition for Founder review", self.text)

    def test_phase_one_zero_cost_no_contact_boundary_remains(self):
        self.assertIn("NO PURCHASE / NO CONTRACT / NO CAD DISCLOSURE / NO PROTOTYPE BUILD / NO EVT", self.text)
        self.assertIn("Contacting factories, suppliers", self.text)
        self.assertIn("explicit written Founder approval", self.text)


if __name__ == "__main__":
    unittest.main()
