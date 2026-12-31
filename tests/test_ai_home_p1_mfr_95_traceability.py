"""Contract tests for complete P1 MFR-001..MFR-095 traceability."""
import csv
import re
from pathlib import Path
import unittest

ROOT = Path(__file__).parents[1]
MASTER = ROOT / "engineering/prototype-1/AI_HOME_PROTOTYPE_1_MASTER_FUNCTION_REGISTER_V1.0.md"
TRACE = ROOT / "engineering/prototype-1/AI_HOME_P1_MFR_95_TRACEABILITY_REGISTER.csv"


def master_rows():
    rows = []
    for line in MASTER.read_text(encoding="utf-8").splitlines():
        if re.match(r"^\|\s*MFR-\d{3}\s*\|", line):
            cells = [cell.strip() for cell in line.split("|")[1:-1]]
            if len(cells) != 5:
                raise AssertionError(f"Malformed MFR source row: {line}")
            rows.append(cells)
    return rows


class P1MfrTraceabilityTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        with TRACE.open(newline="", encoding="utf-8-sig") as stream:
            cls.rows = list(csv.DictReader(stream))
        cls.master = master_rows()

    def test_traceability_register_covers_all_95_master_functions_in_order(self):
        expected = [f"MFR-{number:03d}" for number in range(1, 96)]
        self.assertEqual([row["function_id"] for row in self.rows], expected)
        self.assertEqual([row[0] for row in self.master], expected)

    def test_function_names_acceptance_and_dependencies_match_master_source(self):
        for source, row in zip(self.master, self.rows):
            with self.subTest(function_id=source[0]):
                self.assertEqual(row["function_name"], source[1])
                self.assertEqual(row["p1_target_acceptance_evidence"], source[2])
                self.assertEqual(row["dependencies_safety_boundary"], source[3])
                self.assertEqual(row["initial_disposition"], source[4])
                self.assertEqual(row["verification_evidence_required"], source[2])
                self.assertTrue(row["verification_method"].strip())
                self.assertNotEqual(row["verification_method"], row["p1_target_acceptance_evidence"])

    def test_all_95_remain_unverified_until_real_implementation_evidence_exists(self):
        for row in self.rows:
            with self.subTest(function_id=row["function_id"]):
                self.assertEqual(row["implementation_status"], "NOT_VERIFIED")
                self.assertEqual(row["deferral_status"], "NOT_DECIDED")
                self.assertFalse(row["evidence_ref"].strip())
                self.assertFalse(row["founder_approval_ref"].strip())

    def test_every_function_has_a_unique_function_specific_verification_method(self):
        methods = [row["verification_method"] for row in self.rows]
        self.assertEqual(len(methods), 95)
        self.assertEqual(len(set(methods)), 95)
        for row in self.rows:
            with self.subTest(function_id=row["function_id"]):
                self.assertIn(row["function_id"], row["verification_method"])
                self.assertGreaterEqual(len(row["verification_method"]), 120)
                self.assertIn("function-specific verification protocol", row["verification_method"].lower())

    def test_every_function_has_source_and_no_more_than_three_approved_deferrals(self):
        self.assertTrue(all(row["source_reference"].strip() for row in self.rows))
        deferred = [row for row in self.rows if row["deferral_status"] == "DEFERRED"]
        self.assertLessEqual(len(deferred), 3)


if __name__ == "__main__":
    unittest.main()
