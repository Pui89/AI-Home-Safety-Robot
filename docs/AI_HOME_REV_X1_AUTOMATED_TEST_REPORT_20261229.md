# AI HOME Rev X1 — Automated Test Report

**Last evidence review:** 31 December 2026  
**Latest completed Full Fast Track:** GitHub Actions Run #48  
**Code commit tested:** `c28c7fa1ac44b46a73fdc852a492c04a80a11944` (documentation-only commits followed)  
**Release state:** HOLD_NOT_FOR_MANUFACTURE

## Full Fast Track result — Run #48

<https://github.com/Pui89/AI-Home-Safety-Robot/actions/runs/52973953074>

All three jobs completed successfully:

| Test group | Executed result |
|---|---:|
| All repository Python unit tests, including new FreeCAD reopen contract tests | 58 passed |
| CadQuery envelope and evidence-gated assembly tests, including CHN origin-code rejection regression | 23 passed |
| **Automated tests total** | **81 passed** |
| Reference drawing XML/content validation | PASS separately |
| Repository hygiene audit | PASS — 149 files scanned, 0 errors, 0 warnings |
| Security baseline audit | PASS — no high-confidence secret patterns or workflow-hardening warnings |
| Native FreeCAD macro execution | PASS — HOLD document generated |
| Independent second-process FCStd reopen | PASS — saved file reopened and structure/dimensions/release state verified |

Native FreeCAD artifact: <https://github.com/Pui89/AI-Home-Safety-Robot/actions/runs/52973953074/artifacts/18332284030>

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

## Warning closure

The duplicate README image sections were removed and GitHub Actions references were pinned to verified upstream commit SHAs. Run #48 also closes the identified country-code parsing gap by rejecting `CHN` (ISO alpha-3) in both the CadQuery and native FreeCAD origin guards; this is a software guard only, not supplier-origin evidence. Run #48 confirms repository hygiene at zero errors and zero warnings and the lightweight security baseline with no high-confidence secret patterns or workflow-hardening warnings. These are limited static checks, not a complete penetration test, malware scan or proof of repository security.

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

**PASS:** Run #48 software/repository/CAD pipeline, 81 automated tests, reference drawing check, hygiene/security checks and independent native FCStd reopen verification.  
**HOLD:** product engineering completeness, component qualification, populated native assembly, physical safety/performance verification, supplier eligibility and manufacturing release.

This report is evidence of software and CAD-pipeline execution only. It is not a product validation report, physical safety certification or manufacturing approval.

---

## Document ownership and completion rule

**Document owner and authoring responsibility: GPT/PUI89.** GPT/PUI89 is responsible for preparing, maintaining, reconciling and technically reviewing this document and its linked engineering evidence. The factory is not the author or design owner; its role is limited to executing the released physical prototype build and returning factual as-built, inspection and physical-test records. GPT/PUI89 will incorporate and evaluate those records in the controlled documentation set.

A document is not considered technically closed merely because it has been drafted. Closure requires its stated inputs, evidence, calculations, reviews, traceability and acceptance criteria to be complete. Unknown values remain TBD/HOLD; no invented MPN, dimensions, origin, performance, test result or certification may be inserted to create an appearance of completion. This document does not authorise procurement, fabrication or physical testing.
