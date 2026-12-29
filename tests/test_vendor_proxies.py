import unittest
from pathlib import Path
from cadquery import importers
ROOT=Path(__file__).resolve().parents[1]
class TestVendorDimensionProxies(unittest.TestCase):
 def test_proxy_step_solids_valid(self):
  sh=importers.importStep(str(ROOT/'cad/P89_AI_HOME_VENDOR_DIMENSION_PROXIES_COMPOUND.step'))
  solids=sh.solids().vals();self.assertEqual(len(solids),5);self.assertTrue(all(s.isValid() for s in solids))
 def test_hokuyo_published_envelope(self):
  sh=importers.importStep(str(ROOT/'cad/P89_AI_HOME_VENDOR_DIMENSION_PROXIES_COMPOUND.step'))
  b=sh.solids().vals()[0].BoundingBox()
  self.assertAlmostEqual(b.xlen,50,places=2);self.assertAlmostEqual(b.ylen,50,places=2);self.assertAlmostEqual(b.zlen,70,places=2)
 def test_sick_published_envelope(self):
  sh=importers.importStep(str(ROOT/'cad/P89_AI_HOME_VENDOR_DIMENSION_PROXIES_COMPOUND.step'))
  b=sh.solids().vals()[1].BoundingBox()
  self.assertAlmostEqual(b.xlen,60,places=2);self.assertAlmostEqual(b.ylen,60,places=2);self.assertAlmostEqual(b.zlen,86,places=2)
if __name__=='__main__':unittest.main(verbosity=2)
