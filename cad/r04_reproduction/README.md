# AI HOME R04 — CAD Source Intake and Reproduction

**Status:** historical R04 source reproduced; Rev X1 reconciliation FAIL/HOLD. FreeCAD conversion macro supplied but not executed in this environment.

## Contents
- `build_ai_home_r04.py`: preserved CadQuery source.
- `tools/cad_source_audit.py`: STEP round-trip, solid validity, dimensions and SHA-256 audit.
- `tools/freecad_step_to_native.FCMacro`: FreeCAD macro to create a STEP-derived assembly FCStd plus one FCStd per part.
- `reports/R04_SOURCE_REPRODUCIBILITY_QA.json`: machine-readable verification report.

## Reproduce
```bash
python build_ai_home_r04.py
python tools/cad_source_audit.py
```

## Runtime verification
- CadQuery source execution: PASS.
- 20 individual STEP exports: PASS; each is one valid solid.
- Master compound STEP read-back: PASS; 20 solids, 0 invalid.
- Measured envelope: **260 × 315 × 330 mm**.
- Rev X1 owner target: **270 × 320 × 304 mm**.
- Difference (source minus target): **−10 / −5 / +26 mm**.

## Limits
This is historical R04, not a repaired Rev X1 model. Do not stretch or pad the geometry to meet the target. FreeCAD is not installed in the execution runtime; therefore no FCStd was generated or verified. The macro creates STEP-derived BRep documents and internal assembly links; it cannot recover the original parametric feature history. The **3.13 mm** discrepancy remains unresolved because its source file, axis, datum and measurement method are not identified in the available QA evidence.

No mass/CG, interference, FEA, materials, COO, physical test, EVT or manufacturing release is claimed.
