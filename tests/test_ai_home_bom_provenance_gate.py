"""Contract tests for the fail-closed AI HOME BOM provenance screen."""
import csv
import tempfile
import unittest
from pathlib import Path

from tools.ai_home_bom_provenance_gate import audit_bom_provenance, REQUIRED, BomInputError


class BomProvenanceGateTests(unittest.TestCase):
    def _write(self, rows, fields=None):
        handle = tempfile.NamedTemporaryFile("w", encoding="utf-8", newline="", delete=False)
        columns = fields or ("line_id", *REQUIRED, "quantity", "status")
        writer = csv.DictWriter(handle, fieldnames=columns, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(rows)
        handle.close()
        self.addCleanup(Path(handle.name).unlink, missing_ok=True)
        return handle.name

    def _complete_row(self):
        row = {"line_id": "P1-X", "status": "HOLD", "quantity": "1"}
        row.update({field: "verified-reference-001" for field in REQUIRED})
        row["actual_country_of_origin"] = "Malaysia"
        row["manufacturing_site"] = "Penang, Malaysia"
        row["ownership_and_subtier_evidence"] = "evidence-register-ref-001"
        return row

    def test_current_28_line_bom_remains_hold(self):
        root = Path(__file__).resolve().parents[1]
        result = audit_bom_provenance(root / "engineering/prototype-1/PROTOTYPE_1_PREMIUM_NON_CHINA_BOM.csv")
        self.assertEqual(result["line_count"], 28)
        self.assertEqual(result["hold_count"], 28)
        self.assertEqual(result["human_review_count"], 0)
        self.assertFalse(result["auto_approval"])
        self.assertFalse(result["supplier_approval"])

    def test_complete_fields_are_not_supplier_or_zcor6_approval(self):
        result = audit_bom_provenance(self._write([self._complete_row()]))
        self.assertEqual(result["human_review_count"], 1)
        self.assertEqual(
            result["rows"][0]["disposition"],
            "COMPLETE_FIELDS_REQUIRES_HUMAN_ZCOR6_REVIEW",
        )
        self.assertTrue(result["human_zcor6_review_required"])
        self.assertFalse(result["auto_approval"])
        self.assertFalse(result["supplier_approval"])

    def test_china_origin_is_rejected(self):
        row = self._complete_row()
        row["actual_country_of_origin"] = "China"
        result = audit_bom_provenance(self._write([row]))
        self.assertEqual(result["reject_count"], 1)
        self.assertEqual(result["hold_count"], 0)

    def test_hong_kong_and_macao_are_rejected_as_origin(self):
        for country in ("Hong Kong", "HK", "Macao", "Macau", "MO"):
            with self.subTest(country=country):
                row = self._complete_row()
                row["actual_country_of_origin"] = country
                result = audit_bom_provenance(self._write([row]))
                self.assertEqual(result["reject_count"], 1)

    def test_china_control_in_ownership_chain_is_rejected(self):
        row = self._complete_row()
        row["ownership_and_subtier_evidence"] = "Parent beneficial owner: PRC-controlled entity"
        result = audit_bom_provenance(self._write([row]))
        self.assertEqual(result["reject_count"], 1)

    def test_explicit_non_china_statement_is_not_false_positive(self):
        row = self._complete_row()
        row["ownership_and_subtier_evidence"] = "Non-China ownership evidence reference"
        result = audit_bom_provenance(self._write([row]))
        self.assertEqual(result["reject_count"], 0)
        self.assertEqual(result["human_review_count"], 1)

    def test_unknown_site_or_placeholder_remains_hold(self):
        row = self._complete_row()
        row["manufacturing_site"] = "TBD"
        result = audit_bom_provenance(self._write([row]))
        self.assertEqual(result["hold_count"], 1)

    def test_duplicate_line_ids_are_held(self):
        row = self._complete_row()
        result = audit_bom_provenance(self._write([row, dict(row)]))
        self.assertTrue(result["duplicate_or_missing_line_ids"])
        self.assertEqual(result["hold_count"], 2)

    def test_duplicate_line_ids_ignore_case_and_whitespace(self):
        first = self._complete_row()
        second = self._complete_row()
        second["line_id"] = " p1-x "
        result = audit_bom_provenance(self._write([first, second]))
        self.assertTrue(result["duplicate_or_missing_line_ids"])
        self.assertEqual(result["hold_count"], 2)
        self.assertEqual(result["human_review_count"], 0)

    def test_malformed_schema_is_rejected(self):
        with self.assertRaises(BomInputError):
            audit_bom_provenance(self._write([self._complete_row()], fields=("line_id", "manufacturer")))


if __name__ == "__main__":
    unittest.main(verbosity=2)
