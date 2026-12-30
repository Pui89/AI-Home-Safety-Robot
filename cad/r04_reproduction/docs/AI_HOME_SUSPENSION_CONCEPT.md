# AI HOME R04-A — Suspension Concept & Kinematic Sweep

**Status: concept only; engineering HOLD; not approved for prototype manufacture.**

## Corrected concept geometry (0.2)
- Four independent short swing arms, one per wheel; lateral pivot axis parallel to X.
- **Outboard pivot coordinates:** X = ±105 mm, Y = ±48 mm, Z = 78 mm. This replaces the original ±80 mm pivot that intersected the lower-tray envelope.
- Neutral wheel-centre coordinates: X = ±120 mm, Y = ±100 mm, Z = 40 mm.
- 80 mm diameter × 25 mm wide wheel reference envelope.
- Swing-arm envelope represented in the concept generator by a 5 mm radius capsule; pivot cheek plates are 4 × 22 × 18 mm concept envelopes.
- First-pass angular travel: ±12°, sampled every 1°.

The outboard pivot correction is a packaging change only. It does not establish load capacity, durability, suspension tuning or terrain performance.

## Reproducible build and checks

```bash
python suspension_sweep.py
python tools/suspension_aabb_swept_check.py
python -m py_compile suspension_sweep.py tools/suspension_aabb_swept_check.py
```

The generator creates four swing-arm concept envelopes, four wheel envelopes and four pivot brackets as STEP files and re-imports all 13 STEP files. The master STEP contains 16 solids. The kinematic model evaluates 25 angular samples per wheel (100 wheel-centre samples total).

## Verification scope — important distinction
- Generator STEP export/read-back: 13/13; master: 16 solids (reported by the generator's QA).
- Python compilation and the conservative AABB screen are separate checks.
- The exact-pose workflow performs OpenCascade B-rep intersection/distance operations on a **5 mm-radius capsule proxy** between pivot and axle centre, against 16 rebuilt static reference components.
- It does **not** test the actual generated swing-arm solid, wheels, brackets, axle, bearings, fasteners, springs, cables or guards. Therefore its result is a proxy-clearance check only, not proof that the real suspension arm clears the chassis.
- The 1-degree sampling is discrete; it is not continuous swept-volume proof.
- Any passing proxy result must not be represented as actual-arm clearance or hardware validation.

## Remaining Engineering HOLD
- Replace the capsule proxy with the actual CAD swing-arm solid and include moving bracket/bearing hardware, wheels, cables and guards in a documented collision matrix.
- Prove clearance between samples using a conservative continuous swept-volume method or a validated interval bound.
- Spring/damper rate, preload, stroke, damping, fatigue life and thermal behaviour.
- Bearing, axle, fastener, bracket-to-chassis load transfer, tolerance stack and FEA.
- Measured mass/CG and dynamic stability.
- Four-wheel coupled contact on uneven floors, carpet, slippery floors or obstacles.
- Braking, slope, tip stability, impact, ingress, fatigue, thermal and environmental tests.
- Verified hardware BOM, non-China COO, physical prototype and manufacturing release.

## Other requested domains
Recovery/tow points, bumper impact load path, replaceable field-service modules and dust/water protection are not yet engineered or physically tested. No IP rating, impact rating, obstacle capability or service-life claim is made.

**Decision: HOLD.** The corrected geometry passes only the stated first-pass concept and proxy screens. Do not approve a physical prototype from this package alone.
