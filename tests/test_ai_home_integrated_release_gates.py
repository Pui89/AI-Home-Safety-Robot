import csv
import importlib.util
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

MODULE = Path(__file__).parents[1] / "engineering/one-person-build/audit_integrated_release_gates.py"
spec = importlib.util.spec_from_file_location("gate_audit", MODULE)
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)

FIELDS = [
    "gate_id", "workstream", "required_evidence", "verification_method",
    "acceptance_rule", "status", "evidence_ref", "release_effect",
    "current_evidence", "remaining_gap", "next_action",
]
VALID_REF = "https://example.org/evidence.pdf#sha256=" + ("a" * 64)


class IntegratedGateAuditTests(unittest.TestCase):
    def write(self, rows):
        handle = tempfile.NamedTemporaryFile(
            "w", newline="", encoding="utf-8", delete=False
        )
        writer = csv.DictWriter(handle, fieldnames=FIELDS)
        writer.writeheader()
        writer.writerows(rows)
        handle.close()
        self.addCleanup(Path(handle.name).unlink, missing_ok=True)
        return Path(handle.name)

    def row(self, **overrides):
        row = {field: "valid" for field in FIELDS}
        row.update({"gate_id": "G1", "status": "HOLD", "evidence_ref": "",
                    "current_evidence": "recorded", "remaining_gap": "open",
                    "next_action": "verify"})
        row.update(overrides)
        return row

    def test_current_matrix_rows_match_header_width(self):
        matrix = Path(__file__).parents[1] / (
            "engineering/one-person-build/AI_HOME_INTEGRATED_RELEASE_GATE_MATRIX.csv"
        )
        with matrix.open(newline="", encoding="utf-8-sig") as stream:
            rows = list(csv.reader(stream))
        self.assertEqual(rows[0], FIELDS)
        self.assertEqual(len(rows), 14)
        for line_number, row in enumerate(rows[1:], start=2):
            with self.subTest(line=line_number):
                self.assertEqual(len(row), len(FIELDS), row)

    def test_current_all_hold_matrix_fails_closed(self):
        matrix = Path(__file__).parents[1] / (
            "engineering/one-person-build/AI_HOME_INTEGRATED_RELEASE_GATE_MATRIX.csv"
        )
        result = mod.audit(matrix)
        self.assertEqual(result["status"], "HOLD")
        self.assertEqual(result["gate_count"], 13)
        self.assertEqual(result["closed_gate_count"], 0)
        self.assertEqual(result["partial_gate_count"], 6)
        self.assertGreater(result["blocker_count"], 0)

    def test_every_gate_has_evidence_gap_and_next_action(self):
        matrix = Path(__file__).parents[1] / (
            "engineering/one-person-build/AI_HOME_INTEGRATED_RELEASE_GATE_MATRIX.csv"
        )
        with matrix.open(newline="", encoding="utf-8-sig") as stream:
            rows = list(csv.DictReader(stream))
        self.assertEqual([row["gate_id"] for row in rows], [f"G{i:02d}" for i in range(1, 14)])
        for row in rows:
            with self.subTest(gate=row["gate_id"]):
                self.assertTrue(row["current_evidence"].strip())
                self.assertTrue(row["remaining_gap"].strip())
                self.assertTrue(row["next_action"].strip())
        self.assertEqual(sum(row["status"] in mod.PASS for row in rows), 0)
        self.assertEqual(sum(row["status"].startswith(mod.PARTIAL_PREFIX) for row in rows), 6)

    def test_partial_reference_evidence_never_counts_as_closed(self):
        result = mod.audit(self.write([self.row(status="PARTIAL_REFERENCE_ONLY")]))
        self.assertEqual(result["closed_gate_count"], 0)
        self.assertEqual(result["partial_gate_count"], 1)
        self.assertEqual(result["status"], "HOLD")

    def test_missing_gap_or_next_action_is_blocked(self):
        result = mod.audit(self.write([self.row(remaining_gap="")]))
        self.assertTrue(any("remaining_gap missing" in item for item in result["blockers"]))

    def test_pass_without_evidence_is_blocked(self):
        result = mod.audit(self.write([self.row(status="PASS", evidence_ref="")]))
        self.assertTrue(any("PASS requires evidence_ref" in item for item in result["blockers"]))

    def test_malformed_digest_is_blocked(self):
        bad_ref = "https://example.org/evidence.pdf#sha256=abc"
        result = mod.audit(self.write([self.row(status="PASS", evidence_ref=bad_ref)]))
        self.assertTrue(any("full SHA-256" in item for item in result["blockers"]))

    def test_non_https_evidence_is_blocked(self):
        bad_ref = "http://example.org/evidence.pdf#sha256=" + ("a" * 64)
        result = mod.audit(self.write([self.row(status="PASS", evidence_ref=bad_ref)]))
        self.assertTrue(any("HTTPS" in item for item in result["blockers"]))

    def test_unknown_status_is_blocked(self):
        result = mod.audit(self.write([self.row(status="UNKNOWN")]))
        self.assertEqual(result["status"], "HOLD")

    def test_duplicate_gate_id_is_blocked(self):
        result = mod.audit(self.write([self.row(), self.row()]))
        self.assertTrue(any("duplicate gate_id" in item for item in result["blockers"]))

    def test_valid_digest_clears_register_only(self):
        result = mod.audit(self.write([self.row(status="PASS", evidence_ref=VALID_REF)]))
        self.assertEqual(result["status"], "PASS_MATRIX_ONLY")
        self.assertIn("does not fetch evidence", result["limitation"])

    def test_cli_returns_hold_exit_code_for_open_release_matrix(self):
        matrix = Path(__file__).parents[1] / (
            "engineering/one-person-build/AI_HOME_INTEGRATED_RELEASE_GATE_MATRIX.csv"
        )
        completed = subprocess.run(
            [sys.executable, str(MODULE), "--matrix", str(matrix)],
            capture_output=True, text=True, check=False,
        )
        self.assertEqual(completed.returncode, 2)
        report = json.loads(completed.stdout)
        self.assertEqual(report["status"], "HOLD")
        self.assertEqual(report["gate_count"], 13)


if __name__ == "__main__":
    unittest.main()
