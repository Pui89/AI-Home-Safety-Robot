"""Static contract tests for the Rev X1 FreeCAD macro.

These tests validate source-level safeguards only; they do not execute FreeCAD.
"""
from pathlib import Path
import unittest

MACRO = Path(__file__).parents[1] / "cad/ai_home_rev_x1_freecad/AI_HOME_REV_X1_NATIVE_FOUNDATION.FCMacro"


class RevX1MacroContractTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.source = MACRO.read_text(encoding="utf-8")
        cls.compact = "".join(cls.source.split())

    def test_macro_is_valid_python_syntax(self):
        compile(self.source, str(MACRO), "exec")

    def test_provisional_dimensions_are_explicit(self):
        for token in ("270.0", "320.0", "304.0"):
            self.assertIn(token, self.source)

    def test_manufacturing_release_is_explicitly_held(self):
        self.assertIn('HOLD="HOLD_NOT_FOR_MANUFACTURE"', self.compact)
        self.assertIn('root.addProperty("App::PropertyBool","ManufacturingApproved","PUI89")', self.compact)
        self.assertIn("root.ManufacturingApproved=False", self.compact)
        self.assertIn('"manufacturing_approved":False', self.compact)

    def test_reference_envelope_is_not_misrepresented_as_chassis(self):
        self.assertIn("owner target envelope (not chassis)", self.source)
        self.assertIn("REFERENCE ONLY", self.source)
        self.assertIn('"assembly_constraints":"NOT CREATED', self.source)
        self.assertIn('reference.addObject(envelope)', self.source)

    def test_vendor_import_requires_complete_shared_provenance_evidence(self):
        gate_path=MACRO.parents[1] / "ai_home_rev_x1_cad_v0_2" / "component_provenance_gate.py"
        gate=gate_path.read_text(encoding="utf-8")
        for token in (
            '"manufacturer"', '"mpn"', '"country_of_origin"', '"step_sha256"',
            '"datasheet_evidence"', '"step_evidence"', '"origin_evidence"',
            '"ownership_evidence"', '"approval_evidence"', '"release_status"',
            '"transform_mm_deg"', '"APPROVED_FOR_CAD_ASSEMBLY"',
        ):
            self.assertIn(token, self.source)
        self.assertIn("verify_component_evidence(item,CAD_DIR,allow_test_fixtures=False)", self.compact)
        self.assertIn("digest.lower()==str(item[\"step_sha256\"]).lower()", self.compact)
        for token in ("manufacturer_datasheet","manufacturer_step","lot_country_of_origin",
                      "beneficial_ownership","founder_approval","PUI89 Founder",
                      "manufacturing_site","lot_or_serial","beneficial_owner_chain"):
            self.assertIn(token, gate)

    def test_vendor_path_and_transform_are_hardened(self):
        self.assertIn("os.path.commonpath", self.source)
        self.assertIn("STEP path must remain inside CAD directory", self.source)
        self.assertIn("math.isfinite(v)", self.source)
        self.assertIn("Duplicate component id", self.source)

    def test_country_of_origin_variants_are_rejected(self):
        gate=(MACRO.parents[1] / "ai_home_rev_x1_cad_v0_2" / "component_provenance_gate.py").read_text(encoding="utf-8")
        self.assertIn("def prohibited_origin(value):", gate)
        self.assertIn('"china" in n', gate)
        self.assertIn('"prc" in n', gate)
        self.assertIn('"chn" in n', gate)


if __name__ == "__main__":
    unittest.main()
