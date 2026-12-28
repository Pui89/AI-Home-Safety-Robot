# AI HOME Area Capacity Planner — Local Test Report

**Date:** 2026-12-29  
**Planner version:** v0.2  
**Execution environment:** ChatGPT-managed local Python/container runtime  
**GitHub Actions:** Not invoked (quota exhausted)

## Latest results

- Unit tests: **11 passed, 0 failed**.
- Python bytecode compilation: **passed** for planner and test module.
- CLI smoke test: **passed** for three-floor input `100 100 300`; output was **1, 1, 2 robots per floor; 4 total**.
- Founder examples are included as automated assertions: one 100 m² floor → 1; two 100 m² floors → 2 total; one 300 m² floor → 2.
- Invalid-input coverage includes zero, negative, NaN, infinities, boolean and extremely large integer inputs.

## Test coverage

1. Floor area below target.
2. Exact 150 m² boundary.
3. Area just above target rounds up.
4. Large single floor allocates multiple robots to that same floor.
5. Robots are assigned independently by floor.
6. Custom target.
7. Reject invalid area values, including extremely large integers.
8. Reject invalid target values, including extremely large integers.
9. Reject empty building input.
10. Accept generator input.
11. Verify all three founder-approved allocation examples.

## Test-harness correction

The earlier test used the extremely large integer itself as a `unittest.subTest` parameter. On Python builds with the integer-to-string digit safety limit, rendering that subtest parameter raised an error before the planner assertion ran. The test now uses short descriptive labels while preserving the huge-integer rejection check. This was a test-reporting defect, not a planner arithmetic failure.

## Interpretation and limitations

The planner implements arithmetic allocation only: `ceil(floor_area / target_m2)` independently for each floor. The assignment rule is **one robot is assigned to one floor only; one floor may require multiple robots**.

The 150 m² value is a proposed design-and-validation target, not measured coverage or validated product performance. Tests do not validate navigation, sensor observation, patrol completion, battery runtime, docking, safety, or customer suitability. No physical prototype test is represented by this report.

## Reproducibility

Run from the repository root:

```bash
python -m unittest tests/test_area_capacity_planner.py -v
python -m py_compile tools/area_capacity_planner.py tests/test_area_capacity_planner.py
python tools/area_capacity_planner.py 100 100 300
```

This report records local test execution only. It is not a GitHub Actions result or a release approval.
