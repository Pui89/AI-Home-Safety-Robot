"""Compile the provisional SCAD envelope and verify exported mesh geometry."""
import importlib.util
import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path

SCAD = (
    Path(__file__).parents[1]
    / "cad/ai_home_rev_x1_reference/AI_HOME_REV_X1_PROVISIONAL_ENVELOPE.scad"
)


class RevX1OpenSCADMeshTests(unittest.TestCase):
    def test_openscad_envelope_mesh_bounds_and_watertightness(self):
        openscad = shutil.which("openscad")
        if not openscad:
            self.skipTest("OpenSCAD CLI not installed")
        if importlib.util.find_spec("trimesh") is None:
            self.skipTest("trimesh is not installed")

        import trimesh

        with tempfile.TemporaryDirectory() as temp_dir:
            output = Path(temp_dir) / "provisional-envelope.stl"
            result = subprocess.run(
                [openscad, "-o", str(output), str(SCAD)],
                capture_output=True,
                text=True,
                check=False,
            )
            self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
            self.assertTrue(output.exists())
            self.assertGreater(output.stat().st_size, 0)

            mesh = trimesh.load(str(output), force="mesh")
            self.assertTrue(mesh.is_watertight)
            self.assertEqual(len(mesh.split(only_watertight=False)), 1)
            for actual, expected in zip(mesh.extents, [270.0, 320.0, 304.0]):
                self.assertAlmostEqual(float(actual), expected, delta=1e-5)
            for actual, expected in zip(mesh.bounds[0], [-135.0, -160.0, 0.0]):
                self.assertAlmostEqual(float(actual), expected, delta=1e-5)
            for actual, expected in zip(mesh.bounds[1], [135.0, 160.0, 304.0]):
                self.assertAlmostEqual(float(actual), expected, delta=1e-5)
            self.assertAlmostEqual(float(mesh.volume), 270 * 320 * 304, delta=1e-3)


if __name__ == "__main__":
    unittest.main()
