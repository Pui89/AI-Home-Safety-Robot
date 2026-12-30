# AI HOME — Global Design Baseline

**Single external envelope:** **270 × 320 × 304 mm (W × D × H)**.

## Reproduce and verify

```bash
python build_ai_home_r04.py
python tools/pairwise_clearance_audit.py
python suspension_sweep.py
python tools/suspension_aabb_swept_check.py
python -m py_compile build_ai_home_r04.py tools/pairwise_clearance_audit.py suspension_sweep.py tools/suspension_aabb_swept_check.py
```

## Static CAD baseline
- 20 STEP parts; 190 unique pairs.
- 0 volumetric intersections; 0 non-contact clearance failures.
- Minimum non-contact clearance 3.22 mm; 4 declared mating interfaces.
- Exact envelope 270 × 320 × 304 mm.

## Suspension concept 0.2
- Four short swing-arm concept envelopes, pivot X = ±105 mm (outboard correction), Y = ±48 mm, Z = 78 mm.
- 80 mm wheel envelopes; ±12° concept angular travel.
- 25 samples per wheel; 100 wheel-centre samples.
- 13 STEP exports re-imported; master contains 16 solids.
- Conservative AABB screen: 3,400 moving-envelope/component checks including motor reference envelopes; minimum lower-bound gap 10.0 mm; zero candidates below 3 mm. This is a discrete broad-phase screen, not continuous proof.
- The separate OpenCascade pose workflow checks a 5 mm-radius capsule proxy (not the actual CAD swing arm) against 16 static reference components at discrete 1-degree poses. A proxy PASS is not actual-arm clearance proof.

## Release HOLD
Suspension remains a concept and is not fully integrated into the R04 master assembly. Actual-arm collision integration, continuous swept-volume proof, spring/damper sizing, axle/bearing/fastener design, bracket load transfer, FEA, mass/CG, verified BOM and non-China COO remain open. Slippery/rough-floor traction, braking, slope, obstacle, recovery, impact, ingress, fatigue, thermal and environmental performance have not been physically tested. Tow/recovery points, replaceable service modules, bumper energy absorption and environmental seals are not yet engineered. Manufacturing release is not approved.

See `docs/AI_HOME_GLOBAL_DESIGN_BASELINE.md`, `docs/AI_HOME_SUSPENSION_CONCEPT.md`, `reports/AI_HOME_SUSPENSION_SWEEP_QA.json` and `reports/AI_HOME_SUSPENSION_AABB_SWEPT_QA.json`.
