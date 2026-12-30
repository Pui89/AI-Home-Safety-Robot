# AI HOME R04-A — Suspension Concept & Kinematic Sweep

**Status: concept only; engineering HOLD; not approved for prototype manufacture.**

## Corrected concept geometry (0.2)
- Four independent short swing arms, one per wheel; lateral pivot axis parallel to X.
- Outboard pivot: X = ±105 mm, Y = ±48 mm, Z = 78 mm.
- Neutral wheel centres: X = ±120 mm, Y = ±100 mm, Z = 40 mm.
- 80 mm diameter × 25 mm wide wheel reference envelope.
- Generated swing arm is a 5 mm-radius capsule solid; pivot cheek plates are 4 × 22 × 18 mm concept envelopes.
- Angular travel ±12°.

## Reproducible checks
```bash
python build_ai_home_r04.py
python suspension_sweep.py
python tools/suspension_exact_brep_pose_sweep.py
python tools/suspension_aabb_swept_check.py
python -m py_compile build_ai_home_r04.py suspension_sweep.py tools/suspension_exact_brep_pose_sweep.py tools/suspension_aabb_swept_check.py
```

## Verification scope
- Generator exports four swing-arm, four wheel and four bracket STEP files plus one 16-solid assembly and reads all 13 STEP files back.
- Exact B-rep workflow imports the generated arm/wheel/bracket STEP solids, rotates the arm and wheel about the pivot at 1-degree poses, and checks against 16 rebuilt static R04 STEP reference components. Static brackets are checked separately. Axle and pivot interfaces are intentional and excluded from collision checks.
- A separate analytic interval AABB workflow encloses the idealized arm and wheel envelopes continuously between each adjacent degree boundary and screens against 17 manually transcribed static component bounds. This is a conservative broad-phase bound, not exact continuous B-rep swept-volume proof.
- Passing these checks means only the generated concept geometry passes the stated checks. It does not validate selected hardware or production tolerances.

## Remaining engineering HOLD
- Replace reference envelopes with verified hardware geometry and supplier datasheets; design detailed pivot/axle/bearing/fastener interfaces and spring/damper system.
- Compare static component AABBs against exported STEP bounds automatically and close any mismatch.
- Exact continuous B-rep swept-volume or validated CAD kernel swept-solid analysis remains unproven.
- Tolerance stack, deflection, load transfer, FEA, fatigue, mass/CG, coupled chassis motion and floor contact.
- Traction, braking, slope, tip stability, obstacle, recovery, impact, ingress, thermal and environmental physical tests.
- Verified BOM/MPN/COO, non-China ownership/control evidence, physical prototype and manufacturing release.

Recovery/tow points, bumper energy absorption, service modules and environmental sealing are not yet engineered or tested. No IP rating, impact rating, obstacle capability or service-life claim is made.

**Decision: HOLD — concept engineering only.**
