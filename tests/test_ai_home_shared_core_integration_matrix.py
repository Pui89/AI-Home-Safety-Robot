import unittest
from tools.audit_ai_home_shared_core_integration_matrix import audit


class SharedCoreMatrixTests(unittest.TestCase):
    def test_all_95_master_functions_are_mapped_without_promotion(self):
        result = audit()
        self.assertEqual(result["status"], "PASS_TRACEABILITY_AND_CLASSIFICATION_ONLY")
        self.assertEqual((result["master_count"], result["matrix_count"], result["matched_count"]), (95, 95, 95))
        self.assertEqual((result["product_verified_count"], result["product_pass_count"]), (0, 0))
        self.assertEqual(result["blocker_count"], 0)


if __name__ == "__main__":
    unittest.main()
