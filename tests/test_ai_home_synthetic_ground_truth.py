import sys
import unittest
from hashlib import sha256
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from pui89_home.synthetic_ground_truth import (
    SyntheticGroundTruthSample, SyntheticObjectLabel,
    validate_synthetic_ground_truth,
)


class SyntheticGroundTruthTests(unittest.TestCase):
    def payload(self):
        return b"deterministic-rendered-frame"

    def label(self, **changes):
        data = dict(instance_id="obj-1", class_id="chair",
                    bbox_xyxy_normalized=(0.1, 0.2, 0.4, 0.8),
                    visible_fraction=0.9, occlusion_fraction=0.1,
                    center_xyz_m=(1.0, 2.0, 0.5))
        data.update(changes)
        return SyntheticObjectLabel(**data)

    def sample(self, payload=None, **changes):
        payload = self.payload() if payload is None else payload
        data = dict(
            sample_id="scene-01-frame-001", generator_type="SIMULATOR",
            simulator_name="approved-sim", simulator_version="1.2.0",
            simulator_seed=42, world_config_sha256="a" * 64,
            sensor_config_sha256="b" * 64, payload_sha256=sha256(payload).hexdigest(),
            coordinate_frame="map", timestamp_s=1.0, sensor_id="camera-front",
            modality="rgb", asset_provenance_ref="asset-ledger://scene-01",
            asset_license_approved=True, human_annotation_used=False,
            pseudo_label_used=False, manual_correction_used=False,
            labels=(self.label(),),
        )
        data.update(changes)
        return SyntheticGroundTruthSample(**data), payload

    def test_valid_simulator_ground_truth(self):
        sample, payload = self.sample()
        self.assertTrue(validate_synthetic_ground_truth(sample, payload).valid)

    def test_payload_hash_mismatch_rejected(self):
        sample, payload = self.sample()
        result = validate_synthetic_ground_truth(sample, payload + b"x")
        self.assertIn("PAYLOAD_HASH_MISMATCH", result.reasons)

    def test_non_simulator_generator_rejected(self):
        sample, payload = self.sample(generator_type="HUMAN")
        self.assertIn("GENERATOR_NOT_DETERMINISTIC_SIMULATOR", validate_synthetic_ground_truth(sample, payload).reasons)

    def test_human_annotation_rejected(self):
        sample, payload = self.sample(human_annotation_used=True)
        self.assertIn("HUMAN_ANNOTATION_USED_PROHIBITED", validate_synthetic_ground_truth(sample, payload).reasons)

    def test_pseudo_label_rejected(self):
        sample, payload = self.sample(pseudo_label_used=True)
        self.assertIn("PSEUDO_LABEL_USED_PROHIBITED", validate_synthetic_ground_truth(sample, payload).reasons)

    def test_manual_correction_rejected(self):
        sample, payload = self.sample(manual_correction_used=True)
        self.assertIn("MANUAL_CORRECTION_USED_PROHIBITED", validate_synthetic_ground_truth(sample, payload).reasons)

    def test_unapproved_asset_licence_rejected(self):
        sample, payload = self.sample(asset_license_approved=False)
        self.assertIn("ASSET_LICENCE_NOT_APPROVED", validate_synthetic_ground_truth(sample, payload).reasons)

    def test_duplicate_instance_id_rejected(self):
        sample, payload = self.sample(labels=(self.label(), self.label()))
        self.assertTrue(any("DUPLICATE_INSTANCE_ID" in x for x in validate_synthetic_ground_truth(sample, payload).reasons))

    def test_invalid_bbox_rejected(self):
        sample, payload = self.sample(labels=(self.label(bbox_xyxy_normalized=(0.8, 0.1, 0.2, 0.9)),))
        self.assertTrue(any("BBOX_OUT_OF_BOUNDS" in x for x in validate_synthetic_ground_truth(sample, payload).reasons))

    def test_invalid_visibility_rejected(self):
        sample, payload = self.sample(labels=(self.label(visible_fraction=1.5),))
        self.assertTrue(any("VISIBLE_FRACTION_INVALID" in x for x in validate_synthetic_ground_truth(sample, payload).reasons))

    def test_invalid_occlusion_rejected(self):
        sample, payload = self.sample(labels=(self.label(occlusion_fraction=-0.1),))
        self.assertTrue(any("OCCLUSION_FRACTION_INVALID" in x for x in validate_synthetic_ground_truth(sample, payload).reasons))

    def test_invalid_seed_rejected(self):
        sample, payload = self.sample(simulator_seed=True)
        self.assertIn("INVALID_SIMULATOR_SEED", validate_synthetic_ground_truth(sample, payload).reasons)

    def test_invalid_center_rejected(self):
        sample, payload = self.sample(labels=(self.label(center_xyz_m=(1, 2)),))
        self.assertTrue(any("CENTER_INVALID" in x for x in validate_synthetic_ground_truth(sample, payload).reasons))

    def test_missing_payload_rejected(self):
        sample, _ = self.sample()
        self.assertIn("PAYLOAD_MISSING", validate_synthetic_ground_truth(sample, b"").reasons)

    def test_invalid_sample_type_rejected(self):
        self.assertFalse(validate_synthetic_ground_truth(None, b"x").valid)


if __name__ == "__main__":
    unittest.main()
