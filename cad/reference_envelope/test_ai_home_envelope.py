import unittest
from ai_home_envelope import build_reference_envelope, validate_shape
class TestEnvelope(unittest.TestCase):
 def test_envelope_is_valid_and_matches_controlled_dimensions(self):
  _,shape=build_reference_envelope(); r=validate_shape(shape)
  self.assertTrue(r["valid_solid"]); self.assertEqual(r["solid_count"],1)
  self.assertAlmostEqual(r["width_mm"],270); self.assertAlmostEqual(r["depth_mm"],320)
  self.assertAlmostEqual(r["height_mm"],304); self.assertAlmostEqual(r["floor_datum_z_min_mm"],0)
if __name__=="__main__": unittest.main(verbosity=2)
