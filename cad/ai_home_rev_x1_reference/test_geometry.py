import json, shutil, subprocess, sys, tempfile, unittest
from pathlib import Path

SCRIPT = Path(__file__).with_name("build_ai_home_rev_x1_reference.py")
class TestAIHomeRevX1ReferenceGeometry(unittest.TestCase):
    def test_step_roundtrip_and_controlled_envelope(self):
        with tempfile.TemporaryDirectory() as tmp:
            cad_root = Path(tmp) / "cad"
            target_dir = cad_root / "ai_home_rev_x1_reference"
            target_dir.mkdir(parents=True)
            target = target_dir / SCRIPT.name
            shutil.copy2(SCRIPT.parents[1] / "AI_HOME_MASTER_ENVELOPE.json", cad_root / "AI_HOME_MASTER_ENVELOPE.json")
            shutil.copy2(SCRIPT, target)
            run = subprocess.run([sys.executable, str(target)], check=False, capture_output=True, text=True)
            self.assertEqual(run.returncode, 0, run.stdout + run.stderr)
            report = json.loads((target_dir / "GEOMETRY_VALIDATION.json").read_text())
            expected = {"width_x_mm": 270.0, "depth_y_mm": 320.0, "height_z_mm": 304.0}
            self.assertEqual(report["provisional_owner_target_mm"], expected)
            self.assertEqual(report["step_roundtrip_bbox_mm"], expected)
            self.assertEqual(report["solid_count"], 1)
            self.assertTrue(report["geometry_valid"])
            self.assertEqual(report["datum_check"], "PASS")
            self.assertEqual(report["release"], "HOLD_NOT_FOR_MANUFACTURE")

if __name__ == "__main__":
    unittest.main(verbosity=2)
