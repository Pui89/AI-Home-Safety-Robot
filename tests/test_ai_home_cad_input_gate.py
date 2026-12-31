"""Contract tests for CAD input evidence closure; no geometry is fabricated."""
import csv
import hashlib
import tempfile
import unittest
from pathlib import Path

from tools.ai_home_cad_input_gate import (
    EVIDENCE_FIELDS, REQUIRED_COLUMNS, audit_cad_input_closure, CADInputError,
)


class CadInputGateTests(unittest.TestCase):
    def _package(self):
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        root = Path(temporary.name)
        register_dir = root / "cad" / "ai_home_v0_2"
        evidence_dir = root / "evidence" / "cad"
        register_dir.mkdir(parents=True)
        evidence_dir.mkdir(parents=True)
        fields = sorted(REQUIRED_COLUMNS)
        rows = []
        for index in range(1, 14):
            evidence = evidence_dir / f"input-{index:03d}.txt"
            evidence.write_text(f"controlled synthetic evidence {index}", encoding="utf-8")
            digest = hashlib.sha256(evidence.read_bytes()).hexdigest()
            rows.append({
                "input_id": f"AIH-IN-{index:03d}",
                "subsystem": "TEST ONLY",
                "required_input": "synthetic test input",
                "minimum_evidence": "synthetic test evidence",
                "required_output": "test output",
                "blocking_gate": "TEST",
                "status": "CLOSED",
                "notes": "SYNTHETIC TEST ONLY",
                "evidence_uri": f"repo://evidence/cad/{evidence.name}",
                "evidence_sha256": digest,
                "reviewer": "TEST REVIEWER",
                "approval_date": "2026-12-31",
                "approved_interface_ref": f"TEST-IF-{index:03d}",
            })
        register = register_dir / "CAD_INPUT_CLOSURE_REGISTER.csv"
        self._write(register, fields, rows)
        return register, rows

    def _write(self, path, fields, rows):
        with path.open("w", encoding="utf-8", newline="") as stream:
            writer = csv.DictWriter(stream, fieldnames=fields)
            writer.writeheader()
            writer.writerows(rows)

    def test_canonical_13_inputs_remain_hold(self):
        root = Path(__file__).resolve().parents[1]
        result = audit_cad_input_closure(root / "cad/ai_home_v0_2/CAD_INPUT_CLOSURE_REGISTER.csv")
        self.assertEqual(result["row_count"], 13)
        self.assertEqual(result["state"], "HOLD")
        self.assertFalse(result["eligible_for_engineering_review"])
        self.assertFalse(result["physical_geometry_verified"])
        self.assertFalse(result["engineering_gate_closed"])

    def test_local_fixture_hashes_are_verified_but_review_is_still_required(self):
        register, _ = self._package()
        result = audit_cad_input_closure(register)
        self.assertEqual(result["state"], "READY_FOR_INDEPENDENT_REVIEW_ONLY")
        self.assertTrue(result["hashes_verified"])
        self.assertFalse(result["physical_geometry_verified"])
        self.assertFalse(result["engineering_gate_closed"])
        self.assertFalse(result["auto_approval"])

    def test_mismatched_hash_is_held(self):
        register, rows = self._package()
        rows[0]["evidence_sha256"] = "a" * 64
        self._write(register, sorted(REQUIRED_COLUMNS), rows)
        result = audit_cad_input_closure(register)
        self.assertEqual(result["state"], "HOLD")
        self.assertIn("evidence_sha256_mismatch", result["rows"][0]["missing"])

    def test_path_traversal_is_held(self):
        register, rows = self._package()
        rows[0]["evidence_uri"] = "repo://../outside.txt"
        self._write(register, sorted(REQUIRED_COLUMNS), rows)
        result = audit_cad_input_closure(register)
        self.assertIn("evidence_uri_path_is_unsafe", result["rows"][0]["missing"])

    def test_remote_reference_is_not_mistaken_for_verified_hash(self):
        register, rows = self._package()
        rows[0]["evidence_uri"] = "https://example.invalid/evidence.pdf"
        self._write(register, sorted(REQUIRED_COLUMNS), rows)
        result = audit_cad_input_closure(register)
        self.assertIn(
            "evidence_uri_must_be_repo_local_for_hash_verification",
            result["rows"][0]["missing"],
        )

    def test_invalid_approval_date_is_held(self):
        register, rows = self._package()
        rows[0]["approval_date"] = "31-12-2026"
        self._write(register, sorted(REQUIRED_COLUMNS), rows)
        result = audit_cad_input_closure(register)
        self.assertIn("approval_date_invalid", result["rows"][0]["missing"])

    def test_duplicate_input_ids_are_held(self):
        register, rows = self._package()
        rows[1]["input_id"] = rows[0]["input_id"]
        self._write(register, sorted(REQUIRED_COLUMNS), rows)
        result = audit_cad_input_closure(register)
        self.assertTrue(result["duplicate_or_missing_ids"])
        self.assertEqual(result["state"], "HOLD")

    def test_malformed_register_schema_is_rejected(self):
        with tempfile.TemporaryDirectory() as tmp:
            register = Path(tmp) / "CAD_INPUT_CLOSURE_REGISTER.csv"
            register.write_text("input_id,status\nAIH-IN-001,CLOSED\n", encoding="utf-8")
            with self.assertRaises(CADInputError):
                audit_cad_input_closure(register)


if __name__ == "__main__":
    unittest.main(verbosity=2)
