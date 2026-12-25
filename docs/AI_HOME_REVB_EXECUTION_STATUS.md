# AI HOME Rev B — Execution Status

**Review date:** 2026-12-25 (Asia/Bangkok)  
**Working branch:** `feat/ai-home-rev-b-real-hardware-implementation`  
**Website branch:** `feat/ai-home-rev-b-hardware-status`  
**Evidence rule:** No evidence means NOT VERIFIED. Branch changes are not merged into the default branch or live website.

## Current status

| Workstream | Status | Evidence / boundary |
|---|---|---|
| Rev B engineering baseline | IMPLEMENTED | Controlled 270 × 320 × 304 mm nominal envelope; 4–6 kg target; 10 kg absolute ceiling; payload TBD |
| English README | IMPLEMENTED | Current targets and artifact links updated |
| Thai README | IMPLEMENTED | Rev B status and evidence boundaries added |
| English website page | IMPLEMENTED ON FEATURE BRANCH | `home.html`; not live until merged/deployed |
| Thai website page | IMPLEMENTED ON FEATURE BRANCH | `home-th.html`; not live until merged/deployed |
| CAD source | IMPLEMENTED — NOT VALIDATED | OpenSCAD envelope/packaging study only; not manufacturing-ready chassis |
| `robot.py` | IMPLEMENTED — SIMULATION ONLY | Fail-closed motion proposal logic; no motor-driver, sensor or hardware I/O |
| Motion contract tests | 9 PASS — ISOLATED LOCAL RUN | Full repository test suite and GitHub Actions have not been run |
| Non-China BOM | NOT VERIFIED | 0 items approved; every candidate remains HOLD pending exact origin and ownership evidence |
| Real hardware assembly | NOT BUILT | No physical prototype claimed |
| Physical safety tests | NOT TESTED | No physical movement, E-stop, braking, obstacle or electrical test claimed |
| EU conformity | NOT CERTIFIED | Product-specific legal review, test reports and technical file remain outstanding |

## Controlled design baseline

- External envelope: 270 × 320 × 304 mm nominal; allowed preliminary envelope 250–280 × 300–330 × 300–350 mm.
- Complete robot mass: 4–6 kg target, including battery and all installed hardware.
- Absolute complete-mass ceiling: 10 kg; not the target mass.
- Payload: TBD / not approved until structural, traction, wheel-load, braking and stability analysis and tests.
- Indoor four-wheel platform; supervised movement only after the physical safety gate.
- No China-origin materials, components, parts, equipment or manufacturing inputs. Screen ownership, beneficial control, parent entities, JVs and strategic/manufacturing partners.
- No purchases, supplier contact, sample requests, paid tools or paid services authorised.

## Implementation artifacts

- [Rev B real-hardware implementation](AI_HOME_REVB_REAL_HARDWARE_IMPLEMENTATION.md)
- [Non-China BOM evidence register](AI_HOME_REVB_NON_CHINA_BOM_EVIDENCE_REGISTER.md)
- [Hardware specification](HARDWARE_SPECIFICATION.md)
- [Power and Five-Sense baseline](AI_HOME_POWER_AND_FIVE_SENSE_ENGINEERING_BASELINE.md)
- [Internal layout and mass budget](AI_HOME_INTERNAL_LAYOUT_AND_MASS_BUDGET.md)
- [Product requirements](PRODUCT_REQUIREMENTS.md)
- [Verification and validation plan](VERIFICATION_AND_VALIDATION_PLAN.md)
- [CAD envelope source](../cad/AI_HOME_REVB_ENVELOPE.scad)
- [Simulation-only motion supervisor](../src/pui89_home/robot.py)
- [Motion contract tests](../tests/test_robot_motion_proposal.py)

## Next execution order

1. Complete source-tree audit and remove remaining conflicting legacy targets.
2. Develop dimensioned mechanical CAD after exact wheel, motor, battery and electronics datasheets are available.
3. Complete torque/speed/current, stability, braking, mass, thermal and battery calculations.
4. Screen exact non-China candidates and produce an evidence-backed BOM; no item approval without provenance.
5. Complete electrical architecture and independent physical E-stop design review.
6. Only after design freeze and funding approval: supervised physical prototype build and staged tests.
7. Complete product-specific EU legal applicability review, test programme and technical documentation.

**Important:** The current CAD and software artifacts are useful engineering scaffolds, not evidence of a working robot. Do not infer physical safety, performance, manufacturability or EU compliance from them.

## Engineering verification toolkit — implementation update

| Artifact | Status | Boundary |
|---|---|---|
| Mechanical sizing functions | IMPLEMENTED — NOT VALIDATED | Input-driven static support-polygon and first-order wheel-torque calculations; no component assumptions |
| Power budget functions | IMPLEMENTED — NOT VALIDATED | Duty-cycle average load and arithmetic runtime estimate; requires measured loads and battery data |
| Mechanical sizing unit tests | ADDED — NOT RUN | Test source committed; no test execution claimed |
| Power budget unit tests | ADDED — NOT RUN | Test source committed; no test execution claimed |
| Engineering verification toolkit guide | IMPLEMENTED | Documents assumptions, limitations and input-evidence requirements |

New artifacts:
- [Engineering verification toolkit](AI_HOME_REVB_ENGINEERING_VERIFICATION_TOOLKIT.md)
- [Mechanical sizing calculations](../src/pui89_home/mechanical_sizing.py)
- [Power budget calculations](../src/pui89_home/power_budget.py)
- [Mechanical sizing tests](../tests/test_mechanical_sizing.py)
- [Power budget tests](../tests/test_power_budget.py)

These tools do not approve a chassis, motor, battery, runtime, payload or physical movement. CAD remains an envelope study. Exact component dimensions and datasheets are still required before dimensioned mechanical CAD can be responsibly frozen.

## BOM evidence gate — implementation update

Added a fail-closed BOM evidence validator. It rejects declared China-origin manufacture, holds incomplete records, and only returns `ELIGIBLE_FOR_HUMAN_REVIEW` when required evidence references are present. It never approves a part or supplier and cannot independently verify the evidence behind a reference. All existing BOM candidates remain HOLD / NOT VERIFIED; approved count remains zero.

- [BOM evidence gate](../src/pui89_home/bom_gate.py)
- [BOM evidence gate tests](../tests/test_bom_gate.py)
