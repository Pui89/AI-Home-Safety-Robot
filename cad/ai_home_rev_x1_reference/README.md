# AI HOME Rev X1 — Provisional Envelope Reference

**Status:** Geometry smoke test passed. Reference-only. Not a native assembly, not a component layout, not a manufacturing release.

- Provisional owner target: W 270 × D 320 × H 304 mm.
- Historical R05: W 260 × D 315 × H 334 mm; reference-only and not for manufacture.
- Coordinate system: X width centred at 0; Y depth centred at 0; Z height from floor datum Z=0.
- Generator: `build_ai_home_rev_x1_reference.py` (CadQuery 2.8+).
- Test: `test_geometry.py`.

## Reproduce

```bash
python build_ai_home_rev_x1_reference.py
python -m unittest -v test_geometry.py
```

The generator writes an ASCII STEP envelope and `GEOMETRY_VALIDATION.json`, then re-imports the STEP and checks one valid solid, exact bounding dimensions and coordinate datums.

## Explicit exclusions

No chassis, wheel, motor, gearbox, battery, BMS, compute, sensor, wiring, connector, fastener, guard, dock or payload geometry is represented. No component fit, interference, clearance, tolerance, mass, centre of gravity, stability, strength, thermal, electrical, mobility, manufacturability, safety or coverage claim is made.

**Release gate:** Native FreeCAD assembly, actual component data, BOM, 2D drawings, analysis, safety evidence and Founder Design Freeze remain HOLD. See `docs/AI_HOME_GEOMETRY_BASELINE_DECISION_GEO-DCN-001.md`.
