import unittest
from tools.ai_home_cad_reconciliation import reconcile

class ReconciliationTests(unittest.TestCase):
    def setUp(self):
        self.target = {
            "actual_geometry_bbox_mm": {"width_x_mm": 270, "depth_y_mm": 320, "height_z_mm": 304},
            "step_readback_solids": 35,
            "invalid_solids": 0,
        }

    def test_matching_source_and_qa_pass_geometry_gate_only(self):
        qa = {"step_roundtrip_bbox_mm": {"width_x_mm": 270, "depth_y_mm": 320, "height_z_mm": 304}, "solid_count": 35, "invalid_solids": 0}
        result = reconcile(self.target, qa)
        self.assertEqual(result["result"], "PASS_GEOMETRY_RECONCILIATION_ONLY")
        self.assertEqual(result["manufacturing_release"], "NOT_APPROVED")

    def test_legacy_source_qa_mismatch_fails_closed(self):
        source = {"source_reproduced_bbox_mm": [260, 315, 330], "step_readback_solids": 20, "invalid_solids": 0}
        qa = {"bounds_mm": [270, 314, 303.93], "solids": 35, "invalid_solids": 0}
        result = reconcile(source, qa)
        self.assertEqual(result["result"], "FAIL_HOLD")
        self.assertIn("SOURCE_QA_GEOMETRY_MISMATCH", result["errors"])
        self.assertIn("QA_GEOMETRY_DOES_NOT_MATCH_PROVISIONAL_OWNER_TARGET", result["errors"])
        self.assertIn("SOURCE_QA_SOLID_COUNT_MISMATCH", result["errors"])

    def test_latest_recorded_x2_height_shortfall_is_42mm(self):
        qa = {"bounds_mm": [270, 320, 262], "solids": 1, "invalid_solids": 0}
        result = reconcile(self.target, qa)
        self.assertEqual(result["qa_minus_target_delta_mm"]["height_z_mm"], -42.0)
        self.assertIn("QA_GEOMETRY_DOES_NOT_MATCH_PROVISIONAL_OWNER_TARGET", result["errors"])

    def test_invalid_solids_fail(self):
        qa = {"bounds_mm": [270, 320, 304], "solids": 35, "invalid_solids": 1}
        result = reconcile(self.target, qa)
        self.assertIn("QA_CONTAINS_INVALID_SOLIDS", result["errors"])

    def test_non_finite_dimensions_rejected(self):
        qa = {"bounds_mm": [270, float("nan"), 304], "solids": 35}
        with self.assertRaises(ValueError):
            reconcile(self.target, qa)

    def test_invalid_solid_count_rejected_by_gate(self):
        qa = {"bounds_mm": [270, 320, 304], "solids": -1}
        result = reconcile(self.target, qa)
        self.assertIn("QA_SOLID_COUNT_INVALID", result["errors"])

    def test_negative_tolerance_rejected(self):
        with self.assertRaises(ValueError):
            reconcile(self.target, self.target, -0.1)

if __name__ == "__main__":
    unittest.main()
