"""Contract tests for the AI HOME Prototype 1 function coverage register."""
import csv
from pathlib import Path
import unittest

REGISTER = Path(__file__).parents[1] / (
    "engineering/one-person-build/AI_HOME_P1_FUNCTION_COVERAGE_REGISTER.csv"
)
ALLOWED_STATUS = {"NOT_VERIFIED", "IMPLEMENTED", "DEFERRED", "CONDITIONAL"}
ALLOWED_DEFERRAL = {"NOT_DECIDED", "NOT_DEFERRED", "DEFERRED"}


class P1FunctionRegisterTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        with REGISTER.open(newline="", encoding="utf-8-sig") as stream:
            cls.rows = list(csv.DictReader(stream))

    def test_register_is_populated_with_unique_function_ids(self):
        self.assertGreaterEqual(len(self.rows), 20)
        ids = [row["function_id"] for row in self.rows]
        self.assertEqual(len(ids), len(set(ids)))
        self.assertTrue(all(ids))

    def test_all_three_capability_groups_and_platform_privacy_rows_exist(self):
        groups = {row["group_id"] for row in self.rows}
        self.assertTrue({"P1-F01", "P1-F02", "P1-F03", "PLATFORM", "PRIVACY"}.issubset(groups))

    def test_every_row_has_acceptance_and_verification_mapping(self):
        for row in self.rows:
            with self.subTest(function_id=row["function_id"]):
                self.assertTrue(row["acceptance_criteria_ids"].strip())
                self.assertTrue(row["verification_evidence_required"].strip())
                self.assertTrue(row["source_reference"].strip())
                self.assertTrue(row["dependency_or_limit"].strip())

    def test_deferrals_never_exceed_three_and_need_reason_and_founder_approval(self):
        deferred = [row for row in self.rows if row["deferral_status"] == "DEFERRED"]
        self.assertLessEqual(len(deferred), 3)
        for row in deferred:
            with self.subTest(function_id=row["function_id"]):
                self.assertEqual(row["implementation_status"], "DEFERRED")
                self.assertTrue(row["deferral_reason"].strip())
                self.assertTrue(row["founder_approval_ref"].strip())

    def test_status_values_are_controlled_and_implemented_requires_evidence(self):
        for row in self.rows:
            with self.subTest(function_id=row["function_id"]):
                self.assertIn(row["implementation_status"], ALLOWED_STATUS)
                self.assertIn(row["deferral_status"], ALLOWED_DEFERRAL)
                if row["implementation_status"] == "IMPLEMENTED":
                    self.assertTrue(row["evidence_ref"].strip())

    def test_phase_one_register_does_not_claim_unverified_functions_as_pass(self):
        self.assertTrue(all(row["implementation_status"] == "NOT_VERIFIED" for row in self.rows))
        self.assertTrue(all(row["deferral_status"] == "NOT_DECIDED" for row in self.rows))


if __name__ == "__main__":
    unittest.main()
