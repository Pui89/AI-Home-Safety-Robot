# AI HOME Rev X1 — FreeCAD Native Foundation

**Status: NATIVE DOCUMENT REOPEN VERIFIED IN GITHUB ACTIONS / HOLD / NOT FOR MANUFACTURE.**

The original native macro creates the evidence-gated FreeCAD document. A separate second-process verification macro now reopens the saved FCStd and checks document structure, the reference envelope, imported-component group consistency and the explicit HOLD state.

## Latest verified execution — Full Fast Track Run #57

- Run: https://github.com/Pui89/AI-Home-Safety-Robot/actions/runs/52986430550
- Commit: `1d6e4285aa02e37ad60add3df56074301cca0499`
- Artifact: https://github.com/Pui89/AI-Home-Safety-Robot/actions/runs/52986430550/artifacts/18338088331

Run #57 completed all three jobs successfully: 69 repository Python tests and 24 CadQuery tests (93 automated tests total), reference drawing validation, repository hygiene audit (154 files, 0 errors, 0 warnings), lightweight security baseline (no high-confidence secret patterns or workflow-hardening warnings), native FreeCAD macro execution and independent saved-document reopen. The shared provenance gate is exercised by the regression suite and is used by both CadQuery and FreeCAD.

The second FreeCAD process confirmed:
- `reopen_verification_passed = true`
- `verified_in_separate_freecad_process = true`
- `document_object_count = 4`
- `component_group_object_count = 0`
- `verified_component_count = 0`
- Reference envelope = 270 × 320 × 304 mm
- `manufacturing_approved = false`
- `release = HOLD_NOT_FOR_MANUFACTURE`

## What the native document contains

- Provisional owner-target envelope: 270 × 320 × 304 mm.
- Global floor/centre reference geometry.
- Evidence-gated verified-vendor-components group.
- HOLD release state and manufacturing approval explicitly false.

**Verified component count = 0.** The manifest contains no approved real component records, so the native document has no wheels, motors, gearboxes, battery, chassis, sensors, fasteners or payload geometry. This is a native FreeCAD reference foundation, not a populated robot assembly.

## Verification scripts

- Creation macro: `AI_HOME_REV_X1_NATIVE_FOUNDATION.FCMacro`
- Independent reopen macro: `AI_HOME_REV_X1_VERIFY_SAVED_FCSTD.FCMacro`

The CI pipeline launches the creation macro, then starts a second FreeCAD process to reopen the saved file. The second process verifies the document tree, envelope dimensions, reference/assembly group membership, component-group object count against the original macro report and explicit HOLD properties. It emits `AI_HOME_REV_X1_NATIVE_ASSEMBLY_REOPEN_REPORT.json`.

## Acceptance evidence

- [x] GitHub Actions installed and invoked native FreeCAD.
- [x] Creation macro completed without a reported exception.
- [x] HOLD `.FCStd` file was created and uploaded as a CI artifact.
- [x] Separate FreeCAD process reopened the saved `.FCStd`.
- [x] Reopen process verified document structure and 270 × 320 × 304 mm reference envelope.
- [x] Reopen report confirms `HOLD_NOT_FOR_MANUFACTURE`, `manufacturing_approved=false`, `verified_component_count=0`.
- [ ] Add only exact approved component STEP files after manufacturer, MPN, datasheet, ownership, COO and SHA-256 evidence pass.
- [ ] Validate assembly constraints, fit, collision/clearance and all downstream engineering gates.

## Limitations

Successful creation and reopen verification prove that the current empty-manifest HOLD reference document can be generated, saved, reopened in a separate FreeCAD process and structurally inspected. They do not establish a completed native assembly, wheel packaging, drive architecture, component fit, collision/clearance, tolerances, service access, mass/CoG, wheel loads, stability, strength, thermal/electrical safety, ROS 2/Gazebo model fidelity or manufacturing readiness.

Keep release at `HOLD_NOT_FOR_MANUFACTURE`. No procurement, fabrication or powered physical test is authorised by this document.


## Strict component provenance gate — implemented and verified in Run #57

CadQuery and native FreeCAD now call the same dependency-free module:
`cad/ai_home_rev_x1_cad_v0_2/component_provenance_gate.py`.

A production component record must carry hash-verified local files and exact metadata for:
- Manufacturer-issued datasheet tied to the exact manufacturer and MPN.
- Manufacturer STEP/CAD source tied to the exact manufacturer and MPN.
- Lot/site-specific country-of-origin evidence, including manufacturing site and lot/serial.
- Legal-entity and beneficial-owner/control-chain evidence with an as-of date.
- A separate Founder approval record identifying `PUI89 Founder`, approval reference and UTC timestamp.

The evidence record also retains its HTTPS source URL, issuer, evidence type, document date, manufacturer and exact MPN. The gate checks consistency and SHA-256 integrity; it does **not** cryptographically authenticate a supplier, prove a document is truthful, or replace human review of the issuing authority and source. Those remain explicit review duties.

Synthetic test evidence is marked `test_fixture_only=true` and is accepted only when a test explicitly passes `allow_test_fixtures=True`. Production CadQuery and FreeCAD paths hard-code this flag to false. The assembly manifest remains empty; no candidate is promoted or approved by this software change.


Latest verification: Run #57 on commit `1d6e4285aa02e37ad60add3df56074301cca0499` passed 69 repository Python tests + 24 CadQuery tests (93 total), all three workflow jobs, native FreeCAD generation and independent second-process reopen. The shared provenance module is imported by both assembly paths. The manifest remains empty, and the FreeCAD reopen report still records zero components.
