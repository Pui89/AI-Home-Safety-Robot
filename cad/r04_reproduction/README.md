# AI HOME — Dimension Reconciliation

**Target outer envelope:** **270 × 320 × 304 mm (W × D × H)**.

This revision updates the historical R04-derived concept geometry to match the provisional Rev X1 envelope. It is an envelope reconciliation, not a validated design freeze or manufacturing release.

## Geometry changes
- Perimeter bumper rails now define 270 mm width and 320 mm depth.
- Body shell height reduced from 190 mm to 164 mm.
- Top cover occupies Z=284..292 mm.
- E-stop reference geometry occupies Z=292..304 mm.
- CAD source regenerates 20 individual STEP parts and a 20-solid master compound STEP.

## Reproduce and audit
```bash
python build_ai_home_r04.py
python tools/cad_source_audit.py
```

The audit checks all 20 individual STEP readbacks, master STEP solid validity, and exact outer bounding box against 270 × 320 × 304 mm.

## Verification limits
- Envelope geometry reconciliation: PASS in the local CadQuery 2.8.0 run (270 × 320 × 304 mm; delta 0/0/0).
- Internal fit, inter-part interference, clearances, mass/CG, FEA, traction/braking/stability, physical EVT and hardware/COO: NOT VERIFIED.
- FreeCAD FCStd: NOT GENERATED; FreeCAD runtime is unavailable. The supplied macro creates STEP-derived BRep documents and links, not recovered parametric history.
- Historical 3.13 mm discrepancy: UNRESOLVED. The original comparison file, axis, datum and measurement method are not present; this envelope correction does not establish its cause.
- Manufacturing release: NOT APPROVED.
