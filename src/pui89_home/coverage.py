"""Deterministic surveyed-floor coverage accounting; not localization or navigation."""
from __future__ import annotations

from dataclasses import dataclass
from math import isfinite
from typing import Mapping, Optional


@dataclass(frozen=True)
class CoverageVisit:
    mission_id: str
    floor_id: str
    cell_id: str
    timestamp_s: float
    localization_confidence: float
    pose_valid: bool


@dataclass(frozen=True)
class FloorCoverageReport:
    mission_id: str
    floor_id: str
    required_area_m2: float
    visited_area_m2: float
    coverage_fraction: float
    covered_cells: tuple[str, ...]
    missed_cells: tuple[str, ...]
    rejected_visits: tuple[str, ...]
    first_visit_s: Optional[float]
    last_visit_s: Optional[float]
    status: str
    actuator_authority: bool = False


def evaluate_floor_coverage(
    mission_id: str,
    floor_id: str,
    required_cell_areas_m2: Mapping[str, float],
    visits: tuple[CoverageVisit, ...] | list[CoverageVisit],
    *,
    now_s: float,
    max_future_skew_s: float = 0.05,
    minimum_localization_confidence: float = 0.7,
) -> FloorCoverageReport:
    """Account for visited cells using externally qualified poses only."""
    if not isinstance(mission_id, str) or not mission_id.strip():
        raise ValueError("mission_id is required")
    if not isinstance(floor_id, str) or not floor_id.strip():
        raise ValueError("floor_id is required")
    if not isinstance(required_cell_areas_m2, Mapping) or not required_cell_areas_m2:
        raise ValueError("required cell area map must be non-empty")
    if not isinstance(visits, (tuple, list)):
        raise TypeError("visits must be a sequence")
    for name, value in (
        ("now_s", now_s), ("max_future_skew_s", max_future_skew_s),
        ("minimum_localization_confidence", minimum_localization_confidence),
    ):
        if isinstance(value, bool) or not isinstance(value, (int, float)) or not isfinite(value):
            raise ValueError(f"{name} must be finite")
    if now_s < 0 or max_future_skew_s < 0 or not 0 <= minimum_localization_confidence <= 1:
        raise ValueError("invalid time or confidence limits")

    areas: dict[str, float] = {}
    for cell_id, area in required_cell_areas_m2.items():
        if not isinstance(cell_id, str) or not cell_id.strip():
            raise ValueError("cell IDs must be non-empty strings")
        if isinstance(area, bool) or not isinstance(area, (int, float)) or not isfinite(area) or area <= 0:
            raise ValueError(f"invalid area for cell {cell_id}")
        areas[cell_id] = float(area)

    accepted_times: dict[str, list[float]] = {cell: [] for cell in areas}
    rejected: list[str] = []
    for index, visit in enumerate(visits):
        tag = f"visit[{index}]"
        if not isinstance(visit, CoverageVisit):
            rejected.append(f"{tag}:INVALID_RECORD_TYPE")
            continue
        if visit.mission_id != mission_id:
            rejected.append(f"{tag}:MISSION_ID_MISMATCH")
            continue
        if visit.floor_id != floor_id:
            rejected.append(f"{tag}:FLOOR_ID_MISMATCH")
            continue
        if not isinstance(visit.cell_id, str) or not visit.cell_id.strip():
            rejected.append(f"{tag}:INVALID_CELL_ID")
            continue
        if visit.cell_id not in areas:
            rejected.append(f"{tag}:UNKNOWN_CELL")
            continue
        if type(visit.pose_valid) is not bool or not visit.pose_valid:
            rejected.append(f"{tag}:POSE_NOT_VALID")
            continue
        if (isinstance(visit.timestamp_s, bool) or not isinstance(visit.timestamp_s, (int, float))
                or not isfinite(visit.timestamp_s)):
            rejected.append(f"{tag}:INVALID_TIMESTAMP")
            continue
        if visit.timestamp_s < 0 or visit.timestamp_s > now_s + max_future_skew_s:
            rejected.append(f"{tag}:INVALID_OR_FUTURE_TIMESTAMP")
            continue
        confidence = visit.localization_confidence
        if (isinstance(confidence, bool) or not isinstance(confidence, (int, float))
                or not isfinite(confidence) or not 0 <= confidence <= 1
                or confidence < minimum_localization_confidence):
            rejected.append(f"{tag}:LOCALIZATION_NOT_QUALIFIED")
            continue
        accepted_times[visit.cell_id].append(float(visit.timestamp_s))

    covered = tuple(sorted(cell for cell, times in accepted_times.items() if times))
    missed = tuple(sorted(cell for cell, times in accepted_times.items() if not times))
    required_area = sum(areas.values())
    if not isfinite(required_area) or required_area <= 0:
        raise ValueError("total required area must be finite and positive")
    visited_area = sum(areas[cell] for cell in covered)
    fraction = visited_area / required_area
    all_times = [t for times in accepted_times.values() for t in times]
    status = "COMPLETE" if not missed else ("PARTIAL" if covered else "NOT_COVERED")
    return FloorCoverageReport(
        mission_id, floor_id, required_area, visited_area, fraction, covered, missed,
        tuple(rejected), min(all_times) if all_times else None,
        max(all_times) if all_times else None, status, False,
    )
