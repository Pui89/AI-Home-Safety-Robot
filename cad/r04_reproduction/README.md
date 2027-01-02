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

The GitHub Actions workflow `AI HOME R04 Reference CAD Reproduction` reproduces the STEP exports and static pairwise audit on relevant pull requests. It also runs the separate Rev X1 envelope-only geometry smoke test. These are reproducible reference-geometry checks only; they do not establish a complete Rev X1 assembly, moving clearance, manufacturing tolerances, mass/CoG, FEA, safety or physical EVT.

## Current verified result
- Outer bounding box: 270 × 320 × 304 mm; delta 0/0/0.
- Architecture A development candidate: exactly four 80 mm wheel reference envelopes — two powered fixed wheels on the rear axle and two passive caster wheels on the front axle.
- Wheelbase: 200 mm (front-to-rear Y axis); track: 240 mm (left-to-right X axis). The earlier 240/200 labels were swapped and are corrected here.
- Two motor/gearbox reference envelopes and two passive-caster mounting reference envelopes; none is an approved manufacturer part or connected mechanical interface.
- Static chassis ground clearance: 58 mm (simplified geometry only).
- Static pairwise CAD run: 190 pairs, 0 collisions, 0 non-contact clearance failures, minimum non-contact clearance 3.22 mm, 4 declared mating interfaces.
- 20 individual STEP files read back successfully; URDF XML parses.

## Mandatory camera privacy hardware — not yet modelled

Every image-capturing camera in the final product must have its own dedicated, manually operated physical lens shutter. A shared shutter is not acceptable for multiple cameras. Each camera must also have an independent hardware capture-inhibit path; software-only disabling is insufficient. A closed, unknown or faulted shutter state must fail closed and prevent capture/visual processing/recording/storage/transmission/remote viewing. The owner alone may open each shutter by direct physical action at the device. The current R04 reference CAD does not contain verified camera or shutter parts, does not define their mounts or linkages, and does not prove this requirement. Add one individually identified shutter and one capture-inhibit channel per actual camera only after exact camera MPN and dimensions are approved.

## Engineering limits / HOLD
- Suspension is not modelled; no claim of reliable rough-floor or slippery-floor mobility.
- Traction, slip, braking, slopes, obstacle crossing, tip stability, impact, ingress, fatigue and environmental performance are NOT TESTED.
- Mass/CG, FEA, swept volumes, exact hardware/BOM and non-China COO are NOT VERIFIED.
- Reference motor/battery/compute/sensor envelopes are not approved parts.
- FreeCAD FCStd is not generated in this runtime.
- Manufacturing release is NOT APPROVED.
See `docs/AI_HOME_GLOBAL_DESIGN_BASELINE.md` and `reports/AI_HOME_GLOBAL_DESIGN_QA.json`.


## Latest exact-head reproduction record — 1 January 2027

GitHub Actions run 53011919985 reproduced the reference geometry successfully:
- 20 reference parts and 190 unique static pairs.
- 0 collision pairs and 0 clearance-fail pairs.
- Minimum non-contact clearance 3.22 mm against the configured 3.00 mm reference threshold.
- Reference envelope read-back: 270 × 320 × 304 mm, with zero bounding-box delta.
- Four drive-interface pairs remain OPEN / UNVERIFIED; no motor/shaft/gear/bearing/mount/load path is established.

The separate Rev X1 envelope-only STEP smoke test also passed: one valid solid, 270 × 320 × 304 mm. This single solid is an envelope marker, not a product assembly. It excludes the chassis, wheels, motors, gearboxes, battery/BMS, compute, sensors, wiring, connectors, fasteners, guards, dock and payload. Neither result closes production CAD, dynamic clearance, tolerance, mass/CoG, FEA, safety or manufacturability gates.


## Architecture A reference update — 2 January 2027

The exact-head R04 workflow run [53203832441](https://github.com/Pui89/AI-Home-Safety-Robot/actions/runs/53203832441) completed SUCCESS on PR #206 head 7fd7f7b86349da3110d1233b661911671176fa86.

- Exactly four 80 mm wheel reference envelopes: two powered fixed wheels at the rear axle and two passive caster wheels at the front axle.
- Two motor/gearbox reference envelopes and two passive-caster mounting reference envelopes; wheelbase 200 mm, track 240 mm.
- Static B-rep audit: 20 STEP parts, 190 unique pairs, zero collisions, zero clearance failures, minimum non-contact clearance 3.22 mm, exact 270 × 320 × 304 mm envelope.
- The two powered-wheel interfaces remain HOLD: each motor-to-wheel gap is 25.831 mm and motor-to-chassis gap is 43.382 mm.
- The two passive-caster mount interfaces remain HOLD: swivel bearing, fork, axle, wheel retention and chassis load path are not modeled.
- Generated URDF XML parsed successfully. The reference geometry is not a native FreeCAD master assembly and does not establish physical fit or mobility.

This workflow PASS is limited to reproducible Architecture A reference geometry, static clearance screening and script/test execution. It does not close any product CAD, drive/caster interface, tolerance, FEA, mass/CoG, safety, sourcing or physical verification gate. It does not close any product CAD, drive interface, tolerance, FEA, mass/CoG, safety, sourcing or physical verification gate. The next product CAD work still requires actual approved component geometry and datasheets; unknown MPN/COO/control remains HOLD.
