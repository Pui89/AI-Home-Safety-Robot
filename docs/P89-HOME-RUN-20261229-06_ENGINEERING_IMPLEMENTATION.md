# AI HOME Engineering Implementation — Run 06
**Date:** 29 December 2026  
**Branch:** `gpt/ai-home-first-prototype-factory-pack-20261229`  
**Authority:** GPT engineering work product; not Founder-approved and not a manufacturing release.

## Implemented
1. Requirements-to-verification matrix covering envelope, mass, ODD, speed, acceleration, grade, stopping, payload, privacy, E-stop, no-China origin/ownership, battery, radio, recovery, serviceability and traceability.
2. Parametric screening calculator comparing 2-drive and 4-drive topologies across 7 assumed gear ratios (50, 62, 75, 100, 125, 150, 186) using the documented 6 V maxon DCX16S family nominal values (3,760 rpm, 5.36 mN·m) and an assumed 75% gearbox efficiency / 0.35 N·m gearbox continuous limit.
3. No-China evidence register expanded to 18 component groups with exact MPN, legal entity, beneficial ownership/control, JV/strategic partner, actual factory, delivered-unit COO, materials, sub-tier, critical equipment, distribution and signed declaration fields.
4. Regression tests for topology arithmetic, ratio/speed relation, margin behaviour, invalid topology and sweep completeness.

## Screening interpretation
- At 6 kg, 38 mm wheel radius, 5% grade, assumed Crr 0.02, 0.20 m/s² acceleration, 1.5 design factor and 75% drivetrain efficiency, the model calculates approximately 0.2021 N·m required per motor for 2-drive and 0.1011 N·m for 4-drive.
- With the 5.36 mN·m family nominal motor torque and assumed 75% gearbox efficiency, 50:1 yields approximately 0.2010 N·m before the gearbox continuous limit. The 2-drive case has a calculated torque margin ratio of 0.9945 (below 1.0) and fails this screening point; it is not accepted. The 4-drive case has greater per-motor torque margin in this simplified model.
- 50:1 nominal speed is approximately 0.299 m/s for a 38 mm wheel, near the proposed 0.30 m/s cap. Higher ratios reduce nominal speed. These are idealized family-data calculations; no configured motor/gearbox MPN, loaded speed curve, thermal duty, turning scrub, wheel loading, brake or lifecycle evidence is available.
- Four-drive architecture is therefore a trade-study candidate, not a decision. It may increase mass, current draw, wiring, control complexity and turning scrub; these effects are not modeled.

## Important corrections
- Prior candidate shortlist contained conflicting legacy DCX16S current/torque values. Use only the Run 05 audited family values as provisional: 5.36 mN·m nominal torque, 0.65 A nominal current, 1.48 A stall current for the reviewed 6 V variant. Exact configured order code remains unknown. No motor selection.
- No origin clearance is granted by brand nationality or catalogue data. Every exact BOM line remains HOLD until delivered-unit and corporate/sub-tier evidence passes the no-China gate.
- Known China factory BMS example remains REJECTED. Unknown origin remains HOLD.

## Test status
The new Python test module is designed for standard-library `unittest`. Execution result must be recorded separately from source creation; no physical tests are run in this workstream. Software tests do not establish hardware safety.

## Closure status
- Requirements traceability: **GPT-CLOSED / OWNER AND PHYSICAL EVIDENCE HOLD**
- 2-drive vs 4-drive screening: **PASS-LIMITED / ARCHITECTURE HOLD**
- No-China evidence schema: **GPT-CLOSED / ALL LINES HOLD**
- Exact component selection, vendor origin, CAD production release: **HOLD**
- Physical mobility, stopping, stability, E-stop, thermal and privacy tests: **NOT RUN**
- Manufacturing readiness: **NOT READY**
- Energisation: **NOT APPROVED**
- Certification: **NOT CLAIMED**
