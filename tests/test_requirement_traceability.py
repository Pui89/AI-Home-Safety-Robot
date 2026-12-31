"""Semantic source-to-test reference audit for the AI HOME traceability register."""
from pathlib import Path
import re
import unittest

ROOT = Path(__file__).resolve().parents[1]
REGISTER = ROOT / "docs" / "AI_HOME_SOFTWARE_TRACEABILITY_FAST_TRACK_2026-12-31.md"
WORKFLOW = ROOT / ".github" / "workflows" / "ai-home-full-unit-tests.yml"
EXPECTED_IDS = {f"HOME-REQ-{number:03d}" for number in range(1, 14)}
TEST_REF = re.compile(r"(tests/[A-Za-z0-9_./-]+\.py)::(test_[A-Za-z0-9_]+)")


class RequirementTraceabilityTests(unittest.TestCase):
    def test_register_covers_each_requirement_exactly_once(self):
        text = REGISTER.read_text(encoding="utf-8").split(
            "## Machine-checkable requirement test mapping", 1
        )[0]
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
                self.assertTrue((ROOT / relative).is_file(),
                                f"traceability_path_missing:{relative}")

    def test_requirement_rows_have_structural_columns(self):
        text = REGISTER.read_text(encoding="utf-8").split(
            "## Machine-checkable requirement test mapping", 1
        )[0]
        rows = [line for line in text.splitlines() if line.startswith("| HOME-REQ-")]
        for row in rows:
            with self.subTest(row=row):
                self.assertGreaterEqual(len(row.strip("|").split("|")), 4)

    def test_requirement_test_mapping_resolves_each_named_test(self):
        text = REGISTER.read_text(encoding="utf-8")
        section = text.split("## Machine-checkable requirement test mapping", 1)
        self.assertEqual(len(section), 2, "machine_checkable_mapping_section_required")
        mapping_rows = [line for line in section[1].splitlines()
                        if line.startswith("| HOME-REQ-")]
        ids = [line.split("|", 2)[1].strip() for line in mapping_rows]
        self.assertEqual(set(ids), EXPECTED_IDS)
        self.assertEqual(len(ids), len(EXPECTED_IDS))
        for row in mapping_rows:
            req_id = row.split("|", 2)[1].strip()
            mapping = row.strip("|").split("|")[1].strip()
            with self.subTest(requirement=req_id):
                if mapping.startswith("NO_AUTOMATED_TEST"):
                    self.assertIn("physical", mapping.lower())
                    continue
                refs = TEST_REF.findall(mapping)
                self.assertTrue(refs, f"{req_id}_must_name_executable_tests")
                for relative, test_name in refs:
                    path = ROOT / relative
                    self.assertTrue(path.is_file(), f"test_path_missing:{relative}")
                    source = path.read_text(encoding="utf-8")
                    self.assertIsNotNone(re.search(rf"^\s*def {re.escape(test_name)}\(", source, re.MULTILINE), f"test_function_missing:{relative}::{test_name}")

    def test_ci_workflow_is_pinned_and_dependency_free(self):
        workflow = WORKFLOW.read_text(encoding="utf-8")
        self.assertIn("permissions:\n  contents: read", workflow)
        self.assertRegex(workflow, r"uses: actions/checkout@[0-9a-f]{40}")
        self.assertRegex(workflow, r"uses: actions/setup-python@[0-9a-f]{40}")
        self.assertIn("python -m unittest discover -s tests -v", workflow)
        self.assertIn("python -m compileall -q src pui89_models tools tests", workflow)
        self.assertNotRegex(workflow, r"(?i)\bpip\s+install\b")
        self.assertIn("docs/AI_HOME_SOFTWARE_TRACEABILITY_FAST_TRACK_2026-12-31.md", workflow)


if __name__ == "__main__":
    unittest.main()
