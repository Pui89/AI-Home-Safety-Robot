# AI HOME parametric layout scaffold v0.3

**Status: IMPLEMENTED AS SOURCE MACRO; CAD EXECUTION NOT VERIFIED; ENGINEERING RELEASE HOLD.**

This FreeCAD macro creates an editable document containing:
- the reported external reference envelope (260 × 315 × 334 mm);
- the global coordinate convention (X=width, Y=depth, Z=height; origin at plan centre on floor datum);
- named, empty subsystem groups for chassis, drive, battery/power, compute/electronics, sensors/privacy, harness/connectors, and enclosure/service.

It deliberately creates **no internal physical component solids**. The empty groups provide an assembly-tree structure while avoiding invented wheel positions, motor dimensions, battery dimensions, PCB footprints, mounting-hole patterns, fasteners or cable routes.

## Inputs still required

Use exact manufacturer part numbers and controlled source files for every selected component. Record source URL/document and revision, exact model/MPN and manufacturer, dimensions, mass, mounting pattern and interface datum, electrical/thermal limits, origin/manufacturing-site evidence, commercial-use rights, SHA-256 and reviewer/status.

The existing CAD input closure register and validator in cad/ai_home_v0_2 remain the input-closure gate. Do not populate unknown fields by estimation.

## Controlled reference

- Reported external reference: 260 × 315 × 334 mm (W × D × H).
- Product envelope target: 250–280 × 300–330 × 300–350 mm.
- Complete mass target: 4–6 kg; design ceiling 10 kg.
- Four-wheel indoor mobility direction; wheel topology, exact drive layout and payload remain unverified/TBD.

These are design references, not proof that a component-level design fits.

## Run

Open FreeCAD and run AI_HOME_PARAMETRIC_LAYOUT_SCAFFOLD.FCMacro using the Macro menu. It writes an editable FCStd and an envelope-only STEP beside the macro.

## Release gate

**HOLD** until native source CAD, approved component datasheets, interface dimensions, BOM, fit/interference and tolerance checks, mass/CoG, stability, thermal, electrical and safety verification are complete. The macro source being present does not mean FreeCAD execution, STEP validity, assembly fit, prototype readiness or manufacturing readiness has been verified.
