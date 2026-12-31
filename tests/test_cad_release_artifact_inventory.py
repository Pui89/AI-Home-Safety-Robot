"""Tests for the fail-closed AI HOME release artifact inventory."""
import importlib.util
import json
from pathlib import Path
import subprocess
import sys
import unittest

ROOT = Path(__file__).resolve().parents[1]
AUDIT_PATH = ROOT / "cad" / "ai_home_v0_2" / "audit_cad_release_artifacts.py"
SPEC = importlib.util.spec_from_file_location("ai_home_release_artifact_audit", AUDIT_PATH)
AUDIT = importlib.util.module_from_spec(SPEC)
assert SPEC and SPEC.loader
SPEC.loader.exec_module(AUDIT)


class CADReleaseArtifactInventoryTests(unittest.TestCase):
    def test_current_repository_is_not_misrepresented_as_manufacturing_ready(self):
        report = AUDIT.inventory()
        self.assertEqual(report["schema"], "pui89.ai-home.cad-release-artifact-inventory.v1")
        self.assertFalse(report["release_ready"])
        self.assertEqual(report["status"], "HOLD")
        for name in ("native_freecad_master", "step_exports", "editable_2d_drawings",
                     "controlled_2d_pdfs", "kicad_schematic", "kicad_pcb"):
            with self.subTest(category=name):
                self.assertIn(name, report["missing_categories"])

    def test_cli_returns_hold_exit_code_and_machine_readable_report(self):
        run = subprocess.run([sys.executable, str(AUDIT_PATH)], cwd=ROOT,
                             capture_output=True, text=True, check=False)
        self.assertEqual(run.returncode, 2, run.stdout + run.stderr)
        report = json.loads(run.stdout)
        self.assertEqual(report["status"], "HOLD")
        self.assertFalse(report["release_ready"])
        self.assertGreater(len(report["missing_categories"]), 0)
        self.assertTrue(report["limitations"])


if __name__ == "__main__":
    unittest.main(verbosity=2)
