# AI HOME Rev X1 — Automated Test Report

**Last evidence review:** 31 December 2026  
**Latest completed Full Fast Track:** GitHub Actions Run #50  
**Tested head:** `7f2434b88292550ab7fa808df4b3515a2fb18291` (includes origin-guard code commit `ba04a3a831af8ada7aeee74d5408972aa5cbe066`)  
**Release state:** HOLD_NOT_FOR_MANUFACTURE

## Full Fast Track result — Run #50

<https://github.com/Pui89/AI-Home-Safety-Robot/actions/runs/52983983027>

All three jobs completed successfully:

| Test group | Executed result |
|---|---:|
| All repository Python unit tests, including FreeCAD reopen contract tests | 58 passed |
| CadQuery envelope and evidence-gated assembly tests, including CHN/HK/HKG/Hong Kong/MO/MAC/Macao/Macau origin rejection | 25 passed |
| **Automated tests total** | **83 passed** |
| Reference drawing XML/content validation | PASS |
| Repository hygiene audit | PASS — 149 files scanned, 0 errors, 0 warnings |
| Security baseline audit | PASS — no high-confidence secret patterns or workflow-hardening warnings |
| Native FreeCAD macro execution | PASS — HOLD document generated |
| Independent second-process FCStd reopen | PASS — saved file reopened and structure/dimensions/release state verified |

Native FreeCAD artifact: <https://github.com/Pui89/AI-Home-Safety-Robot/actions/runs/52983983027/artifacts/18336353981>

The independent reopen report records:
- `reopen_verification_passed = true`
- `verified_in_separate_freecad_process = true`
- `document_object_count = 4`
- `component_group_object_count = 0`
- `verified_component_count = 0`
- `reference_envelope_mm = 270 × 320 × 304`
- `manufacturing_approved = false`
- `release = HOLD_NOT_FOR_MANUFACTURE`

A second FreeCAD process reopened the saved native document and checked its document groups, reference envelope, and HOLD properties. It remains an envelope-only document with no approved real vendor components. It is not a populated robot assembly.

## Origin-guard hardening and test correction

The Non-China origin guard now rejects:
- Mainland China names/codes: China, PRC, CN, CHN
- PRC-controlled territories: Hong Kong, HK, HKG, Macau, Macao, MO, MAC

The CadQuery and native FreeCAD guards use the same rule. Regression coverage tests the text and ISO-style variants.

Intermediate Run #49 (<https://github.com/Pui89/AI-Home-Safety-Robot/actions/runs/52983824413>) completed the native FreeCAD generation and independent reopen job successfully, but the CadQuery test job failed because a new static test assertion expected a different source-code spelling than the implemented list-based ISO-code check. This was a test assertion mismatch, not a failing origin-guard behavior. The assertion was corrected in commit `7f2434b88292550ab7fa808df4b3515a2fb18291`; Run #50 then passed all 83 automated tests and all three workflow jobs. The failed intermediate run is retained as evidence and is not hidden.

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

**PASS:** Run #50 software/repository/CAD pipeline, 83 automated tests, reference drawing check, hygiene/security checks and independent native FCStd reopen verification.  
**RESEARCH PROGRESS ONLY:** exact component candidate discovery and public ownership/provenance review expanded; no approved BOM lines.  
**HOLD:** product engineering completeness, component qualification, populated native assembly, physical safety/performance verification, supplier eligibility and manufacturing release.

This report is evidence of software and CAD-pipeline execution only. It is not a product validation report, physical safety certification or manufacturing approval.

---

## Document ownership and completion rule

**Document owner and authoring responsibility: GPT/PUI89.** GPT/PUI89 is responsible for preparing, maintaining, reconciling and technically reviewing this document and its linked engineering evidence. The factory is not the author or design owner; its role is limited to executing the released physical prototype build and returning factual as-built, inspection and physical-test records. GPT/PUI89 will incorporate and evaluate those records in the controlled documentation set.

A document is not considered technically closed merely because it has been drafted. Closure requires its stated inputs, evidence, calculations, reviews, traceability and acceptance criteria to be complete. Unknown values remain TBD/HOLD; no invented MPN, dimensions, origin, performance, test result or certification may be inserted to create an appearance of completion. This document does not authorise procurement, fabrication or physical testing.
