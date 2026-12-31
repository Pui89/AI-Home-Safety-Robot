# AI HOME — Global Design Baseline

**Single external envelope:** **270 × 320 × 304 mm (W × D × H)**.

This iteration develops the R04-derived concept toward a global home/office/facility robot. It updates the wheel and chassis envelopes, preserves the common external dimensions, and adds an all-pairs static B-rep collision/clearance audit.

## Reproduce and verify
```bash
python build_ai_home_r04.py
python tools/pairwise_clearance_audit.py
python -m py_compile build_ai_home_r04.py tools/pairwise_clearance_audit.py
```

The pairwise audit checks all 190 unique pairs across 20 STEP parts. It fails on any volumetric intersection, any non-contact clearance below 3.0 mm, or any envelope mismatch.

## Current verified result
- Outer bounding box: 270 × 320 × 304 mm; delta 0/0/0.
- Four 80 mm wheel reference envelopes; 240 mm wheelbase; 200 mm track.
- Static chassis ground clearance: 58 mm (simplified geometry only).
- Static pairwise CAD run: 190 pairs, 0 collisions, 0 non-contact clearance failures, minimum non-contact clearance 3.22 mm, 4 declared mating interfaces.
- 20 individual STEP files read back successfully; URDF XML parses.

## Engineering limits / HOLD
- Suspension is not modelled; no claim of reliable rough-floor or slippery-floor mobility.
- Traction, slip, braking, slopes, obstacle crossing, tip stability, impact, ingress, fatigue and environmental performance are NOT TESTED.
- Mass/CG, FEA, swept volumes, exact hardware/BOM and non-China COO are NOT VERIFIED.
- Reference motor/battery/compute/sensor envelopes are not approved parts.
- FreeCAD FCStd is not generated in this runtime.
- Manufacturing release is NOT APPROVED.
See `docs/AI_HOME_GLOBAL_DESIGN_BASELINE.md` and `reports/AI_HOME_GLOBAL_DESIGN_QA.json`.
