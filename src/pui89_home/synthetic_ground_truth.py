"""Deterministic simulator-derived ground-truth metadata contract."""
from __future__ import annotations

from dataclasses import dataclass
from hashlib import sha256
from math import isfinite
import re
from typing import Optional


_HASH = re.compile(r"^[0-9a-fA-F]{64}$")


@dataclass(frozen=True)
class SyntheticObjectLabel:
    instance_id: str
    class_id: str
    bbox_xyxy_normalized: tuple[float, float, float, float]
    visible_fraction: float
    occlusion_fraction: float
    center_xyz_m: tuple[float, float, float]


@dataclass(frozen=True)
class SyntheticGroundTruthSample:
    sample_id: str
    generator_type: str
    simulator_name: str
    simulator_version: str
    simulator_seed: int
    world_config_sha256: str
    sensor_config_sha256: str
    payload_sha256: str
    coordinate_frame: str
    timestamp_s: float
    sensor_id: str
    modality: str
    asset_provenance_ref: str
    asset_license_approved: bool
    human_annotation_used: bool
    pseudo_label_used: bool
    manual_correction_used: bool
    labels: tuple[SyntheticObjectLabel, ...]


@dataclass(frozen=True)
class GroundTruthValidation:
    valid: bool
    reasons: tuple[str, ...]
    verified_payload_sha256: Optional[str]


def validate_synthetic_ground_truth(
    sample: SyntheticGroundTruthSample,
    payload: bytes,
) -> GroundTruthValidation:
    """Validate simulator provenance and deterministic labels against payload hash."""
    if not isinstance(sample, SyntheticGroundTruthSample):
        return GroundTruthValidation(False, ("INVALID_SAMPLE_TYPE",), None)
    if not isinstance(payload, (bytes, bytearray)) or not payload:
        return GroundTruthValidation(False, ("PAYLOAD_MISSING",), None)
    digest = sha256(bytes(payload)).hexdigest()
    reasons: list[str] = []
    for field, value in (
        ("sample_id", sample.sample_id),
        ("simulator_name", sample.simulator_name),
        ("simulator_version", sample.simulator_version),
        ("coordinate_frame", sample.coordinate_frame),
        ("sensor_id", sample.sensor_id),
        ("modality", sample.modality),
        ("asset_provenance_ref", sample.asset_provenance_ref),
    ):
        if not isinstance(value, str) or not value.strip():
            reasons.append(f"{field.upper()}_MISSING")
    if sample.generator_type != "SIMULATOR":
        reasons.append("GENERATOR_NOT_DETERMINISTIC_SIMULATOR")
    if type(sample.simulator_seed) is not int or sample.simulator_seed < 0:
        reasons.append("INVALID_SIMULATOR_SEED")
    for field, value in (
        ("world_config_sha256", sample.world_config_sha256),
        ("sensor_config_sha256", sample.sensor_config_sha256),
        ("payload_sha256", sample.payload_sha256),
    ):
        if not isinstance(value, str) or not _HASH.fullmatch(value):
            reasons.append(f"{field.upper()}_INVALID")
    if isinstance(sample.payload_sha256, str) and _HASH.fullmatch(sample.payload_sha256):
        if sample.payload_sha256.lower() != digest:
            reasons.append("PAYLOAD_HASH_MISMATCH")
    if (isinstance(sample.timestamp_s, bool)
            or not isinstance(sample.timestamp_s, (int, float))
            or not isfinite(sample.timestamp_s) or sample.timestamp_s < 0):
        reasons.append("INVALID_TIMESTAMP")
    if type(sample.asset_license_approved) is not bool or not sample.asset_license_approved:
        reasons.append("ASSET_LICENCE_NOT_APPROVED")
    for field, value in (
        ("human_annotation_used", sample.human_annotation_used),
        ("pseudo_label_used", sample.pseudo_label_used),
        ("manual_correction_used", sample.manual_correction_used),
    ):
        if type(value) is not bool or value:
            reasons.append(f"{field.upper()}_PROHIBITED")
    if not isinstance(sample.labels, (tuple, list)):
        reasons.append("LABEL_COLLECTION_INVALID")
    else:
        seen: set[str] = set()
        for index, label in enumerate(sample.labels):
            prefix = f"LABEL_{index}"
            if not isinstance(label, SyntheticObjectLabel):
                reasons.append(f"{prefix}_INVALID_TYPE")
                continue
            if (not isinstance(label.instance_id, str) or not label.instance_id.strip()
                    or not isinstance(label.class_id, str) or not label.class_id.strip()):
                reasons.append(f"{prefix}_IDENTITY_MISSING")
                continue
            if label.instance_id in seen:
                reasons.append(f"{prefix}_DUPLICATE_INSTANCE_ID")
            seen.add(label.instance_id)
            bbox = label.bbox_xyxy_normalized
            if (not isinstance(bbox, (tuple, list)) or len(bbox) != 4
                    or any(isinstance(v, bool) or not isinstance(v, (int, float))
                           or not isfinite(v) for v in bbox)):
                reasons.append(f"{prefix}_BBOX_INVALID")
            else:
                x1, y1, x2, y2 = bbox
                if not (0 <= x1 < x2 <= 1 and 0 <= y1 < y2 <= 1):
                    reasons.append(f"{prefix}_BBOX_OUT_OF_BOUNDS")
            for name, value in (
                ("visible_fraction", label.visible_fraction),
                ("occlusion_fraction", label.occlusion_fraction),
            ):
                if (isinstance(value, bool) or not isinstance(value, (int, float))
                        or not isfinite(value) or not 0 <= value <= 1):
                    reasons.append(f"{prefix}_{name.upper()}_INVALID")
            xyz = label.center_xyz_m
            if (not isinstance(xyz, (tuple, list)) or len(xyz) != 3
                    or any(isinstance(v, bool) or not isinstance(v, (int, float))
                           or not isfinite(v) for v in xyz)):
                reasons.append(f"{prefix}_CENTER_INVALID")
    return GroundTruthValidation(not reasons, tuple(reasons), digest)


if __name__ == "__main__":
    raise SystemExit("Import validate_synthetic_ground_truth from the package; no implicit file I/O.")
