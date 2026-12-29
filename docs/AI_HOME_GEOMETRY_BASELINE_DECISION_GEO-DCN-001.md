# AI HOME Geometry Baseline Decision — GEO-DCN-001

**Product:** AIH-X1-001 · **Engineering baseline:** Rev X1  
**Decision date:** 29 December 2026  
**Status:** CONTROLLED TARGET / DESIGN FREEZE HOLD

## 1. Single controlled statement

The current owner-defined product envelope target is **W 270 × D 320 × H 304 mm**.

This is a **provisional product target**, not a validated optimum, measured prototype dimension, approved native CAD assembly, or manufacturing release. Do not describe it as a frozen or verified physical specification.

## 2. Historical R05 discrepancy

The R05 geometry report records **W 260 × D 315 × H 334 mm**.

| Axis | Owner target | R05 measured | Difference |
|---|---:|---:|---:|
| Width | 270 mm | 260 mm | R05 is 10 mm narrower |
| Depth | 320 mm | 315 mm | R05 is 5 mm shallower |
| Height | 304 mm | 334 mm | R05 is 30 mm taller |

R05 is historical/reference-only. It must not be fabricated, procured against, or represented as the approved Rev X1 CAD.

## 3. Why 270 × 320 × 304 mm is not yet frozen

The dimensions were carried forward as the owner target in the Rev X1 engineering inputs. The available evidence does not establish that this envelope is the optimum for 150 m² coverage, nor that all selected components fit safely within it. Coverage depends on floor layout, access, operating time, sensors, mobility and field validation—not body dimensions alone.

## 4. Required closure evidence

1. Reconcile source native CAD, assembly tree, STEP exports and revision/checksums.
2. Rebuild or revise the actual assembly to the approved target only after packaging trade study.
3. Verify component fit, clearances, wheel sweep, service access, cable routing and thermal paths.
4. Verify mass budget, centre of gravity, wheel loads, stability and structural load paths.
5. Correct W/D/H datums and all orthographic drawings; ensure front/side/top views use consistent axes.
6. Reconcile BOM interfaces and component envelopes to the same CAD revision.
7. Record independent CAD checks and Founder approval.

## 5. Release controls

- **R05:** REFERENCE ONLY / NOT FOR MANUFACTURE.
- **270 × 320 × 304 mm:** PROVISIONAL OWNER TARGET / NOT YET VERIFIED.
- **Native CAD / STEP / 2D:** NOT APPROVED until reconciled and checked.
- **Design Freeze:** HOLD.
- **Procurement and fabrication:** HOLD.
- **Powered motion tests:** HOLD while CAT-03 drive/collision remains FAIL.

## 6. Required wording across public and internal material

Use: “Provisional owner target: W 270 × D 320 × H 304 mm; not yet validated or released for manufacture. Historical R05: W 260 × D 315 × H 334 mm; reference only.”

Do not use old broad ranges (250–280 / 300–330 / 300–350 mm) as if they were the current controlled envelope. Do not imply 150 m² coverage is proven by the dimensions.

---

## Document ownership and completion rule

**Document owner and authoring responsibility: GPT/PUI89.** GPT/PUI89 is responsible for preparing, maintaining, reconciling and technically reviewing this document and its linked engineering evidence. The factory is not the author or design owner; its role is limited to executing the released physical prototype build and returning factual as-built, inspection and physical-test records. GPT/PUI89 will incorporate and evaluate those records in the controlled documentation set.

A document is not considered technically closed merely because it has been drafted. Closure requires its stated inputs, evidence, calculations, reviews, traceability and acceptance criteria to be complete. Unknown values remain TBD/HOLD; no invented MPN, dimensions, origin, performance, test result or certification may be inserted to create an appearance of completion. This document does not authorise procurement, fabrication or physical testing.
