# AI HOME Area Capacity Planner — Local Test Report

**Date:** 2026-12-29  
**Planner version:** v0.2  
**Execution environment:** ChatGPT-managed local Python/container runtime  
**GitHub Actions:** Not invoked

## Results

- Unit tests: **10 passed, 0 failed**.
- Python bytecode compilation: **passed** (`python -m py_compile tools/area_capacity_planner.py`).
- CLI smoke test: **passed** (`python tools/area_capacity_planner.py 310`).
- Building example: **passed** (`python tools/area_capacity_planner.py 80 310`), returning 4 planning assignments: 1 robot for the 80 m² floor and 3 for the 310 m² floor.

## Test coverage

1. Floor area below target.
2. Exact target boundary.
3. Area just above target rounds up.
4. Large single floor allocates multiple robots to that same floor.
5. Robots are assigned to separate floors in a multi-floor building.
6. Custom target.
7. Reject zero, negative, NaN, positive/negative infinity, boolean and extremely large integer area values.
8. Reject invalid target values, including extremely large integer.
9. Reject empty building input.
10. Accept generator input.

## Interpretation and limitations

The planner implements arithmetic allocation only: `ceil(floor_area / target_m2)` independently for each floor. The assignment rule is **one robot is assigned to one floor only; one floor may require multiple robots**.

The 150 m² value is a proposed design-and-validation target, not measured coverage or validated product performance. Tests do not validate navigation, sensor observation, patrol completion, battery runtime, docking, safety, or customer suitability. No physical prototype test is represented by this report.

## Reproducibility

Run from the repository root:

```bash
python -m unittest tests/test_area_capacity_planner.py -v
python -m py_compile tools/area_capacity_planner.py
python tools/area_capacity_planner.py 80 310
```

This report records local test execution only. It is not a GitHub Actions result or a release approval.