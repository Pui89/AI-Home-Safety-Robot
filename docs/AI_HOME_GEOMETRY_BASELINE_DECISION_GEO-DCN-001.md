# AI HOME Geometry Baseline Decision — GEO-DCN-001

**Product:** AIH-X1-001 · **Engineering baseline:** Rev X1  
**Decision date:** 29 December 2026  
**Status:** CONTROLLED NOMINAL ENVELOPE / DESIGN FREEZE HOLD

## 1. Single controlled statement

The current owner-defined single nominal product envelope target is **W 270 × D 320 × H 304 mm**, configuration `AIH-ENV-270-320-304` in `cad/AI_HOME_MASTER_ENVELOPE.json`. All active reference CAD generators must consume this same configuration.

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
2. Rebuild or revise the actual assembly to the single controlled nominal target only after source CAD intake and packaging trade study.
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
