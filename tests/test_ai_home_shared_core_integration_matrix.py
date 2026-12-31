import unittest
from tools.audit_ai_home_shared_core_integration_matrix import audit


class SharedCoreMatrixTests(unittest.TestCase):
    def test_all_95_master_functions_map_to_existing_software_traceability(self):
        result = audit()
        self.assertEqual(result["status"], "PASS_TRACEABILITY_AND_CLASSIFICATION_ONLY")
        self.assertEqual((result["master_count"], result["software_traceability_count"],
                          result["matrix_count"], result["matched_count"]), (95, 95, 95, 95))
        self.assertEqual(result["product_verified_count"], 0)
        self.assertEqual(result["product_pass_count"], 0)
        self.assertEqual(result["blocker_count"], 0)

    def test_existing_software_statuses_are_reported_without_product_promotion(self):
        counts = audit()["software_status_counts"]
        self.assertEqual(counts.get("SOFTWARE_CONTRACT_TESTED"), 19)
        self.assertEqual(counts.get("PARTIAL_SOFTWARE_CONTRACT_TESTED"), 73)
        self.assertEqual(counts.get("ADAPTER_CONTRACT_ONLY"), 1)
        self.assertEqual(counts.get("PROHIBITED_CAPABILITY_GUARD_TESTED"), 1)


if __name__ == "__main__":
    unittest.main()
