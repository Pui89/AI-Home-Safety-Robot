# AI HOME Rev X1 — Automated Test Report

**Last evidence review:** 31 December 2026  
**Latest completed Full Fast Track:** GitHub Actions Run #57  
**Tested head:** `1d6e4285aa02e37ad60add3df56074301cca0499`  
**Release state:** HOLD_NOT_FOR_MANUFACTURE

## Full Fast Track result — Run #57

<https://github.com/Pui89/AI-Home-Safety-Robot/actions/runs/52986430550>

All three jobs completed successfully:

| Test group | Executed result |
|---|---:|
| All repository Python unit tests, including provenance-gate and FreeCAD contract tests | 69 passed |
| CadQuery envelope and evidence-gated assembly tests | 24 passed |
| **Automated tests total** | **93 passed** |
| Reference drawing XML/content validation | PASS |
| Repository hygiene audit | PASS — 154 files scanned, 0 errors, 0 warnings |
| Security baseline audit | PASS — no high-confidence secret patterns or workflow-hardening warnings |
| Native FreeCAD macro execution | PASS — HOLD document generated |
| Independent second-process FCStd reopen | PASS — saved file reopened and structure/dimensions/release state verified |

Native FreeCAD artifact: <https://github.com/Pui89/AI-Home-Safety-Robot/actions/runs/52986430550/artifacts/18338088331>

The independent reopen report records:
- `reopen_verification_passed = true`
- `verified_in_separate_freecad_process = true`
- `document_object_count = 4`
- `component_group_object_count = 0`
- `verified_component_count = 0`
- `reference_envelope_mm = 270 × 320 × 304`
- `manufacturing_approved = false`
- `release = HOLD_NOT_FOR_MANUFACTURE`

The saved document remains an envelope-only HOLD document with no approved real vendor components. It is not a populated robot assembly.

## Strict component provenance gate

CadQuery and native FreeCAD now use the same dependency-free module, `cad/ai_home_rev_x1_cad_v0_2/component_provenance_gate.py`. Production import requires:
- Exact manufacturer + MPN-linked datasheet evidence.
- Exact manufacturer + MPN-linked STEP source evidence.
- Lot/site-specific COO evidence including country, manufacturing site and lot/serial.
- Legal entity and beneficial owner/control chain evidence with an as-of date.
- Separate Founder approval record identifying PUI89 Founder, approval reference and UTC timestamp.

Each evidence record includes HTTPS source URL, issuer, evidence type, document date, manufacturer, exact MPN and SHA-256 of the local evidence file. Synthetic test fixtures are explicitly marked and can only be accepted by a test-only option; production CadQuery and FreeCAD paths set this option to false.

**Integrity limitation:** SHA-256 confirms file bytes match the recorded digest; it does not authenticate the issuer or prove document truth. Human verification of source authority, currentness, site/lot linkage and ownership remains mandatory. No candidate has been approved, and the manifest remains empty.

## Intermediate test failures and corrections

Runs #52–#56 exposed defects while integrating the shared gate: test-module import path, legacy static macro assertions, fixture metadata not matching the test component, and conversion of provenance-gate exceptions into the established CAD `GateError` contract. These were corrected in subsequent commits. Run #57 is the latest full run and passed all 93 automated tests and all three jobs. Intermediate failed runs remain visible in GitHub Actions and are not hidden.

## Component research progress — separate from engineering approval

The [Component & Supplier Provenance Research Dossier](AI_HOME_REV_X1_COMPONENT_RESEARCH_CANDIDATES_20261231.md) records exact manufacturer candidates for motors/gears, passive casters, battery cells, sensors, BMS/motor-driver/charger ICs and DC/DC conversion. It contains official manufacturer links for datasheets, dimensions and STEP files where available, plus ownership and supply-chain gaps.

These candidates remain RESEARCH_ONLY / HOLD. No candidate has been promoted to the assembly manifest. Exact manufacturing-site and lot COO, sub-tier inputs and complete ownership/control evidence remain unverified. The manifest still contains zero approved components.

## Important limitations — still not passed

- No real manufacturer MPN, datasheet, STEP model, part/lot COO or beneficial-ownership evidence is approved in the assembly manifest.
- Native FreeCAD contains zero verified components; no complete product assembly or assembly constraints exist.
- No component-level 3D CAD, complete native master assembly, exploded product assembly or manufacturing-ready 2D drawings/tolerances.
- No collision/interference, clearance, tolerance-stack or service-access closure.
- No verified mass/CoG, individual four-wheel corner loads, payload, structural/fastener/material, braking, traction, stability or thermal calculations.
- No electrical schematic, PCB, harness/pinout, battery/BMS/charger qualification, E-stop or hardware capture-inhibit physical verification.
- No physical EVT, supervised mobility/safety testing, certification or G2 manufacturing release.
- No supplier ownership/control audit, sub-tier map, complete Non-China origin evidence, factory capability audit or approved quotation.

## Release decision

**PASS:** Run #57 software/repository/CAD pipeline, 93 automated tests, shared component provenance gate, reference drawing check, hygiene/security checks and independent native FCStd reopen verification.  
**RESEARCH PROGRESS ONLY:** exact component candidate discovery and public ownership/provenance review expanded; no approved BOM lines.  
**HOLD:** product engineering completeness, component qualification, populated native assembly, physical safety/performance verification, supplier eligibility and manufacturing release.

This report is evidence of software and CAD-pipeline execution only. It is not a product validation report, physical safety certification or manufacturing approval.

---

## Document ownership and completion rule

**Document owner and authoring responsibility: GPT/PUI89.** GPT/PUI89 is responsible for preparing, maintaining, reconciling and technically reviewing this document and its linked engineering evidence. The factory is not the author or design owner; its role is limited to executing the released physical prototype build and returning factual as-built, inspection and physical-test records. GPT/PUI89 will incorporate and evaluate those records in the controlled documentation set.

A document is not considered technically closed merely because it has been drafted. Closure requires its stated inputs, evidence, calculations, reviews, traceability and acceptance criteria to be complete. Unknown values remain TBD/HOLD; no invented MPN, dimensions, origin, performance, test result or certification may be inserted to create an appearance of completion. This document does not authorise procurement, fabrication or physical testing.
