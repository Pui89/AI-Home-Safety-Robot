# AI HOME Rev X1 — Provisional Envelope Reference

**Status:** Geometry smoke test passed. Reference-only. Not a native assembly, not a component layout, not a manufacturing release.

- Controlled envelope: W 270 × D 320 × H 304 mm, read from `../AI_HOME_MASTER_ENVELOPE.json`.
- This is the sole nominal external envelope for all generated AI HOME CAD reference sets; do not override dimensions locally.
- Historical R05: W 260 × D 315 × H 334 mm; evidence only, not an active design target and not used by this generator.
- Coordinate system: X width centred at 0; Y depth centred at 0; Z height from floor datum Z=0.
- Generator: `build_ai_home_rev_x1_reference.py` (CadQuery 2.8+).
- Test: `test_geometry.py`.

## Reproduce

```bash
python build_ai_home_rev_x1_reference.py
python -m unittest -v test_geometry.py
```

The generator writes an ASCII STEP envelope and `GEOMETRY_VALIDATION.json`, then re-imports the STEP and checks one valid solid, exact bounding dimensions and coordinate datums.

## Mandatory privacy hardware — not represented in this envelope

The final product requires one dedicated physical lens shutter for every image-capturing camera, plus an independent hardware capture-inhibit path for each camera. A shared shutter or software-only camera disable is not acceptable. Shutter state must fail closed when unknown or faulty; only the owner may open each shutter by direct manual action at the device. This envelope-only CAD contains no camera, shutter, linkage, switch, wiring or capture-inhibit geometry and provides no implementation evidence. All such parts and interfaces remain TBD / HOLD until exact camera MPNs and dimensions are verified.

## Explicit exclusions

No chassis, wheel, motor, gearbox, battery, BMS, compute, sensor, wiring, connector, fastener, guard, dock or payload geometry is represented. No component fit, interference, clearance, tolerance, mass, centre of gravity, stability, strength, thermal, electrical, mobility, manufacturability, safety or coverage claim is made.

**Release gate:** Native FreeCAD assembly, actual component data, BOM, 2D drawings, analysis, safety evidence and Founder Design Freeze remain HOLD. See `docs/AI_HOME_GEOMETRY_BASELINE_DECISION_GEO-DCN-001.md`.
