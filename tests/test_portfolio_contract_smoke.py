"""Portfolio-level policy tests. These do not test individual product firmware/models."""
import unittest
from pui89_portfolio_contract_smoke import PRODUCT_POLICIES, evaluate_evidence_record

class PortfolioContractSmokeTests(unittest.TestCase):
    def test_exactly_six_active_products_are_covered(self):
        self.assertEqual(set(PRODUCT_POLICIES), {
            "AI HOME", "AI NOMAD", "Sentinel", "Global SUV",
            "Step-Through Scooter", "Coconut Harvest AI",
        })

    def test_every_product_has_human_bounded_authority(self):
        for product, policy in PRODUCT_POLICIES.items():
            with self.subTest(product=product):
                self.assertTrue(policy["authority"])
                self.assertEqual(len(policy["forbidden"]), 3)

    def test_no_product_policy_grants_actuator_authority(self):
        for product, policy in PRODUCT_POLICIES.items():
            with self.subTest(product=product):
                self.assertNotIn("actuator_authority", policy)
                self.assertNotIn("autonomous_execution", policy)

    def test_missing_record_holds(self):
        self.assertEqual(evaluate_evidence_record(None), "HOLD")

    def test_missing_provenance_holds(self):
        self.assertEqual(evaluate_evidence_record({
            "source_id": "s1", "timestamp": "t1", "quality": "verified",
            "human_authority": True,
        }), "HOLD")

    def test_blank_identity_fields_hold(self):
        for field in ("source_id", "timestamp", "provenance"):
            record = {"source_id": "s1", "timestamp": "t1", "provenance": "sha256:x",
                      "quality": "verified", "human_authority": True}
            record[field] = " "
            with self.subTest(field=field):
                self.assertEqual(evaluate_evidence_record(record), "HOLD")

    def test_unknown_or_unverified_quality_holds(self):
        for quality in ("unknown", "unverified", None, True):
            with self.subTest(quality=quality):
                self.assertEqual(evaluate_evidence_record({
                    "source_id": "s1", "timestamp": "t1", "provenance": "sha256:x",
                    "quality": quality, "human_authority": True,
                }), "HOLD")

    def test_missing_human_authority_holds(self):
        for value in (False, None, "yes", 1):
            with self.subTest(value=value):
                self.assertEqual(evaluate_evidence_record({
                    "source_id": "s1", "timestamp": "t1", "provenance": "sha256:x",
                    "quality": "verified", "human_authority": value,
                }), "HOLD")

    def test_valid_evidence_reaches_review_only(self):
        self.assertEqual(evaluate_evidence_record({
            "source_id": "s1", "timestamp": "t1", "provenance": "sha256:x",
            "quality": "verified", "human_authority": True,
        }), "REVIEW_ONLY")

if __name__ == "__main__":
    unittest.main()
