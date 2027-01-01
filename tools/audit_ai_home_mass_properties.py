#!/usr/bin/env python3
"""Fail-closed mass-properties audit for AI HOME Prototype 1."""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
from ai_home_engineering_calculations import audit_mass_properties_csv


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--input",
        type=Path,
        default=ROOT / "engineering/one-person-build/AI_HOME_MASS_PROPERTIES_INPUT.csv",
    )
    args = parser.parse_args()
    try:
        result = audit_mass_properties_csv(args.input)
        result["input_path"] = str(args.input)
        result["input_sha256"] = hashlib.sha256(args.input.read_bytes()).hexdigest()
    except (OSError, UnicodeError, ValueError) as exc:
        print(json.dumps({"status": "INPUT_ERROR", "error": str(exc)}, indent=2))
        return 3
    print(json.dumps(result, indent=2, ensure_ascii=False))
    return 0 if result["status"] == "CALCULATION_ONLY_WITHIN_TARGET_BAND" else 2


if __name__ == "__main__":
    raise SystemExit(main())
