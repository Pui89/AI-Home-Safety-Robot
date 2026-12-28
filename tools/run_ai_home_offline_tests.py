#!/usr/bin/env python3
"""Run AI HOME's stdlib unittest suite locally without GitHub Actions."""
from __future__ import annotations

import argparse
import json
import sys
import unittest
from pathlib import Path


def run_suite(root: Path, pattern: str = "test*.py", verbosity: int = 2) -> int:
    root = root.resolve()
    tests_dir = root / "tests"
    if not tests_dir.is_dir():
        print(json.dumps({"status": "ERROR", "reason": "TESTS_DIRECTORY_NOT_FOUND",
                          "root": str(root)}, indent=2))
        return 2

    for candidate in (root, root / "src"):
        if str(candidate) not in sys.path:
            sys.path.insert(0, str(candidate))

    loader = unittest.defaultTestLoader
    suite = loader.discover(
        start_dir=str(tests_dir),
        pattern=pattern,
        top_level_dir=str(root),
    )
    runner = unittest.TextTestRunner(stream=sys.stderr, verbosity=verbosity)
    result = runner.run(suite)
    report = {
        "status": "PASS" if result.wasSuccessful() else "FAIL",
        "tests_run": result.testsRun,
        "failures": len(result.failures),
        "errors": len(result.errors),
        "skipped": len(result.skipped),
        "expected_failures": len(result.expectedFailures),
        "unexpected_successes": len(result.unexpectedSuccesses),
        "failure_test_ids": [case.id() for case, _ in result.failures],
        "error_test_ids": [case.id() for case, _ in result.errors],
        "note": "Local unittest execution only; no hardware, HIL, model inference or certification.",
    }
    print(json.dumps(report, indent=2, sort_keys=True))
    return 0 if result.wasSuccessful() else 1


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parents[1])
    parser.add_argument("--pattern", default="test*.py")
    parser.add_argument("--verbosity", type=int, choices=(0, 1, 2), default=2)
    args = parser.parse_args()
    return run_suite(args.root, args.pattern, args.verbosity)


if __name__ == "__main__":
    raise SystemExit(main())
