"""Structural audit of the AI HOME requirement-to-test traceability register."""
from pathlib import Path
import re
import unittest

ROOT = Path(__file__).resolve().parents[1]
REGISTER = ROOT / "docs" / "AI_HOME_SOFTWARE_TRACEABILITY_FAST_TRACK_2026-12-31.md"
EXPECTED_IDS = {f"HOME-REQ-{number:03d}" for number in range(1, 14)}


class RequirementTraceabilityTests(unittest.TestCase):
    def test_register_covers_each_requirement_exactly_once(self):
        text = REGISTER.read_text(encoding="utf-8")
        rows = [line for line in text.splitlines() if line.startswith("| HOME-REQ-")]
        ids = [line.split("|", 2)[1].strip() for line in rows]
        self.assertEqual(set(ids), EXPECTED_IDS)
        self.assertEqual(len(ids), len(EXPECTED_IDS))

    def test_explicit_source_and_test_paths_exist(self):
        text = REGISTER.read_text(encoding="utf-8")
        referenced = re.findall(r"`((?:src|tests)/[A-Za-z0-9_./-]+\.py)`", text)
        self.assertTrue(referenced, "register_must_contain_explicit_python_paths")
        for relative in referenced:
            with self.subTest(path=relative):
                path = ROOT / relative
                self.assertTrue(path.is_file(), f"traceability_path_missing:{relative}")
                if relative.startswith("tests/"):
                    contents = path.read_text(encoding="utf-8")
                    self.assertIn("def test_", contents,
                                  f"test_file_has_no_test_methods:{relative}")

    def test_requirement_rows_have_structural_columns(self):
        rows = [line for line in REGISTER.read_text(encoding="utf-8").splitlines()
                if line.startswith("| HOME-REQ-")]
        for row in rows:
            with self.subTest(row=row):
                self.assertGreaterEqual(len(row.strip("|").split("|")), 4)


if __name__ == "__main__":
    unittest.main()
