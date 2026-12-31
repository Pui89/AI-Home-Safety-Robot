#!/usr/bin/env python3
"""Evidence gate for AI HOME CAD/BOM release inputs.

Exit codes: 0 = input gate clear; 2 = engineering HOLD; 3 = input/schema error.
This tool does not validate CAD geometry, safety, origin claims, ownership evidence,
or a physical product. It only checks whether the supplied records are complete
and internally consistent enough for independent review.
"""
from __future__ import annotations

import argparse
import csv
import json
import math
import re
from pathlib import Path
from urllib.parse import urlparse

BOM_REQUIRED = {
    "line_id", "part_id", "revision", "description", "part_class", "subsystem",
    "make_or_buy", "manufacturer", "manufacturer_part_number", "material_grade",
    "manufacturing_process", "quantity_per_parent", "unit", "assembly_parent",
    "drawing_id", "cad_file", "interface_reference", "mass_each_g", "mass_source",
    "tolerance_reference", "finish", "commercial_use_rights",
    "actual_country_of_origin", "manufacturing_site", "ownership_screen",
    "source_evidence_url", "sha256", "inspection_method", "criticality", "status",
}
INSTANCE_REQUIRED = {
    "instance_id", "assembly_id", "parent_instance_id", "part_id", "revision",
    "instance_quantity", "installation_location", "orientation_or_datum",
    "fastener_group_id", "tool_access_check", "cable_or_fluid_interface",
    "assembly_step", "inspection_checkpoint", "service_removal_path",
    "source_cad_ref", "status", "notes",
}
UNKNOWN = {"", "TBD", "UNKNOWN", "N/A", "NOT VERIFIED", "HOLD", "NONE"}
CHINA_ORIGIN = {
    "CN", "CHN", "CHINA", "PRC", "P.R.C.", "MAINLAND CHINA",
    "PEOPLES REPUBLIC OF CHINA", "PEOPLE'S REPUBLIC OF CHINA",
}
APPROVED = {"APPROVED", "RELEASED"}
SHA256_RE = re.compile(r"^[0-9a-fA-F]{64}$")


def value(row, key):
    return (row.get(key) or "").strip()


def read_csv(path: Path, required: set[str]):
    if not path.is_file():
        raise ValueError(f"Missing input file: {path}")
    with path.open(newline="", encoding="utf-8-sig") as stream:
        reader = csv.DictReader(stream)
        headers = reader.fieldnames or []
        malformed_headers = [name for name in headers if not name or name != name.strip()]
        if malformed_headers:
            raise ValueError(f"{path}: blank or whitespace-padded CSV header")
        missing = sorted(required - set(headers))
        duplicates = sorted({name for name in headers if headers.count(name) > 1})
        if missing:
            raise ValueError(f"{path}: missing columns: {', '.join(missing)}")
        if duplicates:
            raise ValueError(f"{path}: duplicate columns: {', '.join(duplicates)}")
        rows = list(reader)
    if not rows:
        raise ValueError(f"{path}: no data rows")
    for line, row in enumerate(rows, 2):
        if None in row or any(item is None for item in row.values()):
            raise ValueError(f"{path}: malformed CSV row {line}: column count mismatch")
    return rows


def is_unknown(item: str) -> bool:
    return item.strip().upper() in UNKNOWN


def is_https_url(item: str) -> bool:
    try:
        parsed = urlparse(item.strip())
        # Accessing hostname/port can raise ValueError for malformed authorities.
        hostname = parsed.hostname
        _ = parsed.port
        return (
            parsed.scheme == "https"
            and bool(hostname)
            and parsed.username is None
            and parsed.password is None
            and not any(char.isspace() for char in item)
        )
    except ValueError:
        return False


