"""Compile the provisional SCAD envelope and verify exported mesh geometry."""
import shutil
import subprocess
from pathlib import Path
import pytest

SCAD = Path(__file__).parents[1] / "cad/ai_home_rev_x1_reference/AI_HOME_REV_X1_PROVISIONAL_ENVELOPE.scad"

def test_openscad_envelope_mesh_bounds_and_watertightness(tmp_path):
    openscad = shutil.which("openscad")
    if not openscad:
        pytest.skip("OpenSCAD CLI not installed")
    trimesh = pytest.importorskip("trimesh")
    output = tmp_path / "provisional-envelope.stl"
    result = subprocess.run(
        [openscad, "-o", str(output), str(SCAD)],
        capture_output=True, text=True, check=False
    )
    assert result.returncode == 0, result.stdout + result.stderr
    assert output.exists() and output.stat().st_size > 0
    mesh = trimesh.load(str(output), force="mesh")
    assert mesh.is_watertight
    assert len(mesh.split(only_watertight=False)) == 1
    assert list(mesh.extents) == pytest.approx([270.0, 320.0, 304.0], abs=1e-5)
    assert list(mesh.bounds[0]) == pytest.approx([-135.0, -160.0, 0.0], abs=1e-5)
    assert list(mesh.bounds[1]) == pytest.approx([135.0, 160.0, 304.0], abs=1e-5)
    assert mesh.volume == pytest.approx(270*320*304, rel=1e-9)
