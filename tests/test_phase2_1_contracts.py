import unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
class Phase21Contracts(unittest.TestCase):
 def test_macro_requires_four_wheels(self):
  s=(ROOT/"tools"/"build_native_assembly.FCMacro").read_text()
  self.assertIn("EXPECTED_PARTS, EXPECTED_WHEELS = 20, 4",s)
  self.assertIn("len(wheel_files) != EXPECTED_WHEELS",s)
 def test_macro_fails_on_envelope_mismatch(self):
  s=(ROOT/"tools"/"build_native_assembly.FCMacro").read_text()
  self.assertIn("Envelope mismatch",s)
 def test_macro_does_not_claim_freecad_tested(self):
  s=(ROOT/"tools"/"build_native_assembly.FCMacro").read_text()
  self.assertIn("Requires actual FreeCAD execution",s)
 def test_rev_x2_not_repaired_by_guess(self):
  s=(ROOT/"tools"/"build_native_assembly.FCMacro").read_text()
  self.assertIn("does not invent or repair geometry",s)
if __name__=="__main__": unittest.main()
