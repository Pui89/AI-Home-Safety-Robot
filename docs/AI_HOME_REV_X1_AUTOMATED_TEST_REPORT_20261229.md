# AI HOME Rev X1 — Automated Test Report

**Last evidence review:** 31 December 2026  
**Latest completed run at this report revision:** GitHub Actions Run #42  
**Commit:** `2626c3261dc99826323188bb31bcd0a3af20f57f`  
**Release state:** HOLD_NOT_FOR_MANUFACTURE

## Latest verified targeted CAD regression

Run #42 completed with both GitHub Actions jobs successful:

| Test group | Executed result |
|---|---:|
| Preliminary engineering calculator tests | 16 passed |
| FreeCAD macro contract tests | 7 passed |
| CadQuery envelope and evidence-gated assembly tests | 21 passed |
| OpenSCAD mesh integrity test | 1 passed |
| **Automated tests total** | **45 passed** |
| Reference drawing XML/content check | PASS separately |
| Native FreeCAD macro execution | PASS; HOLD document generated |

Run URL: https://github.com/Pui89/AI-Home-Safety-Robot/actions/runs/52827048524

Native FreeCAD evidence artifact: https://github.com/Pui89/AI-Home-Safety-Robot/actions/runs/52827048524/artifacts/18272691504

The native macro report explicitly records:
- `native_freecad_macro_executed = true`
- `verified_component_count = 0`
- `manufacturing_approved = false`
- `release = HOLD_NOT_FOR_MANUFACTURE`

The saved `.FCStd` is a native FreeCAD HOLD reference document containing the owner-target envelope and an empty verified-components group. It is not a populated robot assembly. The artifact was uploaded by CI; reopening the saved document in a separate FreeCAD session has not been verified.

## Scope of these tests

- Preliminary calculators are tested against synthetic fixtures and invalid-input/boundary cases. Their results are not robot performance predictions because verified mass, component locations, friction, wheel geometry, drive train, battery, power and thermal inputs are not available.
- CadQuery tests validate the provisional 270 × 320 × 304 mm envelope and evidence-gated import/rejection behavior. Synthetic STEP fixtures are test-only.
- OpenSCAD/trimesh validates only the provisional envelope mesh.
- Macro contract tests validate code-level gates and explicit HOLD behavior.
- Native FreeCAD execution verifies that the macro can run and save the HOLD document in the CI environment.

## Important limitations — still not passed

- No real manufacturer MPN, datasheet, STEP model, part/lot COO or beneficial-ownership evidence is approved in the assembly manifest.
- Native FreeCAD contains zero verified components; no complete product assembly or assembly constraints exist.
- No component-level 3D CAD, complete native master assembly, exploded product assembly or manufacturing-ready 2D drawings/tolerances.
- No collision/interference, clearance, tolerance-stack or service-access closure.
- No verified mass/CoG, individual four-wheel corner loads, payload, structural/fastener/material, braking, traction, stability or thermal calculations.
- No electrical schematic, PCB, harness/pinout, battery/BMS/charger qualification, E-stop or hardware capture-inhibit physical verification.
- No physical EVT, supervised mobility/safety testing, certification or G2 manufacturing release.
- No supplier ownership/control audit, sub-tier map, complete Non-China origin evidence, factory capability audit or approved quotation.

## Full Fast Track scope

The GitHub workflow has been expanded to include the full repository Python test discovery, the CadQuery suite, reference drawing validation, repository hygiene audit, security baseline audit and native FreeCAD macro execution. Its result must be recorded only after the new run completes. The prior Run #42 above remains the latest completed targeted baseline until then.

## Release decision

**PASS:** the exact software/CAD pipeline checks listed above on Run #42.  
**HOLD:** product engineering completeness, component qualification, native populated assembly, physical safety/performance verification, supplier eligibility and manufacturing release.

This report is evidence of software and CAD-pipeline execution only. It is not a product validation report, physical safety certification or manufacturing approval.

---

## Document ownership and completion rule

**Document owner and authoring responsibility: GPT/PUI89.** GPT/PUI89 is responsible for preparing, maintaining, reconciling and technically reviewing this document and its linked engineering evidence. The factory is not the author or design owner; its role is limited to executing the released physical prototype build and returning factual as-built, inspection and physical-test records. GPT/PUI89 will incorporate and evaluate those records in the controlled documentation set.

A document is not considered technically closed merely because it has been drafted. Closure requires its stated inputs, evidence, calculations, reviews, traceability and acceptance criteria to be complete. Unknown values remain TBD/HOLD; no invented MPN, dimensions, origin, performance, test result or certification may be inserted to create an appearance of completion. This document does not authorise procurement, fabrication or physical testing.
