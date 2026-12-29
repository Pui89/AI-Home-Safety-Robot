# PUI89 AI HOME Rev X1 — CAD increment 0.3

**Status: assembly pipeline implemented and tested; current product model remains envelope-only / HOLD / NOT FOR MANUFACTURE.**

## Run CadQuery 3D builder
```bash
python -m pip install 'cadquery>=2.8,<3'
python build_ai_home_rev_x1_cad.py
python -m unittest -v test_ai_home_rev_x1_cad
```

The builder creates:
- `output/AI_HOME_REV_X1_OWNER_TARGET_ENVELOPE_REFERENCE_ONLY.step` — one 270 × 320 × 304 mm owner-target envelope solid.
- `output/AI_HOME_REV_X1_EVIDENCE_GATED_ASSEMBLY.step` — assembly export; currently envelope-only because the controlled component manifest has no approved manufacturer STEP components.
- `output/AI_HOME_REV_X1_CAD_VALIDATION_REPORT.json`
- `output/AI_HOME_REV_X1_ASSEMBLY_VALIDATION_REPORT.json`
- `assembly_manifest.json` — created automatically if absent.

## Native FreeCAD master
Open FreeCAD and run `../ai_home_rev_x1_freecad/AI_HOME_REV_X1_NATIVE_FOUNDATION.FCMacro`. The macro creates and saves `output/AI_HOME_REV_X1_NATIVE_ASSEMBLY_HOLD.FCStd`. It imports individually verified manufacturer STEP files from the manifest into a named FreeCAD document tree. The macro has **not** been executed in the current authoring runtime because FreeCAD is not installed here; no FCStd output is claimed as generated.

## Evidence gates for real components
Every part requires exact manufacturer, MPN, non-China COO, vendor STEP file and matching SHA-256, datasheet reference, item-level COO evidence, `APPROVED_FOR_CAD_ASSEMBLY`, and a measured placement transform in mm/degrees. China-origin, unknown, unapproved, hash-mismatched, invalid, or out-of-envelope parts are rejected. Corporate headquarters outside China alone is not proof of COO or sub-tier origin.

The manifest is intentionally empty until actual manufacturer parts and provenance evidence pass review. A synthetic test fixture is used only to verify the importer; it is not an AI HOME component.

## What this increment does not claim
The current STEP is **not** a full robot assembly, chassis, wheel/drive system, battery, PCB, sensor installation or build-to-print model. Assembly constraints, collision/interference clearance, tolerance stack, mass/CoG, structural/thermal/electrical safety, physical validation and manufacturing release remain open. No component dimensions or placements are guessed. Release remains `HOLD_NOT_FOR_MANUFACTURE`.
