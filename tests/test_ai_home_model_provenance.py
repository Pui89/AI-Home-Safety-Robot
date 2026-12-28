import sys
import unittest
from hashlib import sha256
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from pui89_home.model_provenance import (
    ArtifactStatus, ModelArtifactRecord, evaluate_model_artifact,
)


class ModelProvenanceGateTests(unittest.TestCase):
    def make(self, payload=b"local-model-weights", **changes):
        data = dict(
            artifact_id="vision-model-v1", file_name="weights.bin", version="1.0.0",
            sha256_hex=sha256(payload).hexdigest(), licence_id="Commercial-License",
            commercial_use_allowed=True, modification_allowed=True,
            product_deployment_allowed=True, origin_country="DE",
            developer_country="GB", owner_control_country="GB",
            hosting_country="TH", source_reference="vendor://artifact/1",
            provenance_complete=True, legal_review_approved=True,
        )
        data.update(changes)
        return ModelArtifactRecord(**data), payload

    def test_complete_verified_artifact_approved(self):
        record, payload = self.make()
        result = evaluate_model_artifact(record, payload)
        self.assertEqual(result.status, ArtifactStatus.APPROVED)
        self.assertTrue(result.model_loading_allowed)

    def test_hash_mismatch_holds(self):
        record, payload = self.make(sha256_hex="0" * 64)
        result = evaluate_model_artifact(record, payload)
        self.assertEqual(result.status, ArtifactStatus.HOLD)
        self.assertIn("ARTIFACT_HASH_MISMATCH", result.reasons)

    def test_china_origin_rejected(self):
        record, payload = self.make(origin_country="CN")
        self.assertEqual(evaluate_model_artifact(record, payload).status, ArtifactStatus.REJECTED)

    def test_china_owner_control_rejected(self):
        record, payload = self.make(owner_control_country="CN")
        self.assertEqual(evaluate_model_artifact(record, payload).status, ArtifactStatus.REJECTED)

    def test_china_hosting_rejected(self):
        record, payload = self.make(hosting_country="CN")
        self.assertEqual(evaluate_model_artifact(record, payload).status, ArtifactStatus.REJECTED)

    def test_unknown_origin_holds(self):
        record, payload = self.make(origin_country=None)
        self.assertEqual(evaluate_model_artifact(record, payload).status, ArtifactStatus.HOLD)

    def test_noncommercial_licence_holds(self):
        record, payload = self.make(commercial_use_allowed=False)
        self.assertEqual(evaluate_model_artifact(record, payload).status, ArtifactStatus.HOLD)

    def test_modification_prohibited_holds(self):
        record, payload = self.make(modification_allowed=False)
        self.assertEqual(evaluate_model_artifact(record, payload).status, ArtifactStatus.HOLD)

    def test_product_deployment_prohibited_holds(self):
        record, payload = self.make(product_deployment_allowed=False)
        self.assertEqual(evaluate_model_artifact(record, payload).status, ArtifactStatus.HOLD)

    def test_missing_legal_review_holds(self):
        record, payload = self.make(legal_review_approved=False)
        self.assertEqual(evaluate_model_artifact(record, payload).status, ArtifactStatus.HOLD)

    def test_incomplete_provenance_holds(self):
        record, payload = self.make(provenance_complete=False)
        self.assertEqual(evaluate_model_artifact(record, payload).status, ArtifactStatus.HOLD)

    def test_path_traversal_file_name_holds(self):
        record, payload = self.make(file_name="../weights.bin")
        self.assertIn("UNSAFE_FILE_NAME", evaluate_model_artifact(record, payload).reasons)

    def test_missing_payload_holds(self):
        record, _ = self.make()
        self.assertEqual(evaluate_model_artifact(record, b"").status, ArtifactStatus.HOLD)

    def test_invalid_record_holds(self):
        self.assertEqual(evaluate_model_artifact(None, b"x").status, ArtifactStatus.HOLD)

    def test_invalid_boolean_permission_holds(self):
        record, payload = self.make(commercial_use_allowed="yes")
        self.assertEqual(evaluate_model_artifact(record, payload).status, ArtifactStatus.HOLD)


if __name__ == "__main__":
    unittest.main()
