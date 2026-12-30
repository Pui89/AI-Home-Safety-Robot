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
python tools/suspension_continuous_brep_sweep.py
python tools/suspension_aabb_swept_check.py
```

## Verification scope
- Generator exports four swing-arm, four wheel and four bracket STEP files plus one 16-solid assembly and reads all 13 STEP files back.
- Discrete exact B-rep workflow checks imported generated STEP arm/wheel/bracket geometry at 1-degree poses.
- New continuous workflow revolves each imported generated arm and wheel STEP solid through the full -12° to +12° interval using OpenCascade. It checks swept solids against 16 static R04 reference STEP components, non-own pivot brackets, bracket-to-bracket pairs and cross-corner moving solids.
- Same-corner arm-to-pivot-bracket and arm-to-wheel axle regions are intentional interfaces and remain explicitly unvalidated pending detailed joint design.
- Interval AABB remains a separate conservative broad-phase cross-check, not exact continuous B-rep proof.
- A PASS applies only to idealized generated concept STEP geometry, not selected hardware, tolerances or product safety.

## Remaining engineering HOLD
- Detailed pivot/axle/bearing/fastener interfaces and supplier hardware.
- Spring/damper sizing using verified sprung mass, motion ratio, travel and damping target.
- Load transfer, hand calculations, FEA, fatigue, material allowables and tolerance stack.
- Mass/CG with verified material densities and supplier masses.
- Verified BOM/MPN/COO and non-China ownership/control evidence.
- Physical prototype, calibrated test equipment and performance/safety tests.

No obstacle, braking, stability, impact, ingress, thermal, environmental or service-life claim is made.

**Decision: HOLD — concept engineering only.**
