# AI HOME Phase 2.2 — CAD Validator Path Correction

**Date:** 2027-01-02  
**Repository:** `Pui89/AI-Home-Safety-Robot`  
**Branch:** `phase2/local-cad-reproduction-evidence-20270102`  
**Status:** SOURCE CORRECTION COMMITTED — FULL CAD VALIDATION NOT YET RE-RUN

## Finding

The R04 generator `cad/r04_reproduction/build_ai_home_r04.py` sets its project root to `cad/r04_reproduction` and writes part STEP files to:

- `cad/r04_reproduction/cad/parts/`
- `cad/r04_reproduction/cad/step/`
- `cad/r04_reproduction/reports/`

The Phase 2.1 validator at `tools/validate_phase2_1_cad_package.py` previously resolved these inputs from repository-root `cad/parts` and `cad/step`. Those paths do not match the generator's declared output paths. Therefore the prior validator source was internally inconsistent with the R04 generator and could fail to locate the intended package.

## Corrective implementation

The validator now defines:

- `REPO_ROOT = Path(__file__).resolve().parents[1]`
- `CAD_ROOT = REPO_ROOT / "cad" / "r04_reproduction"`
- `PARTS = CAD_ROOT / "cad" / "parts"`
- `STEPS = CAD_ROOT / "cad" / "step"`
- `REPORTS = CAD_ROOT / "reports"`

It also uses explicit exceptions instead of bare `assert` statements, retains the 20-part / exactly-four-wheel / 270 × 320 × 304 mm provisional envelope gates, checks the 20-solid master STEP and non-empty STL, and records SHA-256 hashes and limitations.

## Commits

- Validator path correction: `991a98b386e0a065c99bd3bfef9dafda545b0d40`
- Expanded source contract tests: `c0f254c3b26b8d668e2ad6821fda91596ccde2f2`

## Verification status

- Source paths reconciled against the R04 generator: **IMPLEMENTED**.
- Seven contract test cases are present in `tests/test_phase2_1_contracts.py`: **TESTS WRITTEN / NOT YET RUN FROM A COMPLETE REPOSITORY CHECKOUT**.
- A separate isolated source-fragment check exercised seven corresponding assertions: **7/7 assertions passed**. This is not a substitute for running the committed test file against the complete repository.
- CadQuery package validation after the path correction: **NOT TESTED**; a complete checkout with the STEP assets and CadQuery runtime is required.
- FreeCAD macro execution and native `.FCStd` creation: **NOT TESTED**.
- Rev X2 42 mm height discrepancy: **HOLD**. The original Rev X2 STL and authoritative native assembly are still not located in the inspected evidence. No speculative geometry repair was made.

## Release boundary

This correction does not establish a new CAD geometry PASS, native FreeCAD assembly, FEA, mass/CoG, swept-volume clearance, physical EVT, supplier/COO evidence, or manufacturing readiness. AI HOME remains **DEVELOPMENT / PRE-EVT / NOT FOR MANUFACTURE**.
