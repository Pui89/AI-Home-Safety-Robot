"""Model artifact provenance and licence gate; no model download or inference."""
from __future__ import annotations

from dataclasses import dataclass
from enum import Enum
from hashlib import sha256
import re
from typing import Optional


class ArtifactStatus(str, Enum):
    APPROVED = "APPROVED"
    HOLD = "HOLD"
    REJECTED = "REJECTED"


@dataclass(frozen=True)
class ModelArtifactRecord:
    artifact_id: str
    file_name: str
    version: str
    sha256_hex: str
    licence_id: str
    commercial_use_allowed: Optional[bool]
    modification_allowed: Optional[bool]
    product_deployment_allowed: Optional[bool]
    origin_country: Optional[str]
    developer_country: Optional[str]
    owner_control_country: Optional[str]
    hosting_country: Optional[str]
    source_reference: Optional[str]
    provenance_complete: bool
    legal_review_approved: bool


@dataclass(frozen=True)
class ArtifactGateResult:
    status: ArtifactStatus
    reasons: tuple[str, ...]
    verified_sha256: Optional[str]
    model_loading_allowed: bool = False


_SHA256 = re.compile(r"^[0-9a-fA-F]{64}$")
_COUNTRY = re.compile(r"^[A-Z]{2}$")


def evaluate_model_artifact(record: ModelArtifactRecord, artifact_bytes: bytes) -> ArtifactGateResult:
    """Verify bytes and evidence metadata before a caller may load a local model.

    This gate does not independently verify legal opinions, corporate ownership,
    country-of-origin declarations, remote URLs or the provenance truthfulness.
    """
    if not isinstance(record, ModelArtifactRecord):
        return ArtifactGateResult(ArtifactStatus.HOLD, ("INVALID_RECORD_TYPE",), None)
    if not isinstance(artifact_bytes, (bytes, bytearray)) or not artifact_bytes:
        return ArtifactGateResult(ArtifactStatus.HOLD, ("ARTIFACT_BYTES_MISSING",), None)
    digest = sha256(bytes(artifact_bytes)).hexdigest()
    reasons: list[str] = []
    if not isinstance(record.artifact_id, str) or not record.artifact_id.strip():
        reasons.append("ARTIFACT_ID_MISSING")
    if not isinstance(record.file_name, str) or not record.file_name.strip():
        reasons.append("FILE_NAME_MISSING")
    elif "/" in record.file_name or "\\" in record.file_name or record.file_name in {".", ".."}:
        reasons.append("UNSAFE_FILE_NAME")
    if not isinstance(record.version, str) or not record.version.strip():
        reasons.append("VERSION_NOT_PINNED")
    if not isinstance(record.sha256_hex, str) or not _SHA256.fullmatch(record.sha256_hex):
        reasons.append("INVALID_EXPECTED_SHA256")
    elif digest.lower() != record.sha256_hex.lower():
        reasons.append("ARTIFACT_HASH_MISMATCH")
    if not isinstance(record.licence_id, str) or not record.licence_id.strip():
        reasons.append("LICENCE_UNCLEAR")
    for field, value in (
        ("commercial_use_allowed", record.commercial_use_allowed),
        ("modification_allowed", record.modification_allowed),
        ("product_deployment_allowed", record.product_deployment_allowed),
    ):
        if type(value) is not bool:
            reasons.append(f"{field.upper()}_NOT_VERIFIED")
        elif not value:
            reasons.append(f"{field.upper()}_PROHIBITED")
    for field, value in (
        ("origin_country", record.origin_country),
        ("developer_country", record.developer_country),
        ("owner_control_country", record.owner_control_country),
        ("hosting_country", record.hosting_country),
    ):
        if not isinstance(value, str) or not _COUNTRY.fullmatch(value):
            reasons.append(f"{field.upper()}_UNKNOWN")
        elif value == "CN":
            reasons.append(f"{field.upper()}_PROHIBITED_CHINA_ORIGIN_OR_CONTROL")
    if not isinstance(record.source_reference, str) or not record.source_reference.strip():
        reasons.append("SOURCE_REFERENCE_MISSING")
    if type(record.provenance_complete) is not bool or not record.provenance_complete:
        reasons.append("PROVENANCE_INCOMPLETE")
    if type(record.legal_review_approved) is not bool or not record.legal_review_approved:
        reasons.append("LEGAL_REVIEW_NOT_APPROVED")

    prohibited = any("PROHIBITED" in reason for reason in reasons)
    if prohibited:
        status = ArtifactStatus.REJECTED
    elif reasons:
        status = ArtifactStatus.HOLD
    else:
        status = ArtifactStatus.APPROVED
    return ArtifactGateResult(status, tuple(reasons), digest, status is ArtifactStatus.APPROVED)
