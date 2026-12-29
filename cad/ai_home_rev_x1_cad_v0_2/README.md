# PUI89 AI HOME Rev X1 — GPT-authored CAD increment

**CAD increment:** 0.2 (2026-12-29)  
**Responsibility:** GPT/PUI89 owns all engineering and documentation; factory performs physical prototype build only.  
**Status:** Reference-envelope CAD generated and STEP round-trip checked; full mechanical assembly NOT complete; HOLD / NOT FOR MANUFACTURE.

## Generated artifacts
- `output/AI_HOME_REV_X1_OWNER_TARGET_ENVELOPE_REFERENCE_ONLY.step.gz` — gzip-compressed ASCII STEP B-rep; decompress to `.step` before opening. It contains one valid solid representing only the provisional 270 × 320 × 304 mm owner-target envelope.
- `output/AI_HOME_REV_X1_OWNER_TARGET_ENVELOPE_ORTHOGRAPHIC_REFERENCE.svg` — dimensioned top/front/side orthographic reference drawing.
- `output/AI_HOME_REV_X1_CAD_VALIDATION_REPORT.json` — bounding box, datums, solid count, volume, hashes and exclusions.
- `build_ai_home_rev_x1_cad.py` — reproducible CadQuery 2.8.0 generator.
- `test_ai_home_rev_x1_cad.py` — nine geometry/artifact/release-boundary tests.

## Reproduce
Install CadQuery 2.8 or later in a local Python environment, then run:
```bash
python build_ai_home_rev_x1_cad.py
gzip -dc output/AI_HOME_REV_X1_OWNER_TARGET_ENVELOPE_REFERENCE_ONLY.step.gz > output/AI_HOME_REV_X1_OWNER_TARGET_ENVELOPE_REFERENCE_ONLY.step
python -m unittest -v
```

The generator exports STEP, re-imports it, verifies exactly one valid solid, checks exact bounding box/datums and volume, and writes a JSON report.

## Explicitly not included
No chassis thickness, shell thickness, wheel size/location, drive/support topology, motor/gearbox, brake, battery/BMS, compute board, sensor, shutter, cable, connector, fastener, bumper, material, tolerance, payload or mounting interface is guessed or represented. These remain HOLD/TBD in the master BOM and CAD input closure register.

## CAD ownership and factory boundary
GPT/PUI89 authors and controls product architecture, parametric CAD source, assembly definition, drawings, interface register, BOM reconciliation and evidence-backed engineering analysis. GPT/PUI89 owns product engineering, manufacturing engineering, fabrication specifications, process/fixture concepts, assembly instructions, inspection plans and test procedures. The factory performs only the physical work: approved purchasing after G2, fabrication, assembly, inspection, execution of GPT/PUI89-approved physical tests, and delivery of as-built records. Factory DFM comments are technical inputs for GPT/PUI89 to assess; they do not transfer design ownership. No factory redesign or substitution is permitted without formal ECN and written Founder approval.

## Native FreeCAD
The existing `cad/ai_home_rev_x1_freecad/AI_HOME_REV_X1_NATIVE_FOUNDATION.FCMacro` remains the native FreeCAD-document generator. FreeCAD is not installed in the current GPT authoring runtime, so no `.FCStd` file is claimed as generated or verified. The STEP is a neutral B-rep exchange model, not a substitute for the native FreeCAD master.

## Release boundary
This increment verifies only the provisional bounding envelope. It does not prove component fit, interference, clearances, tolerance stack, materials, mass, CoG, wheel loads, stability, strength, thermal/electrical safety, manufacturability or physical safety. Do not use it for procurement, fabrication or build-to-print. Design freeze, BOM, G2 and manufacturing release remain HOLD.
