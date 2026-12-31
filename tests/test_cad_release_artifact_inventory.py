"""Tests for the fail-closed AI HOME release artifact inventory."""
import importlib.util
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
AUDIT_PATH = ROOT / "cad" / "ai_home_v0_2" / "audit_cad_release_artifacts.py"
SPEC = importlib.util.spec_from_file_location("ai_home_release_artifact_audit", AUDIT_PATH)
AUDIT = importlib.util.module_from_spec(SPEC)
assert SPEC and SPEC.loader
SPEC.loader.exec_module(AUDIT)


class CADReleaseArtifactInventoryTests(unittest.TestCase):
    def test_inventory_never_declares_manufacturing_release_ready(self):
        report = AUDIT.inventory()
        self.assertEqual(report["schema"], "pui89.ai-home.cad-release-artifact-inventory.v1")
        self.assertFalse(report["release_ready"])
        self.assertIn(report["status"], ("HOLD", "PRESENT_REQUIRES_TECHNICAL_VALIDATION"))
        for name, result in report["categories"].items():
            self.assertEqual(result["count"], len(result["files"]), name)
            if result["count"] == 0:
                self.assertIn(name, report["missing_categories"])
        if report["missing_categories"]:
            self.assertEqual(report["status"], "HOLD")

    def test_complete_file_presence_still_requires_technical_validation(self):
        original_root = AUDIT.ROOT
        try:
            with tempfile.TemporaryDirectory() as temp:
                root = Path(temp)
                for folder in ("cad", "electronics", "engineering"):
                    (root / folder).mkdir()
                samples = {
                    "cad/master.FCStd": b"test-fixture-only",
                    "cad/assembly.step": b"test-fixture-only",
                    "cad/assembly.stl": b"test-fixture-only",
                    "cad/drawing.dxf": b"test-fixture-only",
                    "cad/drawing.pdf": b"test-fixture-only",
                    "electronics/main.kicad_sch": b"test-fixture-only",
                    "electronics/main.kicad_pcb": b"test-fixture-only",
                }
                for relative, content in samples.items():
                    target = root / relative
                    target.parent.mkdir(parents=True, exist_ok=True)
                    target.write_bytes(content)
                AUDIT.ROOT = root
                report = AUDIT.inventory()
                self.assertEqual(report["status"], "PRESENT_REQUIRES_TECHNICAL_VALIDATION")
                self.assertFalse(report["release_ready"])
                self.assertEqual(report["missing_categories"], [])
                self.assertTrue(all(x["count"] == 1 for x in report["categories"].values()))
        finally:
            AUDIT.ROOT = original_root

    def test_cli_exit_code_matches_hold_or_presence_status(self):
        run = subprocess.run([sys.executable, str(AUDIT_PATH)], cwd=ROOT,
                             capture_output=True, text=True, check=False)
        report = json.loads(run.stdout)
        expected = 2 if report["missing_categories"] else 0
        self.assertEqual(run.returncode, expected, run.stdout + run.stderr)
        self.assertFalse(report["release_ready"])
        self.assertTrue(report["limitations"])


if __name__ == "__main__":
    unittest.main(verbosity=2)
