# AI HOME R04-A — Suspension Concept & Kinematic Sweep

**Status: concept only; engineering HOLD; not approved for prototype manufacture.**

## Corrected concept geometry (0.2)
- Four independent short swing arms, one per wheel; lateral pivot axis parallel to X.
- **Outboard pivot coordinates:** X = ±105 mm, Y = ±48 mm, Z = 78 mm. This replaces the original ±80 mm pivot that intersected the lower-tray envelope.
- Neutral wheel-centre coordinates: X = ±120 mm, Y = ±100 mm, Z = 40 mm.
- 80 mm diameter × 25 mm wide wheel reference envelope.
- Swing-arm envelope represented by a 5 mm radius capsule; pivot cheek plates are 4 × 22 × 18 mm concept envelopes.
- First-pass angular travel: ±12°, sampled every 1°.

The outboard pivot correction is a packaging change only. It does not establish load capacity, durability, suspension tuning or terrain performance.

## Reproducible build and checks

```bash
python suspension_sweep.py
python tools/suspension_aabb_swept_check.py
python -m py_compile suspension_sweep.py tools/suspension_aabb_swept_check.py
```

The generator creates four swing arms, four wheel envelopes and four pivot brackets as STEP files and re-imports all 13 STEP files. The master STEP contains 16 solids. The kinematic model evaluates 25 angular samples per wheel (100 wheel-centre samples total).

## Local verification results
- STEP export/read-back: 13/13 PASS; master: 16 solids.
- Python compilation: PASS.
- Conservative swept AABB screening: **3,400** moving-envelope/component checks, including four motor reference envelopes; 0 candidates below 3 mm.
- Minimum AABB lower-bound gap: **10.0 mm**.
- Pivot bracket cheek screening: 0 candidates below 3 mm.
- The AABB result is a conservative broad-phase screen for the encoded idealized geometry, not continuous exact B-rep swept-volume proof.

## Remaining Engineering HOLD
- Continuous swept-solid collision test against full detailed assembly, moving bracket/bearing hardware, cables and guards.
- Spring/damper rate, preload, stroke, damping, fatigue life and thermal behaviour.
- Bearing, axle, fastener, bracket-to-chassis load transfer, tolerance stack and FEA.
- Measured mass/CG and dynamic stability.
- Four-wheel coupled contact on uneven floors, carpet, slippery floors or obstacles.
- Braking, slope, tip stability, impact, ingress, fatigue, thermal and environmental tests.
- Verified hardware BOM, non-China COO, physical prototype and manufacturing release.

## Other requested domains
Recovery/tow points, bumper impact load path, replaceable field-service modules and dust/water protection are not yet engineered or physically tested. No IP rating, impact rating, obstacle capability or service-life claim is made.

**Decision: HOLD.** The corrected geometry passes only the first-pass kinematic and conservative AABB packaging screen. Do not approve a physical prototype from this package alone.
