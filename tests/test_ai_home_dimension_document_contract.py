"""Cross-artifact contract tests for the single AI HOME nominal envelope."""
import json
import re
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
CONFIG_PATH = ROOT / "cad" / "AI_HOME_MASTER_ENVELOPE.json"
EXPECTED = {"width_x_mm": 270.0, "depth_y_mm": 320.0, "height_z_mm": 304.0}
CONFIG_ID = "AIH-ENV-270-320-304"


class AIHomeDimensionDocumentContractTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.config = json.loads(CONFIG_PATH.read_text(encoding="utf-8"))
        cls.controlled_docs = [
            ROOT / "docs/AI_HOME_INTERNAL_LAYOUT_AND_MASS_BUDGET.md",
            ROOT / "docs/AI_HOME_GEOMETRY_BASELINE_DECISION_GEO-DCN-001.md",
            ROOT / "docs/AI_HOME_CONTROLLED_PRODUCT_DIMENSIONS_AND_AREA_CAPACITY_BASELINE_V1.0.md",
            ROOT / "docs/AI_HOME_CAD_ARTIFACT_RECONCILIATION_REGISTER_V1.0.md",
        ]

    def test_master_configuration_is_the_only_nominal_target(self):
        self.assertEqual(self.config["configuration_id"], CONFIG_ID)
        self.assertEqual(self.config["external_envelope"], EXPECTED)
        self.assertEqual(self.config["units"], "mm")

    def test_all_active_reference_generators_read_the_master_configuration(self):
        generators = [
            ROOT / "cad/ai_home_v0_1/build_ai_home_envelope.py",
            ROOT / "cad/ai_home_v0_1/AI_HOME_ENVELOPE_MASTER.FCMacro",
            ROOT / "cad/ai_home_rev_x1_reference/build_ai_home_rev_x1_reference.py",
            ROOT / "cad/r04_reproduction/build_ai_home_r04.py",
        ]
        for path in generators:
            with self.subTest(path=str(path.relative_to(ROOT))):
                self.assertIn("AI_HOME_MASTER_ENVELOPE.json",
                              path.read_text(encoding="utf-8"))

    def test_controlled_documents_name_the_same_nominal_dimensions(self):
        for path in self.controlled_docs:
            with self.subTest(path=str(path.relative_to(ROOT))):
                source = path.read_text(encoding="utf-8")
                self.assertIn("270", source)
                self.assertIn("320", source)
                self.assertIn("304", source)

    def test_internal_layout_does_not_claim_the_target_is_an_approved_assembly(self):
        source = self.controlled_docs[0].read_text(encoding="utf-8")
        self.assertIn("270 mm", source)
        self.assertIn("320 mm", source)
        self.assertIn("304 mm", source)
        self.assertIn("HOLD — native master assembly and fit not verified", source)

    def test_historical_and_exception_dimensions_are_not_silent_overrides(self):
        v0_1 = json.loads((ROOT / "cad/ai_home_v0_1/GEOMETRY_VALIDATION.json").read_text())
        rev_x1 = json.loads((ROOT / "cad/ai_home_rev_x1_reference/GEOMETRY_VALIDATION.json").read_text())
        self.assertEqual(v0_1["step_roundtrip_bbox_mm"],
                         {"x_mm": 270.0, "y_mm": 320.0, "z_mm": 304.0})
        self.assertEqual(rev_x1["step_roundtrip_bbox_mm"],
                         {"width_x_mm": 270.0, "depth_y_mm": 320.0, "height_z_mm": 304.0})
        reconciliation = self.controlled_docs[3].read_text(encoding="utf-8")
        self.assertIn("270 × 320 × 262 mm", reconciliation)
        self.assertIn("outstanding dimensional exception", reconciliation)

    def test_prototype_one_register_preserves_maximum_three_deferrals(self):
        master = (ROOT / "engineering/prototype-1/AI_HOME_PROTOTYPE_1_MASTER_FUNCTION_REGISTER_V1.0.md").read_text()
        ids = set(re.findall(r"\|\s*(MFR-\d{3})\s*\|", master))
        self.assertEqual(len(ids), 95)
        self.assertIn("no more than three (3)", master)
        self.assertIn("Three is **not** a cap", master)
        import csv
        with (ROOT / "engineering/one-person-build/AI_HOME_P1_FUNCTION_COVERAGE_REGISTER.csv").open(newline="", encoding="utf-8-sig") as stream:
            rows = list(csv.DictReader(stream))
        deferred = [row for row in rows if row["deferral_status"] == "DEFERRED"]
        self.assertLessEqual(len(deferred), 3)
        self.assertTrue(all(row["implementation_status"] == "NOT_VERIFIED" for row in rows))

if __name__ == "__main__":
    unittest.main(verbosity=2)
