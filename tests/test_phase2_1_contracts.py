import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class Phase21Contracts(unittest.TestCase):
    def test_macro_requires_four_wheels(self):
        source = (ROOT / "tools" / "build_native_assembly.FCMacro").read_text(encoding="utf-8")
        self.assertIn("EXPECTED_PARTS, EXPECTED_WHEELS = 20, 4", source)
        self.assertIn("len(wheel_files) != EXPECTED_WHEELS", source)

    def test_macro_fails_on_envelope_mismatch(self):
        source = (ROOT / "tools" / "build_native_assembly.FCMacro").read_text(encoding="utf-8")
        self.assertIn("Envelope mismatch", source)

    def test_macro_does_not_claim_freecad_tested(self):
        source = (ROOT / "tools" / "build_native_assembly.FCMacro").read_text(encoding="utf-8")
        self.assertIn("Requires actual FreeCAD execution", source)

    def test_rev_x2_not_repaired_by_guess(self):
        source = (ROOT / "tools" / "build_native_assembly.FCMacro").read_text(encoding="utf-8")
        self.assertIn("does not invent or repair geometry", source)

    def test_validator_uses_r04_asset_root(self):
        source = (ROOT / "tools" / "validate_phase2_1_cad_package.py").read_text(encoding="utf-8")
        self.assertIn('CAD_ROOT = REPO_ROOT / "cad" / "r04_reproduction"', source)
        self.assertIn('PARTS = CAD_ROOT / "cad" / "parts"', source)
        self.assertIn('MASTER = STEPS / "PUI89_AI_HOME_MASTER_COMPOUND_R04.step"', source)

    def test_validator_keeps_four_wheel_and_envelope_gates(self):
        source = (ROOT / "tools" / "validate_phase2_1_cad_package.py").read_text(encoding="utf-8")
        self.assertIn("EXPECTED_WHEELS = 4", source)
        self.assertIn("EXPECTED_BBOX_MM = [270.0, 320.0, 304.0]", source)
        self.assertIn("len(wheels) != EXPECTED_WHEELS", source)

    def test_validator_reports_physical_limits(self):
        source = (ROOT / "tools" / "validate_phase2_1_cad_package.py").read_text(encoding="utf-8")
        self.assertIn("FreeCAD runtime required", source)
        self.assertIn("No FEA, mass/CoG, physical EVT", source)


if __name__ == "__main__":
    unittest.main()
