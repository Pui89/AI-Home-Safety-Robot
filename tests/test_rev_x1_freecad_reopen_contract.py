from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
MACRO = ROOT / "cad" / "ai_home_rev_x1_freecad" / "AI_HOME_REV_X1_VERIFY_SAVED_FCSTD.FCMacro"
WORKFLOW = ROOT / ".github" / "workflows" / "ai-home-rev-x1-targeted-tests.yml"


class RevX1FreeCADReopenContractTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.macro = MACRO.read_text(encoding="utf-8")
        cls.workflow = WORKFLOW.read_text(encoding="utf-8")

    def test_reopen_macro_checks_native_document_structure(self):
        for token in (
            "App.openDocument(FCSTD)",
            'doc.getObject("AIHomeAssembly")',
            'doc.getObject("ReferenceGeometry")',
            'doc.getObject("OwnerTargetEnvelope")',
            'doc.getObject("VerifiedVendorComponents")',
            'root.ManufacturingApproved is False',
            'root.ReleaseState == "HOLD_NOT_FOR_MANUFACTURE"',
            "actual_objects == expected_objects",
        ):
            with self.subTest(token=token):
                self.assertIn(token, self.macro)

    def test_reopen_macro_checks_target_envelope_dimensions(self):
        for dimension in ("270.0", "320.0", "304.0"):
            with self.subTest(dimension=dimension):
                self.assertIn(dimension, self.macro)

    def test_full_fast_track_runs_independent_reopen_process(self):
        self.assertIn("AI_HOME_REV_X1_VERIFY_SAVED_FCSTD.FCMacro", self.workflow)
        self.assertIn("AI_HOME_REV_X1_NATIVE_ASSEMBLY_REOPEN_REPORT.json", self.workflow)
        self.assertIn('"reopen_verification_passed"] is True', self.workflow)
        self.assertIn('"verified_in_separate_freecad_process"] is True', self.workflow)


if __name__ == "__main__":
    unittest.main()
