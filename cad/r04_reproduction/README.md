# AI HOME — Global Design Baseline

**Single external envelope:** **270 × 320 × 304 mm (W × D × H)**.

## Reproduce and verify
```bash
python build_ai_home_r04.py
python tools/pairwise_clearance_audit.py
python suspension_sweep.py
python tools/suspension_exact_brep_pose_sweep.py
python tools/suspension_continuous_brep_sweep.py
python tools/suspension_aabb_swept_check.py
python -m py_compile build_ai_home_r04.py tools/pairwise_clearance_audit.py suspension_sweep.py tools/suspension_exact_brep_pose_sweep.py tools/suspension_continuous_brep_sweep.py tools/suspension_aabb_swept_check.py
```

## Static CAD baseline
- 20 STEP parts; 190 unique pairs.
- 0 volumetric intersections; 0 non-contact clearance failures.
- Minimum non-contact clearance 3.22 mm; 4 declared mating interfaces.
- Exact envelope 270 × 320 × 304 mm.

## Suspension concept 0.2
- Four generated swing-arm capsule solids, four wheel solids and four static pivot-bracket concepts.
- Pivot X = ±105 mm, Y = ±48 mm, Z = 78 mm; wheel centres X = ±120 mm, Y = ±100 mm, Z = 40 mm.
- ±12° angular travel; 25 discrete poses per corner.
- 13 STEP files read back; master concept assembly contains 16 solids.
- Discrete exact B-rep pose checks are sampled at 1-degree poses.
- New continuous B-rep workflow uses OpenCascade revolution of imported STEP solids through the full angular interval; checks against 16 static R04 STEP components, pivot brackets, bracket pairs and cross-corner moving geometry. Same-corner pivot/axle interfaces remain unvalidated.
- Analytic interval AABB is a separate conservative broad-phase cross-check, not exact B-rep proof.

## Fast-track closure
See docs/AI_HOME_R04_SUSPENSION_FAST_TRACK.md and docs/AI_HOME_R04_SUSPENSION_CLOSURE_MATRIX.md. Spring/damper and mass/CG worksheets are under reports/. All missing supplier, load, physical and tolerance evidence remains HOLD.

## Release HOLD
Reference hardware geometry, detailed joints, spring/damper, tolerances, deflection, FEA, fatigue, mass/CG, verified BOM/MPN/COO, non-China ownership/control evidence, physical prototype, and performance/safety testing remain open. Manufacturing release is not approved.
