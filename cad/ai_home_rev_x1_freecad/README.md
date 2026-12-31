# AI HOME Rev X1 — FreeCAD Native Foundation

**Status: EXECUTION VERIFIED IN GITHUB ACTIONS / HOLD / NOT FOR MANUFACTURE.**

The macro was executed successfully in the native FreeCAD runtime by GitHub Actions Run #43. It saved `cad/ai_home_rev_x1_cad_v0_2/output/AI_HOME_REV_X1_NATIVE_ASSEMBLY_HOLD.FCStd` and a JSON run report. The evidence artifact is available at:
https://github.com/Pui89/AI-Home-Safety-Robot/actions/runs/52938800607/artifacts/18318384361

## What the native document contains

- Provisional owner-target envelope: 270 × 320 × 304 mm.
- Global floor/centre reference geometry.
- Evidence-gated verified-vendor-components group.
- HOLD release state and manufacturing approval explicitly false.

**Run #43 verified_component_count = 0.** The manifest contains no approved real component records, so the native document has no wheels, motors, gearboxes, battery, chassis, sensors, fasteners or payload geometry. This is a native FreeCAD reference foundation, not a populated robot assembly.

## Run

1. Use a supported FreeCAD desktop build.
2. Copy `AI_HOME_REV_X1_NATIVE_FOUNDATION.FCMacro` to a local folder.
3. In FreeCAD, choose Macro → Macros… → Execute.
4. The macro saves the HOLD document and JSON run report under `cad/ai_home_rev_x1_cad_v0_2/output/` when run from the repository layout.
5. Reopen the saved document and inspect its model tree, datums and spreadsheet.

## Acceptance evidence

- [x] GitHub Actions installed and invoked native FreeCAD.
- [x] Macro completed without a reported exception.
- [x] HOLD `.FCStd` file was created and uploaded as a CI artifact.
- [x] JSON report confirms `HOLD_NOT_FOR_MANUFACTURE`, `manufacturing_approved=false`, `verified_component_count=0`.
- [ ] Reopen saved `.FCStd` in a separate FreeCAD session and independently inspect document integrity.
- [ ] Add only exact approved component STEP files after manufacturer, MPN, datasheet, ownership, COO and SHA-256 evidence pass.
- [ ] Validate assembly constraints, fit, collision/clearance and all downstream engineering gates.

## Limitations

Successful macro execution proves only that the current empty-manifest HOLD reference document can be generated in the CI FreeCAD environment. It does not establish a completed native assembly, wheel packaging, drive architecture, component fit, collision/clearance, tolerances, service access, mass/CoG, wheel loads, stability, strength, thermal/electrical safety, ROS 2/Gazebo model fidelity or manufacturing readiness.

Keep release at `HOLD_NOT_FOR_MANUFACTURE`. No procurement, fabrication or powered physical test is authorised by this document.