def audit(bom_rows, instance_rows):
    blockers = []
    if not bom_rows:
        blockers.append("BOM contains no data rows")
    if not instance_rows:
        blockers.append("Assembly instance register contains no data rows")
    part_ids = set()
    line_ids = set()
    for line, row in enumerate(bom_rows, start=2):
        line_id = value(row, "line_id")
        tag = f"BOM row {line} ({line_id or '?'})"
        if is_unknown(line_id) or line_id in line_ids:
            blockers.append(f"{tag}: line_id missing/TBD or duplicated")
        line_ids.add(line_id)
        pid = value(row, "part_id")
        if is_unknown(pid) or pid in part_ids:
            blockers.append(f"{tag}: part_id missing/TBD or duplicated")
        part_ids.add(pid)
        if value(row, "part_class").upper() == "SUBSYSTEM_PLACEHOLDER":
            blockers.append(f"{tag}: subsystem placeholder is not a physical part")
        if value(row, "status").upper() not in APPROVED:
            blockers.append(f"{tag}: status is not APPROVED/RELEASED")
        for field in ("manufacturer", "manufacturer_part_number", "material_grade",
                      "manufacturing_process", "mass_each_g", "actual_country_of_origin",
                      "manufacturing_site", "ownership_screen", "source_evidence_url"):
            if is_unknown(value(row, field)):
                blockers.append(f"{tag}: {field} is unresolved")

        country = " ".join(value(row, "actual_country_of_origin").upper().split())
        if country in CHINA_ORIGIN:
            blockers.append(f"{tag}: China-origin part is prohibited by the project sourcing rule")

        ownership = value(row, "ownership_screen").upper()
        if ownership != "NON_CHINA_VERIFIED":
            blockers.append(f"{tag}: ownership_screen must be NON_CHINA_VERIFIED")

        evidence_url = value(row, "source_evidence_url")
        if not is_unknown(evidence_url) and not is_https_url(evidence_url):
            blockers.append(f"{tag}: source_evidence_url must be a valid HTTPS URL")

        try:
            qty = float(value(row, "quantity_per_parent"))
            if not math.isfinite(qty) or qty <= 0 or not qty.is_integer():
                raise ValueError
        except ValueError:
            blockers.append(f"{tag}: quantity_per_parent is not a positive integer")

        try:
            mass = float(value(row, "mass_each_g"))
            if not math.isfinite(mass) or mass <= 0:
                raise ValueError
        except ValueError:
            blockers.append(f"{tag}: mass_each_g is not a positive verified number")

        digest = value(row, "sha256")
        if not SHA256_RE.fullmatch(digest):
            blockers.append(f"{tag}: sha256 is missing or is not exactly 64 hexadecimal characters")

    instance_ids = set()
    for line, row in enumerate(instance_rows, start=2):
        tag = f"Instance row {line} ({value(row, 'instance_id') or '?'})"
        iid = value(row, "instance_id")
        if is_unknown(iid) or iid in instance_ids:
            blockers.append(f"{tag}: instance_id missing/TBD or duplicated")
        instance_ids.add(iid)
        part_id = value(row, "part_id")
        if part_id not in part_ids or is_unknown(part_id):
            blockers.append(f"{tag}: part_id does not resolve to a BOM part")
        if value(row, "status").upper() not in APPROVED:
            blockers.append(f"{tag}: status is not APPROVED/RELEASED")
        for field in ("assembly_id", "instance_quantity", "installation_location",
                      "orientation_or_datum", "source_cad_ref"):
            if is_unknown(value(row, field)):
                blockers.append(f"{tag}: {field} is unresolved")
        try:
            qty = float(value(row, "instance_quantity"))
            if not math.isfinite(qty) or qty <= 0 or not qty.is_integer():
                raise ValueError
        except ValueError:
            blockers.append(f"{tag}: instance_quantity is not a positive finite integer")

        cad_ref = value(row, "source_cad_ref")
        cad_path = Path(cad_ref)
        if (not is_unknown(cad_ref) and
                (cad_path.is_absolute() or ".." in cad_path.parts)):
            blockers.append(f"{tag}: source_cad_ref must be a repository-relative path without traversal")

    # A non-root parent must resolve to an instance in this same register.
    # This checks hierarchy integrity only; it does not prove assembly fit.
    instance_by_id = {
        value(row, "instance_id"): row
        for row in instance_rows
        if not is_unknown(value(row, "instance_id"))
    }
    root_markers = {"", "ROOT", "NONE", "N/A"}
    parent_map = {}
    for line, row in enumerate(instance_rows, start=2):
        iid = value(row, "instance_id")
        parent = value(row, "parent_instance_id")
        if parent.upper() not in root_markers and parent not in instance_by_id:
            blockers.append(
                f"Instance row {line} ({iid or '?'}): parent_instance_id does not resolve to an instance"
            )
        if iid and parent == iid:
            blockers.append(f"Instance row {line} ({iid}): instance cannot be its own parent")
        if iid and parent.upper() not in root_markers:
            parent_map[iid] = parent

    # Detect cycles without assuming a particular assembly depth.
    for start in parent_map:
        seen = set()
        current = start
        while current in parent_map:
            if current in seen:
                blockers.append(f"Assembly instance hierarchy contains a parent cycle involving {current}")
                break
            seen.add(current)
            current = parent_map[current]

    return blockers


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--bom", type=Path, default=Path(__file__).parents[2] / "engineering/one-person-build/MASTER_BOM.csv")
    parser.add_argument("--instances", type=Path, default=Path(__file__).parents[2] / "engineering/one-person-build/ASSEMBLY_INSTANCE_REGISTER.csv")
    args = parser.parse_args()
    try:
        bom = read_csv(args.bom, BOM_REQUIRED)
        instances = read_csv(args.instances, INSTANCE_REQUIRED)
    except (OSError, UnicodeError, csv.Error, ValueError) as exc:
        print(json.dumps({"status": "INPUT_ERROR", "error": str(exc)}, indent=2))
        return 3

    blockers = audit(bom, instances)
    report = {
        "status": "HOLD" if blockers else "PASS_INPUT_GATE_ONLY",
        "bom_rows": len(bom),
        "assembly_instance_rows": len(instances),
        "blocker_count": len(blockers),
        "blockers": blockers,
        "limitations": [
            "No CAD geometry, interface fit, or mass-property result is validated.",
            "Origin, ownership and source evidence require independent documentary review.",
            "NON_CHINA_VERIFIED is a required assertion field, not proof that the assertion is true.",
            "A PASS is only an input-record gate, not manufacturing release or product validation."
        ]
    }
    print(json.dumps(report, indent=2))
    return 2 if blockers else 0


if __name__ == "__main__":
    raise SystemExit(main())
