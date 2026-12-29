# AI HOME Rev X1 — FreeCAD Native Foundation

**Status: SOURCE READY / FREECAD EXECUTION NOT VERIFIED / ENGINEERING HOLD**

The macro creates a native FreeCAD document containing the provisional owner-target envelope (270 × 320 × 304 mm), global floor/centre reference planes, unresolved-interface register and spreadsheet of evidence-required parameters.

It creates **no wheel, motor, gearbox, battery, chassis, sensor, fastener or payload geometry** because no selected component datasheet or controlled interface drawing authorizes those dimensions.

## Run

1. Use a supported FreeCAD desktop build.
2. Copy AI_HOME_REV_X1_NATIVE_FOUNDATION.FCMacro to a local folder.
3. In FreeCAD, choose Macro → Macros… → Execute.
4. The macro saves AI_HOME_REV_X1_NATIVE_FOUNDATION.FCStd and a JSON run report beside the macro (or in the user home directory if the macro path is unavailable).
5. Reopen the saved document and inspect its model tree, datums and spreadsheet.

## Acceptance checks after execution

- [ ] FreeCAD executes the macro without Python exceptions.
- [ ] The FCStd document reopens successfully.
- [ ] Reference envelope bounding box is 270 × 320 × 304 mm; X/Y centred; Z minimum at 0.
- [ ] Floor datum is Z=0; longitudinal centre is Y=0; transverse centre is X=0.
- [ ] Unknown interfaces remain TBD/HOLD; no guessed component solids appear.
- [ ] Document and report state HOLD_NOT_FOR_MANUFACTURE.

## Limitations

This is a **native FreeCAD reference-document foundation**, not a completed native assembly. It does not establish wheel packaging, drive architecture, component fit, collision/clearance, tolerances, service access, mass/CoG, wheel loads, stability, strength, thermal/electrical safety, ROS 2/Gazebo model fidelity or manufacturing readiness.

The macro has not been executed in FreeCAD in the current authoring environment. Do not report FCStd creation as complete until the macro is run and the resulting file is reopened and checked in FreeCAD.
