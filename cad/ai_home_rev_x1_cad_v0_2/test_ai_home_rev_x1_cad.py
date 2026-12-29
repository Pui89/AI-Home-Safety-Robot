import json
import unittest
from pathlib import Path
from cadquery import importers

ROOT = Path(__file__).resolve().parent
OUT = ROOT / "output"

class AIHomeRevX1CadTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.report = json.loads((OUT / "AI_HOME_REV_X1_CAD_VALIDATION_REPORT.json").read_text())
        cls.step = importers.importStep(str(OUT / "AI_HOME_REV_X1_OWNER_TARGET_ENVELOPE_REFERENCE_ONLY.step"))
        cls.solids = cls.step.solids().vals()

    def test_step_contains_exactly_one_valid_solid(self):
        self.assertEqual(len(self.solids), 1)
        self.assertTrue(self.solids[0].isValid())

    def test_bounding_box_matches_controlled_owner_target(self):
        bb = self.solids[0].BoundingBox()
        self.assertAlmostEqual(bb.xlen, 270.0, places=6)
        self.assertAlmostEqual(bb.ylen, 320.0, places=6)
        self.assertAlmostEqual(bb.zlen, 304.0, places=6)

    def test_global_datums_are_correct(self):
        bb = self.solids[0].BoundingBox()
        self.assertAlmostEqual(bb.xmin, -135.0, places=6)
        self.assertAlmostEqual(bb.ymin, -160.0, places=6)
        self.assertAlmostEqual(bb.zmin, 0.0, places=6)

    def test_volume_matches_exact_bounding_envelope(self):
        self.assertAlmostEqual(self.solids[0].Volume(), 270*320*304, places=3)

    def test_step_hash_matches_report(self):
        import hashlib
        data = (OUT / "AI_HOME_REV_X1_OWNER_TARGET_ENVELOPE_REFERENCE_ONLY.step").read_bytes()
        self.assertEqual(hashlib.sha256(data).hexdigest(), self.report["step_sha256"])

    def test_svg_drawing_exists_and_states_release_boundary(self):
        svg = (OUT / "AI_HOME_REV_X1_OWNER_TARGET_ENVELOPE_ORTHOGRAPHIC_REFERENCE.svg").read_text()
        self.assertIn("W = 270", svg)
        self.assertIn("D = 320", svg)
        self.assertIn("H = 304", svg)
        self.assertIn("NOT FOR MANUFACTURE", svg)

    def test_report_keeps_native_freecad_status_honest(self):
        self.assertEqual(self.report["native_freecad_fcstd"], "NOT_GENERATED_IN_THIS_RUNTIME_FREECAD_NOT_INSTALLED")

    def test_report_does_not_claim_component_geometry(self):
        for name in ("chassis","wheels","motors","gearboxes","battery","compute","sensors","wiring"):
            self.assertIn(name, self.report["not_represented"])

    def test_release_remains_hold(self):
        self.assertEqual(self.report["release"], "HOLD_NOT_FOR_MANUFACTURE")

if __name__ == "__main__":
    unittest.main(verbosity=2)
