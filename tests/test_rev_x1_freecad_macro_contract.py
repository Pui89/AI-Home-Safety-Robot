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

    def test_vendor_import_requires_traceability_and_origin_evidence(self):
        for token in (
            '"manufacturer"', '"mpn"', '"country_of_origin"', '"step_sha256"',
            '"datasheet_evidence"', '"origin_evidence"', '"ownership_evidence"', '"release_status"',
            '"transform_mm_deg"', '"APPROVED_FOR_CAD_ASSEMBLY"',
            '"china"', '"prc"', '"cn"',
        ):
            self.assertIn(token, self.source)
        self.assertIn("digest.lower()==str(item[\"step_sha256\"]).lower()", self.compact)
        self.assertIn("verify_evidence(item[\"datasheet_evidence\"]", self.compact)
        self.assertIn("verify_evidence(item[\"ownership_evidence\"]", self.compact)
        self.assertIn("len(item[\"origin_evidence\"])>0", self.compact)

    def test_vendor_path_and_transform_are_hardened(self):
        self.assertIn("os.path.commonpath", self.source)
        self.assertIn("STEP path must remain inside CAD directory", self.source)
        self.assertIn("math.isfinite(v)", self.source)
        self.assertIn("Duplicate component id", self.source)

    def test_country_of_origin_variants_are_rejected(self):
        self.assertIn("def prohibited_origin(value):", self.source)
        self.assertIn('"china" in normalized', self.source)
        self.assertIn('"prc" in normalized', self.source)


if __name__ == "__main__":
    unittest.main()
