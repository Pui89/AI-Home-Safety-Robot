import os,unittest
from pathlib import Path
import cadquery as cq
from cadquery import importers
from tools.screening_calculator import drive_screen,ideal_stop
ROOT=Path(__file__).resolve().parents[1]
class TestCalculator(unittest.TestCase):
 def test_reference(self):
  f,t,p,r,w=drive_screen(6,.05,2,.3,.2,.05,.02,.8,1.5)
  self.assertAlmostEqual(f,5.318793,places=5);self.assertAlmostEqual(t,.26593965,places=6)
  self.assertAlmostEqual(p,.2493184,places=6);self.assertAlmostEqual(r,57.2958,places=3)
 def test_invalid_wheels(self):
  with self.assertRaises(ValueError):drive_screen(6,.05,3,.3,.2,.05,.02,.8,1.5)
 def test_invalid_efficiency(self):
  with self.assertRaises(ValueError):drive_screen(6,.05,2,.3,.2,.05,.02,0,1.5)
 def test_nan(self):
  with self.assertRaises(ValueError):drive_screen(float("nan"),.05,2,.3,.2,.05,.02,.8,1.5)
 def test_negative_grade(self):
  with self.assertRaises(ValueError):drive_screen(6,.05,2,.3,.2,-.01,.02,.8,1.5)
 def test_stop(self):
  a,d=ideal_stop(.3,1.0);self.assertAlmostEqual(a,.3);self.assertAlmostEqual(d,.15)
 def test_stop_zero_time(self):
  with self.assertRaises(ValueError):ideal_stop(.3,0)
 def test_assembly_step(self):
  p=ROOT/"cad/P89_AI_HOME_EVT_PACKAGING_CONCEPT.step"
  if not p.exists():self.skipTest("Generate STEP with tools/build_packaging_concept.py first")
  s=importers.importStep(str(p));solids=s.solids().vals()
  self.assertEqual(len(solids),14);self.assertTrue(all(x.isValid() for x in solids))
  b=s.val().BoundingBox();self.assertAlmostEqual(b.xlen,270,places=2);self.assertAlmostEqual(b.zlen,304,places=2)
 def test_envelope_step(self):
  p=ROOT/"cad/P89_AI_HOME_OUTER_ENVELOPE_REFERENCE.step"
  if not p.exists():self.skipTest("Generate STEP with tools/build_packaging_concept.py first")
  s=importers.importStep(str(p));b=s.val().BoundingBox()
  self.assertAlmostEqual(b.xlen,270,places=2);self.assertAlmostEqual(b.ylen,320,places=2);self.assertAlmostEqual(b.zlen,304,places=2)
if __name__=="__main__":unittest.main(verbosity=2)
