#!/usr/bin/env python3
"""Dependency-free AI HOME interface completeness and sourcing HOLD validator."""
from __future__ import annotations
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ICD = ROOT / "config" / "ai_home_sensor_signal_icd_v1.json"
PLACEMENT = ROOT / "config" / "ai_home_camera_sensor_placement_v1.json"

def validate(icd_data=None, placement_data=None):
    icd = icd_data if icd_data is not None else json.loads(ICD.read_text(encoding="utf-8"))
    placement = placement_data if placement_data is not None else json.loads(PLACEMENT.read_text(encoding="utf-8"))
    common_required = set(icd["required_fields_common"])
    class_required = icd["required_fields_by_class"]
    findings = []
    device_ids = [d["device_id"] for d in icd["devices"]]
    if len(device_ids) != len(set(device_ids)):
        findings.append("DUPLICATE_DEVICE_ID")
    for device in icd["devices"]:
        required = common_required | set(class_required.get(device.get("device_class"), []))
        missing = sorted(k for k in required if device.get(k) in (None, "", [], {}))
        if missing:
            findings.append(f'{device["device_id"]}:MISSING:{",".join(missing)}')
        if device.get("approval_status") != "APPROVED":
            findings.append(f'{device["device_id"]}:NOT_APPROVED')
        origin = str(device.get("country_of_origin") or "").strip().lower()
        if origin in {"cn", "prc"} or "china" in origin:
            findings.append(f'{device["device_id"]}:PROHIBITED_ORIGIN')
    pids = [p["sensor_id"] for p in placement["placement_candidates"]]
    if len(pids) != len(set(pids)):
        findings.append("DUPLICATE_PLACEMENT_SENSOR_ID")
    for item in placement["placement_candidates"]:
        if item.get("position_mm") is None:
            findings.append(f'{item["sensor_id"]}:POSITION_TBD')
        if item.get("fov_h_deg") is None or item.get("fov_v_deg") is None:
            findings.append(f'{item["sensor_id"]}:FOV_TBD')
    return {
        "document_id": "AIH-IFACE-VALIDATION-001",
        "status": "HOLD" if findings else "STRUCTURAL_COMPLETE_REQUIRES_REVIEW",
        "device_count": len(device_ids),
        "placement_count": len(pids),
        "finding_count": len(findings),
        "findings": findings,
        "meaning": "HOLD is expected until real device, interface, origin, calibration and CAD evidence is supplied. This validator does not verify physical safety or conformity."
    }

if __name__ == "__main__":
    print(json.dumps(validate(), indent=2))
