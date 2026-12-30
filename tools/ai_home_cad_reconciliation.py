#!/usr/bin/env python3
"""Compare independent CAD source and QA geometry records against GEO-DCN-001.

Audits reported measurements; it does not repair or invent CAD geometry.
Fails closed on incomplete or inconsistent evidence. Standard-library only.
"""
from __future__ import annotations
import argparse
import json
import math
import sys
from pathlib import Path
from typing import Any

TARGET = {"width_x_mm": 270.0, "depth_y_mm": 320.0, "height_z_mm": 304.0}
AXES = ("width_x_mm", "depth_y_mm", "height_z_mm")
TOLERANCE_MM = 0.01


def _read(path: Path) -> dict[str, Any]:
    data = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(data, dict):
        raise ValueError(f"{path}: top-level JSON value must be an object")
    return data


def _bbox(report: dict[str, Any], role: str) -> dict[str, float]:
    candidates = ("actual_geometry_bbox_mm", "source_reproduced_bbox_mm", "bounds_mm") if role == "source" else ("step_roundtrip_bbox_mm", "actual_geometry_bbox_mm", "bounds_mm")
    raw = next((report[k] for k in candidates if k in report), None)
    if raw is None:
        raise ValueError(f"{role}: missing explicit measured bounding box ({', '.join(candidates)})")
    if isinstance(raw, list) and len(raw) == 3:
        raw = dict(zip(AXES, raw))
    if not isinstance(raw, dict):
        raise ValueError(f"{role}: bounding box must be an object or 3-value array")
    aliases = {"width_x_mm": ("width_x_mm", "width", "xlen"), "depth_y_mm": ("depth_y_mm", "depth", "ylen"), "height_z_mm": ("height_z_mm", "height", "zlen")}
    result = {}
    for axis, keys in aliases.items():
        value = next((raw[k] for k in keys if k in raw), None)
        if isinstance(value, bool) or not isinstance(value, (int, float)) or not math.isfinite(float(value)) or float(value) <= 0:
            raise ValueError(f"{role}: {axis} must be a finite positive number")
        result[axis] = float(value)
    return result


def reconcile(source: dict[str, Any], qa: dict[str, Any], tolerance_mm: float = TOLERANCE_MM) -> dict[str, Any]:
    if isinstance(tolerance_mm, bool) or not isinstance(tolerance_mm, (int, float)) or not math.isfinite(float(tolerance_mm)) or tolerance_mm < 0:
        raise ValueError("tolerance_mm must be a finite non-negative number")
    src, measured = _bbox(source, "source"), _bbox(qa, "qa")
    deltas = {axis: round(src[axis] - measured[axis], 6) for axis in AXES}
    target_delta = {axis: round(measured[axis] - TARGET[axis], 6) for axis in AXES}
    errors: list[str] = []
    if any(abs(v) > tolerance_mm for v in deltas.values()):
        errors.append("SOURCE_QA_GEOMETRY_MISMATCH")
    if any(abs(target_delta[a]) > tolerance_mm for a in AXES):
        errors.append("QA_GEOMETRY_DOES_NOT_MATCH_PROVISIONAL_OWNER_TARGET")
    src_count = source.get("step_readback_solids", source.get("solid_count"))
    qa_count = qa.get("step_readback_solids", qa.get("solid_count", qa.get("solids")))
    for role, count in (("source", src_count), ("qa", qa_count)):
        if count is not None and (isinstance(count, bool) or not isinstance(count, int) or count < 0):
            errors.append(f"{role.upper()}_SOLID_COUNT_INVALID")
    if src_count is not None and qa_count is not None and src_count != qa_count:
        errors.append("SOURCE_QA_SOLID_COUNT_MISMATCH")
    if qa.get("invalid_solids", 0) != 0:
        errors.append("QA_CONTAINS_INVALID_SOLIDS")
    if source.get("invalid_solids", 0) != 0:
        errors.append("SOURCE_READBACK_CONTAINS_INVALID_SOLIDS")
    return {
        "standard": "PUI89_AI_HOME_GEO_DCN_001", "units": "mm", "tolerance_mm": tolerance_mm,
        "provisional_owner_target_mm": TARGET, "source_measured_bbox_mm": src,
        "qa_measured_bbox_mm": measured, "source_minus_qa_delta_mm": deltas,
        "qa_minus_target_delta_mm": target_delta, "source_solid_count": src_count,
        "qa_solid_count": qa_count, "errors": errors,
        "result": "PASS_GEOMETRY_RECONCILIATION_ONLY" if not errors else "FAIL_HOLD",
        "manufacturing_release": "NOT_APPROVED",
        "limitations": ["Requires authoritative native CAD and actual STEP read-back evidence",
            "Does not establish component fit, mass, centre of gravity, strength, safety or manufacturability",
            "Owner target remains provisional until packaging review and Design Freeze"]
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source", required=True, type=Path)
    parser.add_argument("--qa", required=True, type=Path)
    parser.add_argument("--output", type=Path)
    parser.add_argument("--tolerance-mm", type=float, default=TOLERANCE_MM)
    args = parser.parse_args()
    if not math.isfinite(args.tolerance_mm) or args.tolerance_mm < 0:
        parser.error("--tolerance-mm must be finite and non-negative")
    try:
        result = reconcile(_read(args.source), _read(args.qa), args.tolerance_mm)
    except (OSError, json.JSONDecodeError, ValueError) as exc:
        print(json.dumps({"result": "ERROR_HOLD", "error": str(exc)}, indent=2))
        return 2
    rendered = json.dumps(result, indent=2) + "\n"
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(rendered, encoding="utf-8")
    print(rendered, end="")
    return 0 if result["result"].startswith("PASS") else 1


if __name__ == "__main__":
    sys.exit(main())
