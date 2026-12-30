"""Tests for the fail-closed integrated engineering release-gate audit."""
from __future__ import annotations

import csv
import importlib.util
from pathlib import Path
import tempfile
import unittest

MODULE_PATH = (
    Path(__file__).parents[1]
    / "engineering/one-person-build/audit_integrated_release_gates.py"
)
SPEC = importlib.util.spec_from_file_location("integrated_release_gate_audit", MODULE_PATH)
AUDIT = importlib.util.module_from_spec(SPEC)
assert SPEC and SPEC.loader
SPEC.loader.exec_module(AUDIT)

FIELDS = [
    "gate_id", "workstream", "required_evidence", "verification_method",
    "acceptance_rule", "status", "evidence_ref", "release_effect",
]
DIGEST = "a" * 64


def gate_row(**overrides):
    row = {
        "gate_id": "G01",
        "workstream": "CAD source and dimensions",
        "required_evidence": "Controlled native CAD source",
        "verification_method": "Rebuild and inspect source",
        "acceptance_rule": "Reproducible and approved",
        "status": "HOLD",
        "evidence_ref": "",
        "release_effect": "Block CAD release",
    }
    row.update(overrides)
    return row


class IntegratedReleaseGateAuditTests(unittest.TestCase):
    def audit_rows(self, rows):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "gate_matrix.csv"
            with path.open("w", newline="", encoding="utf-8") as stream:
                writer = csv.DictWriter(stream, fieldnames=FIELDS)
                writer.writeheader()
                writer.writerows(rows)
            return AUDIT.audit(path)

    def test_hold_gate_is_reported_as_blocker(self):
        result = self.audit_rows([gate_row()])
        self.assertEqual("HOLD", result["status"])
        self.assertEqual(1, result["gate_count"])
        self.assertEqual(0, result["closed_gate_count"])
        self.assertTrue(any("status=HOLD" in item for item in result["blockers"]))

    def test_pass_requires_https_evidence_with_sha256_fragment(self):
        row = gate_row(
            status="PASS",
            evidence_ref=f"https://example.com/evidence.pdf#sha256={DIGEST}",
        )
        result = self.audit_rows([row])
        self.assertEqual("PASS_MATRIX_ONLY", result["status"])
        self.assertEqual(1, result["closed_gate_count"])

    def test_pass_without_evidence_is_blocked(self):
        result = self.audit_rows([gate_row(status="PASS")])
        self.assertTrue(any("PASS requires evidence_ref" in item for item in result["blockers"]))

    def test_pass_with_invalid_evidence_reference_is_blocked(self):
        for reference in (
            "http://example.com/file#sha256=" + DIGEST,
            "https://example.com/file",
            "https://user:password@example.com/file#sha256=" + DIGEST,
            "https://[malformed/file#sha256=" + DIGEST,
            "https://example.com:badport/file#sha256=" + DIGEST,
            "https://example .com/file#sha256=" + DIGEST,
        ):
            with self.subTest(reference=reference):
                row = gate_row(status="PASS", evidence_ref=reference)
                result = self.audit_rows([row])
                self.assertEqual("HOLD", result["status"])
                self.assertTrue(any("evidence_ref" in item for item in result["blockers"]))

    def test_duplicate_gate_ids_are_blocked(self):
        result = self.audit_rows([gate_row(), gate_row(workstream="Duplicate")])
        self.assertTrue(any("missing/duplicate gate_id" in item for item in result["blockers"]))

    def test_required_gate_fields_cannot_be_blank(self):
        row = gate_row(acceptance_rule="")
        result = self.audit_rows([row])
        self.assertTrue(any("acceptance_rule missing" in item for item in result["blockers"]))

    def test_duplicate_csv_headers_are_rejected(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "duplicate_headers.csv"
            path.write_text(
                ",".join(FIELDS + ["gate_id"]) + "\n",
                encoding="utf-8",
            )
            with self.assertRaisesRegex(ValueError, "Duplicate columns"):
                AUDIT.audit(path)

    def test_malformed_csv_column_counts_are_rejected(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "malformed.csv"
            path.write_text(
                ",".join(FIELDS) + "\n" +
                "G01,CAD,evidence,verify,acceptance,HOLD,,block,EXTRA\n",
                encoding="utf-8",
            )
            with self.assertRaisesRegex(ValueError, "column count mismatch"):
                AUDIT.audit(path)

    def test_current_repository_matrix_remains_fail_closed(self):
        matrix = MODULE_PATH.with_name("AI_HOME_INTEGRATED_RELEASE_GATE_MATRIX.csv")
        result = AUDIT.audit(matrix)
        self.assertEqual("HOLD", result["status"])
        self.assertEqual(13, result["gate_count"])
        self.assertEqual(0, result["closed_gate_count"])
        self.assertGreater(result["blocker_count"], 0)

    def test_blank_or_whitespace_padded_headers_are_rejected(self):
        for header in ("", " gate_id"):
            with self.subTest(header=header), tempfile.TemporaryDirectory() as directory:
                path = Path(directory) / "bad_headers.csv"
                headers = list(FIELDS)
                headers[0] = header
                path.write_text(",".join(headers) + "\\n", encoding="utf-8")
                with self.assertRaisesRegex(ValueError, "Blank or whitespace-padded"):
                    AUDIT.audit(path)

    def test_empty_gate_matrix_is_rejected(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "empty.csv"
            path.write_text(",".join(FIELDS) + "\n", encoding="utf-8")
            with self.assertRaises(ValueError):
                AUDIT.audit(path)


if __name__ == "__main__":
    unittest.main()
