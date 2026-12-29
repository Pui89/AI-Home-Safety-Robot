# AI HOME — CAD ownership and factory scope boundary

**Decision:** GPT/PUI89 authors and controls the product CAD. The factory is not the CAD design owner.

## PUI89 / GPT design-authority work
- Requirements interpretation, architecture and controlled design inputs.
- Parametric mechanical CAD source, native FreeCAD master, assembly tree and neutral STEP exports.
- 2D drawings, datums, interfaces, tolerances and design-change control.
- Part definitions, assembly-instance register and CAD-to-BOM reconciliation.
- Evidence-backed materials, component selection, Non-China origin review and supplier/MPN traceability.
- Calculations and analysis plans for mass properties, stability, structural loads, drive/braking, thermal/electrical, serviceability and safety.
- Test specifications, acceptance criteria proposals, simulation models and final design-package configuration control.

## Factory / prototype contractor work
- Review PUI89 CAD for manufacturability and identify issues through formal technical queries.
- Propose process plans, fabrication methods, fixtures/tooling, inspection methods and build sequence.
- Fabricate and assemble one prototype only after written G2 authorization.
- Execute agreed inspections and physical test procedures with calibrated equipment; return raw data and failures.
- Maintain serial/lot/COO traceability, deviation/NCR records and as-built configuration.
- Deliver measured as-built CAD markups, inspection reports, test evidence, manuals and handover records.

## Prohibited without written approval
- No silent redraw, redesign, scaling, dimension changes or substitutions.
- No changing MPN, material, manufacturing site, supplier, process or software/model configuration without an approved ECN.
- No treating a reference envelope or STEP file as a released build-to-print package.
- No procurement, fabrication or powered testing before the relevant written gate authorization.

## Current boundary
The current GPT-generated CAD increment contains one envelope solid only. GPT has not yet produced a complete chassis, wheel modules, motor mounts, battery bay, electronics, sensor mounts, harness, guards or a verified assembly. The factory must not be asked to fill those gaps by guessing; GPT/PUI89 must close the design inputs and publish controlled geometry first. The current CAD package remains reference-only and manufacturing HOLD.
