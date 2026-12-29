# AI HOME Rev X1 — Automated Test Report

**Run date:** 2026-12-29  
**Scope:** source-level checks and reference-envelope mesh validation only  
**Release state:** HOLD_NOT_FOR_MANUFACTURE

## Executed checks

| Check | Environment / method | Result |
|---|---|---|
| FreeCAD macro Python syntax | Python 3.13.5; ast.parse + compile against exact 127-line macro source | PASS |
| Macro contract assertions | Python assertions for provisional dimensions, unresolved interfaces, no manufacturing approval and HOLD release | PASS |
| OpenSCAD reference envelope build | OpenSCAD 2021.01 CLI; exported STL | PASS |
| Mesh integrity | trimesh 4.11.1; watertightness and single connected component | PASS |
| Envelope bounds | STL bounds: X [-135, 135], Y [-160, 160], Z [0, 304] mm | PASS |
| Envelope extents | 270 × 320 × 304 mm | PASS |
| Envelope volume | 26,265,600 mm³ | PASS |
| Pytest | FreeCAD macro contract + preliminary calculators + OpenSCAD mesh + SVG drawing checks | 12 passed |
| GitHub Actions security audit | Workflow run #427 | PASS |
| GitHub Actions repository quality gate | Workflow run #242 | PASS |

## Important limitations

- The OpenSCAD mesh is a provisional envelope reference, not the native FreeCAD assembly.
- Python syntax/contract checks do not execute FreeCAD APIs.
- FreeCAD is not installed in the execution environment; no .FCStd file was generated or reopened.
- No component geometry, mounting positions, wheel layout, fit/interference/clearance, tolerance stack, BOM/MPN, manufacturing origin, ownership evidence, mass/CoG, wheel loads, stability, drive/braking, E-stop, electrical/battery/thermal verification or physical test was performed.
- No ROS 2/Gazebo simulation was run.
- The calculation utilities are not component-verified and their synthetic outputs are not robot performance predictions.
- The successful mesh test validates only the reference envelope geometry, not whether the target envelope is suitable or whether real components fit.

## Release decision

**PASS:** source syntax and reference-envelope mesh checks listed above.  
**HOLD:** native FreeCAD execution, component packaging, all safety/performance verification, prototype validation and manufacturing release.

---

## Document ownership and completion rule

**Document owner and authoring responsibility: GPT/PUI89.** GPT/PUI89 is responsible for preparing, maintaining, reconciling and technically reviewing this document and its linked engineering evidence. The factory is not the author or design owner; its role is limited to executing the released physical prototype build and returning factual as-built, inspection and physical-test records. GPT/PUI89 will incorporate and evaluate those records in the controlled documentation set.

A document is not considered technically closed merely because it has been drafted. Closure requires its stated inputs, evidence, calculations, reviews, traceability and acceptance criteria to be complete. Unknown values remain TBD/HOLD; no invented MPN, dimensions, origin, performance, test result or certification may be inserted to create an appearance of completion. This document does not authorise procurement, fabrication or physical testing.
