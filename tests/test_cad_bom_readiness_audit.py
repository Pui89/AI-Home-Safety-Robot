"""Tests for row-level CAD/BOM readiness reporting."""
from __future__ import annotations

import importlib.util
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
MODULE = ROOT / "engineering/one-person-build/audit_cad_bom_readiness.py"
SPEC = importlib.util.spec_from_file_location("cad_bom_readiness", MODULE)
AUDIT = importlib.util.module_from_spec(SPEC)
assert SPEC and SPEC.loader
SPEC.loader.exec_module(AUDIT)


class CadBomReadinessTests(unittest.TestCase):
    def test_current_registers_report_all_subsystem_placeholders(self):
        result = AUDIT.report(
            ROOT / "engineering/one-person-build/MASTER_BOM.csv",
            ROOT / "engineering/one-person-build/ASSEMBLY_INSTANCE_REGISTER.csv",
        )
        self.assertEqual(result["schema"], "pui89.ai-home.cad-bom-readiness-report.v1")
        self.assertEqual(result["status"], "HOLD")
        self.assertFalse(result["manufacturing_release_authorized"])
        self.assertEqual(result["bom_row_count"], 10)
        self.assertEqual(result["assembly_instance_row_count"], 10)
        self.assertEqual(result["placeholder_bom_rows"], 10)
        self.assertEqual(result["bom_rows_requiring_action"], 10)
        self.assertEqual(result["assembly_instance_rows_requiring_action"], 10)
        self.assertGreater(result["validator_blocker_count"], 0)

    def test_each_bom_placeholder_has_actionable_missing_fields(self):
        result = AUDIT.report(
            ROOT / "engineering/one-person-build/MASTER_BOM.csv",
            ROOT / "engineering/one-person-build/ASSEMBLY_INSTANCE_REGISTER.csv",
        )
        for row in result["bom_worklist"]:
            self.assertTrue(row["record_id"].startswith("TBD-"))
            self.assertIn("manufacturer_part_number", row["unresolved_required_fields"])
            self.assertIn("actual_country_of_origin", row["unresolved_required_fields"])
            self.assertTrue(row["status_not_approved"])

    def test_each_instance_placeholder_has_parent_and_cad_gaps(self):
        result = AUDIT.report(
            ROOT / "engineering/one-person-build/MASTER_BOM.csv",
            ROOT / "engineering/one-person-build/ASSEMBLY_INSTANCE_REGISTER.csv",
        )
        for row in result["assembly_instance_worklist"]:
            self.assertIn("parent_instance_id", row["unresolved_required_fields"])
            self.assertIn("source_cad_ref", row["unresolved_required_fields"])
            self.assertTrue(row["status_not_approved"])

    def test_unknown_fields_are_reported_but_not_filled_with_guesses(self):
        result = AUDIT.report(
            ROOT / "engineering/one-person-build/MASTER_BOM.csv",
            ROOT / "engineering/one-person-build/ASSEMBLY_INSTANCE_REGISTER.csv",
        )
        self.assertTrue(all(
            field in row["unresolved_required_fields"]
            for row in result["bom_worklist"]
            for field in ("manufacturer", "manufacturer_part_number", "actual_country_of_origin")
        ))
        self.assertTrue(any("does not create or select parts" in item for item in result["limitations"]))


if __name__ == "__main__":
    unittest.main()
