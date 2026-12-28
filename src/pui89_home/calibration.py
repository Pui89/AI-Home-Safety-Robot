"""Reviewed rigid-frame transform validation and application; no calibration fitting."""
from __future__ import annotations

from dataclasses import dataclass
from math import isfinite
from typing import Optional


@dataclass(frozen=True)
class CalibrationRecord:
    calibration_id: str
    parent_frame: str
    child_frame: str
    translation_xyz_m: tuple[float, float, float]
    rotation_matrix: tuple[tuple[float, float, float], ...]
    residual_m: float
    valid_from_s: float
    valid_until_s: float
    evidence_reference: str
    approved: bool


@dataclass(frozen=True)
class TransformResult:
    valid: bool
    point_xyz_m: Optional[tuple[float, float, float]]
    reasons: tuple[str, ...]


def _finite(value: object) -> bool:
    return (not isinstance(value, bool) and isinstance(value, (int, float))
            and isfinite(value))


def _determinant(r: tuple[tuple[float, float, float], ...]) -> float:
    return (
        r[0][0] * (r[1][1] * r[2][2] - r[1][2] * r[2][1])
        - r[0][1] * (r[1][0] * r[2][2] - r[1][2] * r[2][0])
        + r[0][2] * (r[1][0] * r[2][1] - r[1][1] * r[2][0])
    )


def validate_calibration(
    record: CalibrationRecord,
    *,
    now_s: float,
    max_residual_m: float = 0.005,
    orthonormal_tolerance: float = 1e-4,
) -> tuple[str, ...]:
    reasons: list[str] = []
    if not isinstance(record, CalibrationRecord):
        return ("INVALID_CALIBRATION_RECORD",)
    for name, value in (
        ("calibration_id", record.calibration_id),
        ("parent_frame", record.parent_frame),
        ("child_frame", record.child_frame),
        ("evidence_reference", record.evidence_reference),
    ):
        if not isinstance(value, str) or not value.strip():
            reasons.append(f"{name.upper()}_MISSING")
    if record.parent_frame == record.child_frame:
        reasons.append("FRAME_PAIR_IDENTICAL")
    if type(record.approved) is not bool or not record.approved:
        reasons.append("CALIBRATION_NOT_APPROVED")
    if not _finite(now_s) or now_s < 0:
        reasons.append("INVALID_REFERENCE_TIME")
    if not _finite(max_residual_m) or max_residual_m <= 0:
        reasons.append("INVALID_MAX_RESIDUAL")
    if not _finite(orthonormal_tolerance) or orthonormal_tolerance <= 0:
        reasons.append("INVALID_ORTHONORMAL_TOLERANCE")

    t = record.translation_xyz_m
    if (not isinstance(t, (tuple, list)) or len(t) != 3
            or any(not _finite(v) for v in t)):
        reasons.append("TRANSLATION_INVALID")
    r = record.rotation_matrix
    matrix_valid = (
        isinstance(r, (tuple, list)) and len(r) == 3
        and all(isinstance(row, (tuple, list)) and len(row) == 3
                and all(_finite(v) for v in row) for row in r)
    )
    if not matrix_valid:
        reasons.append("ROTATION_MATRIX_INVALID")
    else:
        matrix = tuple(tuple(float(v) for v in row) for row in r)
        tol = float(orthonormal_tolerance) if _finite(orthonormal_tolerance) else 1e-4
        for i in range(3):
            for j in range(3):
                dot = sum(matrix[i][k] * matrix[j][k] for k in range(3))
                expected = 1.0 if i == j else 0.0
                if abs(dot - expected) > tol:
                    reasons.append("ROTATION_NOT_ORTHONORMAL")
                    break
            else:
                continue
            break
        determinant = _determinant(matrix)
        if abs(determinant - 1.0) > tol * 3:
            reasons.append("ROTATION_NOT_RIGHT_HANDED")

    if not _finite(record.residual_m) or record.residual_m < 0:
        reasons.append("CALIBRATION_RESIDUAL_INVALID")
    elif _finite(max_residual_m) and record.residual_m > max_residual_m:
        reasons.append("CALIBRATION_RESIDUAL_EXCEEDED")
    if not _finite(record.valid_from_s) or not _finite(record.valid_until_s):
        reasons.append("CALIBRATION_VALIDITY_INVALID")
    elif (record.valid_from_s < 0 or record.valid_until_s < record.valid_from_s
          or not _finite(now_s) or now_s < record.valid_from_s
          or now_s > record.valid_until_s):
        reasons.append("CALIBRATION_EXPIRED_OR_NOT_YET_VALID")
    return tuple(dict.fromkeys(reasons))


def transform_point(
    record: CalibrationRecord,
    point_xyz_m: tuple[float, float, float],
    *,
    source_frame: str,
    target_frame: str,
    now_s: float,
    max_residual_m: float = 0.005,
) -> TransformResult:
    """Apply one approved direct rigid transform; no transform-chain inference."""
    reasons = validate_calibration(record, now_s=now_s, max_residual_m=max_residual_m)
    if reasons:
        return TransformResult(False, None, reasons)
    if (not isinstance(source_frame, str) or not isinstance(target_frame, str)
            or source_frame == target_frame):
        return TransformResult(False, None, ("INVALID_FRAME_REQUEST",))
    if (source_frame, target_frame) not in (
        (record.child_frame, record.parent_frame),
        (record.parent_frame, record.child_frame),
    ):
        return TransformResult(False, None, ("FRAME_PAIR_NOT_IN_CALIBRATION",))
    if (not isinstance(point_xyz_m, (tuple, list)) or len(point_xyz_m) != 3
            or any(not _finite(v) for v in point_xyz_m)):
        return TransformResult(False, None, ("POINT_INVALID",))

    r = tuple(tuple(float(v) for v in row) for row in record.rotation_matrix)
    t = tuple(float(v) for v in record.translation_xyz_m)
    p = tuple(float(v) for v in point_xyz_m)
    if source_frame == record.child_frame:
        out = tuple(sum(r[i][j] * p[j] for j in range(3)) + t[i] for i in range(3))
    else:
        delta = tuple(p[i] - t[i] for i in range(3))
        out = tuple(sum(r[j][i] * delta[j] for j in range(3)) for i in range(3))
    return TransformResult(True, out, ())
