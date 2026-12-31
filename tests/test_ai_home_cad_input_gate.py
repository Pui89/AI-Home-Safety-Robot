"""Contract tests for CAD input evidence closure; no geometry is fabricated."""
import csv
import tempfile
import unittest
from pathlib import Path

from tools.ai_home_cad_input_gate import EVIDENCE_FIELDS, audit_cad_input_closure


class CadInputGateTests(unittest.TestCase):
    def test_canonical_13_inputs_remain_hold(self):
        root = Path(__file__).resolve().parents[1]
        result = audit_cad_input_closure(root / "cad/ai_home_v0_2/CAD_INPUT_CLOSURE_REGISTER.csv")
        self.assertEqual(result["row_count"], 13)
        self.assertEqual(result["state"], "HOLD")
        self.assertFalse(result["eligible_for_engineering_review"])
        self.assertFalse(result["physical_geometry_verified"])

    def test_complete_evidence_rows_are_only_eligible_for_review(self):
        fields = ("input_id", "status", *EVIDENCE_FIELDS)
        rows = []
        for i in range(1, 14):
            row = {"input_id": f"AIH-IN-{i:03d}", "status": "CLOSED"}
            row.update({
                "evidence_uri": f"evidence://cad/{i}",
                "evidence_sha256": "a" * 64,
                "reviewer": "reviewer-id",
                "approval_date": "2026-12-31",
                "approved_interface_ref": f"IF-{i:02d}",
            })
            rows.append(row)
        handle = tempfile.NamedTemporaryFile("w", encoding="utf-8", newline="", delete=False)
        writer = csv.DictWriter(handle, fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)
        handle.close()
        self.addCleanup(Path(handle.name).unlink, missing_ok=True)
        result = audit_cad_input_closure(handle.name)
        self.assertEqual(result["state"], "ELIGIBLE_FOR_ENGINEERING_REVIEW")
        self.assertFalse(result["physical_geometry_verified"])


if __name__ == "__main__":
    unittest.main(verbosity=2)
