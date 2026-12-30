# AI HOME R04-A — Suspension Concept & Kinematic Sweep

**Status: concept only; not approved for prototype manufacture.**

## Concept geometry
- Four independent short swing arms, one per wheel.
- Lateral pivot axis parallel to X.
- Pivot reference coordinates: X = ±80 mm, Y = ±48 mm, Z = 78 mm.
- Neutral wheel-centre coordinates: X = ±120 mm, Y = ±100 mm, Z = 40 mm.
- 80 mm diameter × 25 mm wide wheel reference envelope.
- Swing-arm envelope represented by a 5 mm radius capsule.
- First-pass angular travel: ±12°, sampled every 1°.

The geometry is derived from the R04 external envelope of 270 × 320 × 304 mm. The arm and bracket geometry is a packaging concept only. Bracket-to-chassis load transfer, bearings, axle retention, elastomer spring/damper and fasteners are not designed.

## Reproducible build and checks
From this directory:

```bash
python suspension_sweep.py
python -m py_compile suspension_sweep.py
```

The generator creates four swing arms, four wheel envelopes and four pivot brackets as individual STEP files, plus a master STEP assembly. It re-imports every STEP file and verifies that the master contains 16 solids. It evaluates 25 angular samples for each of four wheels (100 wheel-centre samples total).

## What passed
- Four modules generated.
- All four wheels sampled at 25 angles from −12° to +12°.
- 100 kinematic wheel-centre samples generated.
- 13 STEP files exported and read back; master assembly contains 16 solids.
- Python compilation passed in the local build environment.

## What is not verified
- Full CAD interference/clearance against the merged R04 chassis and body.
- Moving swept-solid intersection of arm, tyre, bracket, body, cable and guards.
- Spring/damper rate, preload, stroke, damping, fatigue life or thermal behaviour.
- Bearing, axle, fastener and chassis mount strength; FEA and tolerance stack.
- Four-wheel coupled contact on uneven floors, carpet, slippery floors or obstacles.
- Braking, slope, tip stability, impact, ingress, fatigue and environmental tests.
- Exact hardware BOM, non-China COO, physical prototype and manufacturing release.

**Decision: HOLD.** The kinematic generator and STEP exports are reproducible concept artifacts, not proof of terrain capability or safety. Do not approve a physical prototype from this package alone.
