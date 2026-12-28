# AI HOME v0.2 — Camera-Free Concept Packaging

**Status:** CONCEPT / NOT FOR MANUFACTURE.

## Artifacts
- `AI_HOME_CAMERA_FREE_PACKAGING_CONCEPT_V0_2.scad`: parametric 3D packaging envelopes.
- `AI_HOME_CAMERA_FREE_PACKAGING_CONCEPT_V0_2.svg`: 2D top/front/side concept views.
- `../../docs/AI_HOME_CONCEPT_ARCHITECTURE_AND_FOUNDER_WORKSTREAM_V0.2.md`: product concept and architecture.
- `../../engineering/one-person-build/AI_HOME_COMPONENT_SELECTION_REGISTER_V0.2.csv`: 22 component-selection categories, all HOLD.
- `../../tools/validate_ai_home_v0_2.py`: standard-library consistency checks.

## Controlled targets
External concept envelope 260 × 315 × 334 mm (W × D × H), within the product envelope 250–280 × 300–330 × 300–350 mm. Complete robot mass target 4–6 kg; maximum design ceiling 10 kg. Four-wheel indoor platform. Payload TBD.

## Camera-free architecture
This concept excludes optical cameras. Candidate sensing includes mmWave radar, ToF, ultrasonic, IMU, wheel encoders, bumper/edge sensing and battery telemetry. Local RF/antenna keep-outs are represented as placeholders. Exact parts, range, accuracy, RF behaviour, origin and ownership remain unverified. This proposed variant must be reconciled with the existing requirements before design freeze.

## Run
Open the SCAD file in OpenSCAD. Optional mesh preview:
```bash
openscad -o AI_HOME_CAMERA_FREE_PACKAGING_CONCEPT_V0_2.stl AI_HOME_CAMERA_FREE_PACKAGING_CONCEPT_V0_2.scad
```
Run the consistency checker:
```bash
python tools/validate_ai_home_v0_2.py
```

All internal block dimensions are provisional envelopes, not selected component dimensions. The checker does not prove geometry-kernel validity, fit, mass, stability, manufacturability or safety. No STEP/FCStd manufacturing release is included.
