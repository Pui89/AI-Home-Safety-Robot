# AI HOME — Global Design Baseline

**Single external envelope:** **270 × 320 × 304 mm (W × D × H)**.

This R04 iteration develops the global home/office/facility robot concept and includes static B-rep collision/clearance screening plus a separate first-pass suspension concept.

## Reproduce and verify

```bash
python build_ai_home_r04.py
python tools/pairwise_clearance_audit.py
python suspension_sweep.py
python -m py_compile build_ai_home_r04.py tools/pairwise_clearance_audit.py suspension_sweep.py
```

## Existing static CAD gate
- 20 STEP parts; 190 unique pairs.
- 0 volumetric intersections; 0 non-contact clearance failures.
- Minimum non-contact clearance 3.22 mm; 4 declared mating interfaces.
- Exact envelope 270 × 320 × 304 mm.

## New suspension concept gate
- Four short swing arms with lateral pivots; ±12° concept angular travel.
- 25 samples per wheel; 100 wheel-centre kinematic samples.
- 13 STEP exports re-imported successfully; master assembly contains 16 solids.
- Python compile and local generator checks passed.

## Release HOLD
The suspension concept is not yet integrated into the R04 master assembly. Full swept-solid interference against chassis/body/cables/guards, spring/damper sizing, axle/bearing/fastener design, mount strength, FEA, mass/CG, exact BOM and non-China COO remain unverified. Physical traction, slip, braking, slope, obstacle, tip, impact, ingress, fatigue and environmental tests have not been run. Manufacturing release is not approved.

See `docs/AI_HOME_GLOBAL_DESIGN_BASELINE.md`, `docs/AI_HOME_SUSPENSION_CONCEPT.md` and `reports/AI_HOME_SUSPENSION_SWEEP_QA.json`.
