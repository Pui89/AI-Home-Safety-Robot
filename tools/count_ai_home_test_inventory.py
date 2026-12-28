#!/usr/bin/env python3
"""Count authored unittest methods; this is static inventory, not test execution."""
from __future__ import annotations

import json
import re
from pathlib import Path


PATTERN = re.compile(r"^\s+def (test_[A-Za-z0-9_]+)\s*\(", re.MULTILINE)


def count_inventory(root: Path) -> dict:
    tests_dir = root / "tests"
    files = []
    for path in sorted(tests_dir.rglob("test*.py")):
        content = path.read_text(encoding="utf-8")
        methods = PATTERN.findall(content)
        files.append({
            "path": path.relative_to(root).as_posix(),
            "test_methods": len(methods),
            "method_names": methods,
        })
    return {
        "status": "STATIC_SOURCE_INVENTORY_ONLY",
        "test_file_count": len(files),
        "test_method_count": sum(item["test_methods"] for item in files),
        "files": files,
        "warning": "Method counts are not execution counts or passing tests.",
    }


def main() -> int:
    root = Path(__file__).resolve().parents[1]
    print(json.dumps(count_inventory(root), indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
