# AI HOME Offline Verification Tools V1.0

These dependency-free Python scripts support local verification without consuming GitHub Actions minutes.

## Static test inventory

From the repository root:

```bash
python tools/count_ai_home_test_inventory.py
```

This counts methods named `test_*` in `tests/test*.py`. It does not execute tests and cannot report pass/fail.

## Local unit test execution

From the repository root:

```bash
python tools/run_ai_home_offline_tests.py
```

Optional flags:

```bash
python tools/run_ai_home_offline_tests.py --verbosity 1
python tools/run_ai_home_offline_tests.py --pattern "test_ai_home_*.py"
```

The runner uses only the Python standard library and emits a JSON summary. A nonzero exit code means at least one test failed or errored. Run this in a clean, supported Python environment with all repository test dependencies installed. No GitHub Actions workflow is required.

## Scope boundary

Passing unit tests only verifies the exercised software contracts. It does not establish model accuracy, sensor calibration, ROS 2 integration, physical safety, stopping distance, battery/EMC compliance, HIL qualification, manufacturability or regulatory conformity. Preserve complete stdout/stderr, Python version, OS, repository commit and dependency versions as evidence.
