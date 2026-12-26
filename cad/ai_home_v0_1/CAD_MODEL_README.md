# PUI89 AI HOME CAD Study v0.1 — Envelope Reference Only

## Why this first CAD artifact is deliberately limited
The repository does not contain the reported R05 native assembly or its linked 28-part source files. The controlled product requirements currently provide only the overall envelope range (250–280 W × 300–330 D × 300–350 H mm), complete robot mass target (4–6 kg), maximum complete mass ceiling (10 kg), and payload TBD. The reported R05 reference bounding box is 260 × 315 × 334 mm. This study uses that reported bounding box as a reference envelope only; it is not a reconstruction of R05.

## Files
- `AI_HOME_DESIGN_ENVELOPE_REFERENCE_ONLY.step`: one valid solid representing the outer design envelope, not a manufactured component.
- `build_ai_home_envelope.py`: reproducible CadQuery 2.8+ generator and STEP round-trip geometry check.
- `AI_HOME_ENVELOPE_MASTER.FCMacro`: creates a native editable FreeCAD document with the envelope and coordinate datums; run it in FreeCAD to save the `.FCStd` on a FreeCAD installation.
- `GEOMETRY_VALIDATION.json`: geometry smoke-test record and STEP SHA-256.

## Coordinate convention
- X: width, centred about X=0.
- Y: depth, centred about Y=0.
- Z: height, floor datum at Z=0.
- Units: mm.

## What is not modeled
No physical chassis, wheel, motor, gearbox, battery, BMS, compute board, sensor, harness, connector, fastener, guard, dock or enclosure construction details are selected or represented. The solid count of one is the single envelope reference, not the number of product parts.

## Release state
`REFERENCE_ONLY / NOT FOR MANUFACTURE`. The STEP smoke test verifies import, one solid, geometry validity and exact envelope bounding dimensions only. It does not verify component fit, interference, clearances, tolerances, mass, CoG, stability, manufacturability, one-person assembly, safety or performance. All hardware IDs and quantities remain TBD/HOLD until real component selection and source geometry are available.
