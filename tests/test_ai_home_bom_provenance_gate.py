"""Contract tests for the fail-closed AI HOME BOM provenance evidence screen."""
import csv
import tempfile
import unittest
from pathlib import Path

from tools.ai_home_bom_provenance_gate import audit_bom_provenance, REQUIRED


class BomProvenanceGateTests(unittest.TestCase):
    def _write(self, rows):
        handle = tempfile.NamedTemporaryFile("w", encoding="utf-8", newline="", delete=False)
        writer = csv.DictWriter(handle, fieldnames=("line_id", *REQUIRED, "status"))
        writer.writeheader()
        writer.writerows(rows)
        handle.close()
        self.addCleanup(Path(handle.name).unlink, missing_ok=True)
        return handle.name

    def test_current_28_line_bom_remains_hold(self):
        root = Path(__file__).resolve().parents[1]
        result = audit_bom_provenance(root / "engineering/prototype-1/PROTOTYPE_1_PREMIUM_NON_CHINA_BOM.csv")
        self.assertEqual(result["line_count"], 28)
        self.assertEqual(result["hold_count"], 28)
        self.assertEqual(result["human_review_count"], 0)
        self.assertFalse(result["auto_approval"])

    def test_complete_row_is_only_eligible_for_human_review(self):
        row = {"line_id": "P1-X", "status": "HOLD"}
        row.update({field: "controlled-evidence-reference" for field in REQUIRED})
        row["actual_country_of_origin"] = "Malaysia — evidence ref"
        result = audit_bom_provenance(self._write([row]))
        self.assertEqual(result["human_review_count"], 1)
        self.assertEqual(result["rows"][0]["disposition"], "ELIGIBLE_FOR_HUMAN_ZCOR6_REVIEW")
        self.assertFalse(result["auto_approval"])

    def test_explicit_china_origin_is_rejected_for_review(self):
        row = {"line_id": "P1-X", "status": "HOLD"}
        row.update({field: "controlled-evidence-reference" for field in REQUIRED})
        row["actual_country_of_origin"] = "China"
        result = audit_bom_provenance(self._write([row]))
        self.assertEqual(result["reject_review_count"], 1)

    def test_unknown_and_tbd_values_remain_hold(self):
        row = {"line_id": "P1-X", "status": "HOLD"}
        row.update({field: "controlled-evidence-reference" for field in REQUIRED})
        row["manufacturing_site"] = "TBD"
        result = audit_bom_provenance(self._write([row]))
        self.assertEqual(result["hold_count"], 1)


if __name__ == "__main__":
    unittest.main(verbosity=2)
