# PUI89 AI HOME R04 — Exploded Reference CAD

**Build date:** 2027-01-01  
**Baseline:** R04 reference geometry on inspected AI HOME PR #206 development head; envelope configuration `AIH-ENV-270-320-304`.  
**Nominal assembled envelope:** 270 × 320 × 304 mm (W × D × H).  
**Exploded solid count:** 20.

## Reproduce
Run `python build_ai_home_r04_exploded.py` with CadQuery installed. The script generates the assembled STEP, exploded STEP, 20 individual STEP solids, reference BOM and STEP read-back QA JSON.

## Model contents
Chassis plate, lower tray, outer shell, top cover, four wheel reference envelopes, four motor reference envelopes, battery and compute envelopes, front sensor pod, E-stop reference and four bumper rails.

## Verification
The locally built package was read back: 20 individual STEP files valid; master assembly 20 solids and 270 × 320 × 304 mm; exploded assembly 20 solids and 365.8 × 420 × 500 mm.

## Limitations
Exploded offsets are presentation positions, not joints or motion. Battery, compute, wheels, motors, sensor pod and E-stop are reference envelopes, not approved manufacturer parts. Suspension, shafts, bearings, fasteners, PCB, wiring, privacy shutters, verified mounts, tolerances, mass/CoG, FEA, dynamic swept-volume and physical EVT are not included. No native FreeCAD FCStd was generated. This GitHub branch stores reproducible source and evidence; STEP binaries are supplied separately in the local CAD package.

**Release: HOLD_NOT_FOR_MANUFACTURE.** Not build-to-print and not for procurement.
