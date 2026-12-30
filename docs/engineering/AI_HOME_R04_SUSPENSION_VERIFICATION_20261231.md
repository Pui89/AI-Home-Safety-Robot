# AI HOME R04 Suspension Verification — 31 Dec 2026

**Overall disposition: DEVELOPMENT / HOLD.** This evidence records generated concept geometry only. It is not a manufacturing release, physical safety validation, or selected-hardware verification.

## Source and CI
- Source commit: `b5f62fe4f2d2eb2c0372a3b2bbe4b9db313adc36`
- Geometry QA workflow: [run 52828125460](https://github.com/Pui89/AI-Home-Safety-Robot/actions/runs/52828125460)
- The workflow job completed successfully because the primary discrete and conservative continuous checks passed. The experimental exact continuous B-rep step is configured as non-blocking and failed; it is **not** counted as PASS.
- Quality Gate and Security Audit on this head: [Quality Gate run 52828125375](https://github.com/Pui89/AI-Home-Safety-Robot/actions/runs/52828125375), [Security Audit run 52828125451](https://github.com/Pui89/AI-Home-Safety-Robot/actions/runs/52828125451).

## Verified geometry results

| Check | Result | Evidence |
|---|---|---|
| Discrete exact B-rep pose audit | **PASS** — 3,264 component/pose checks; 0 findings; minimum clearance 6.324555 mm | [JSON report](evidence/AI_HOME_R04_SUSPENSION_DISCRETE_EXACT_BREP_QA_20261231.json) |
| Continuous-angle interval AABB lower-bound screen | **PASS** — 96 angular intervals; 0 candidates; minimum lower-bound gap 6.324555 mm | [JSON report](evidence/AI_HOME_R04_SUSPENSION_CONTINUOUS_AABB_QA_20261231.json) |
| Experimental exact continuous B-rep revolution | **NOT PROVEN** — OpenCascade raised `Standard_NoSuchObject: Solids are not Processed` for `swing_arm_L_F.step` | [Status record](evidence/AI_HOME_R04_SUSPENSION_EXACT_CONTINUOUS_BREP_STATUS_20261231.json) |

The conservative AABB screen covered:
- 3,072 moving-envelope to static-reference checks.
- 128 pivot-bracket to static-reference checks.
- 1,344 moving-envelope to pivot-bracket checks.
- 24 bracket-to-bracket checks.
- 13,824 cross-corner moving interval-pair checks.

The previous 64 AABB candidates were all same-corner wheel-to-own-pivot-bracket cases caused by loose square wheel AABBs. The latest run replaces that pairwise bound with a conservative full-annulus radial lower bound (the full 360-degree annulus encloses the actual +/-12-degree wheel sweep) plus X-interval separation. The rerun reports zero findings; no clearance threshold was relaxed.

## Scope limits and unresolved interfaces
- Geometry is generated concept STEP only. The continuous AABB screen is a conservative lower-bound enclosure, not exact continuous B-rep proof.
- Same-corner swing-arm/pivot-bracket and swing-arm/wheel axle interfaces remain excluded as intentional joint regions pending detailed design.
- No bearing, axle, fastener, spring/damper, tolerance stack, cable or guard geometry is validated.
- No loads, FEA, fatigue, mass/CG, floor contact, traction, braking, stability, thermal, ingress or physical test is complete.
- No physical prototype exists in the evidence set.

## Remaining engineering blockers
1. Bearing/pivot/axle/fastener design requires validated radial/axial/shock/lateral loads, braking torque, duty life, exact manufacturer MPNs and official datasheets.
2. Spring/damper sizing requires measured sprung mass per corner, ride frequency, wheel/spring travel, motion ratio, sag and damping target.
3. Load transfer, FEA and fatigue require defined load cases, material grades/allowables, realistic boundary/contact conditions and mesh convergence.
4. Mass/CG requires material/density and supplier-mass evidence, then physical measurement.
5. BOM/MPN/COO/ownership-control evidence remains unverified; apply ZCOR-6 (unresolved origin/control = HOLD or exclude).
6. EVT/DVT requires a physical prototype, calibrated equipment, approved acceptance limits, raw data and reviewed retests.

**Decision: HOLD.** Keep PR #202 DRAFT and UNMERGED. A successful geometry screen does not authorize procurement, fabrication, energization, EVT or Manufacturing Release.
