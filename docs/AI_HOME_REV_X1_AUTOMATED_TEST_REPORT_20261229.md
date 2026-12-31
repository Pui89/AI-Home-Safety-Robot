# AI HOME Rev X1 — Automated Test Report

**Last evidence review:** 31 December 2026  
**Latest completed Full Fast Track:** GitHub Actions Run #45  
**Commit tested:** `06a6145eb02e18d84a0c444ee5f53d44fddf03ef`  
**Release state:** HOLD_NOT_FOR_MANUFACTURE

## Full Fast Track result — Run #45

<https://github.com/Pui89/AI-Home-Safety-Robot/actions/runs/52939221524>

All three jobs completed successfully:

| Test group | Executed result |
|---|---:|
| All repository Python unit tests (safety gate, perception, AI adapter/shared-core contracts, Rev X1) | 55 passed |
| CadQuery envelope and evidence-gated assembly tests | 21 passed |
| **Automated tests total** | **76 passed** |
| Reference drawing XML/content validation | PASS separately |
| Repository hygiene audit | PASS — 0 errors, 0 warnings |
| Security baseline audit | PASS — no high-confidence secret patterns; no unpinned-action warnings |
| Native FreeCAD macro execution | PASS — HOLD document generated and uploaded |

Native FreeCAD artifact: <https://github.com/Pui89/AI-Home-Safety-Robot/actions/runs/52939221524/artifacts/18319751125>

The native macro report records:
- `native_freecad_macro_executed = true`
- `verified_component_count = 0`
- `manufacturing_approved = false`
- `release = HOLD_NOT_FOR_MANUFACTURE`

The saved `.FCStd` is a native FreeCAD HOLD reference document containing the owner-target envelope and an empty verified-components group. It is not a populated robot assembly. The artifact was uploaded by CI; reopening the saved document in a separate FreeCAD session has not been verified.

## Warning closure

Run #43 identified duplicate image references in the English and Thai README files and unpinned GitHub Actions references. The duplicate sections were removed, and all action references reported by the security audit were pinned to verified upstream commit SHAs. Run #45 verifies closure: repository hygiene and security baseline jobs both completed successfully, with zero reported warnings from either audit.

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

**PASS:** Run #45 full software/repository/CAD pipeline and warning-remediation checks.  
**HOLD:** product engineering completeness, component qualification, native populated assembly, physical safety/performance verification, supplier eligibility and manufacturing release.

This report is evidence of software and CAD-pipeline execution only. It is not a product validation report, physical safety certification or manufacturing approval.

---

## Document ownership and completion rule

**Document owner and authoring responsibility: GPT/PUI89.** GPT/PUI89 is responsible for preparing, maintaining, reconciling and technically reviewing this document and its linked engineering evidence. The factory is not the author or design owner; its role is limited to executing the released physical prototype build and returning factual as-built, inspection and physical-test records. GPT/PUI89 will incorporate and evaluate those records in the controlled documentation set.

A document is not considered technically closed merely because it has been drafted. Closure requires its stated inputs, evidence, calculations, reviews, traceability and acceptance criteria to be complete. Unknown values remain TBD/HOLD; no invented MPN, dimensions, origin, performance, test result or certification may be inserted to create an appearance of completion. This document does not authorise procurement, fabrication or physical testing.
