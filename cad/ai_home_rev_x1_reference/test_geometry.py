import hashlib, json, shutil, subprocess, sys, tempfile, unittest
from pathlib import Path

SCRIPT = Path(__file__).with_name("build_ai_home_rev_x1_reference.py")
class TestAIHomeRevX1ReferenceGeometry(unittest.TestCase):
    def test_step_roundtrip_and_controlled_envelope(self):
        with tempfile.TemporaryDirectory() as tmp:
            target = Path(tmp) / SCRIPT.name
            shutil.copy2(SCRIPT, target)
            run = subprocess.run([sys.executable, str(target)], check=False, capture_output=True, text=True)
            self.assertEqual(run.returncode, 0, run.stdout + run.stderr)
            report = json.loads((Path(tmp) / "GEOMETRY_VALIDATION.json").read_text())
            expected = {"width_x_mm": 270.0, "depth_y_mm": 320.0, "height_z_mm": 304.0}
            self.assertEqual(report["provisional_owner_target_mm"], expected)
            self.assertEqual(report["step_roundtrip_bbox_mm"], expected)
            self.assertEqual(report["solid_count"], 1)
            self.assertTrue(report["geometry_valid"])
            self.assertEqual(report["datum_check"], "PASS")
            self.assertEqual(report["release"], "HOLD_NOT_FOR_MANUFACTURE")
            step_path = Path(tmp) / "AI_HOME_REV_X1_PROVISIONAL_ENVELOPE_REFERENCE_ONLY.step"
            self.assertTrue(step_path.is_file(), "STEP artifact was not generated")
            self.assertGreater(step_path.stat().st_size, 0, "STEP artifact is empty")
            actual_sha = hashlib.sha256(step_path.read_bytes()).hexdigest()
            self.assertEqual(report["step_sha256"], actual_sha)
            self.assertIn("chassis", report["not_represented"])
            self.assertIn("interference", report["not_verified"])

if __name__ == "__main__":
    unittest.main(verbosity=2)
