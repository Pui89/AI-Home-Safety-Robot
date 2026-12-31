"""Dependency-free geometry interface classification shared by AI HOME audits."""
from __future__ import annotations
import math

VOLUME_TOL_MM3 = 1e-3
CONTACT_TOL_MM = 0.01


def _finite_number(value):
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        return False
    try:
        return math.isfinite(float(value))
    except (OverflowError, TypeError, ValueError):
        return False


def classify_gap(
    distance_mm: float,
    intersection_volume_mm3: float,
    contact_tolerance_mm: float = CONTACT_TOL_MM,
) -> str:
    """Classify geometry only; contact is never proof of a functional joint."""
    values = (distance_mm, intersection_volume_mm3, contact_tolerance_mm)
    if any(
        isinstance(value, bool)
        or not isinstance(value, (int, float))
        or not _finite_number(value)
        for value in values
    ):
        raise ValueError("geometry measurements and tolerance must be finite numbers")
    if distance_mm < 0 or intersection_volume_mm3 < 0 or contact_tolerance_mm < 0:
        raise ValueError("geometry measurements and tolerance must be non-negative")
    if intersection_volume_mm3 > VOLUME_TOL_MM3:
        return "INTERSECTION_FAIL"
    if distance_mm <= contact_tolerance_mm:
        return "GEOMETRIC_CONTACT_ONLY_NOT_PROOF_OF_JOINT"
    return "OPEN_GAP_NOT_CONNECTED"
