# AI HOME Rev X1 — Manufacturing, Assembly & Inspection Framework V1.0

**Document ID:** P89-AIH-MFG-001  
**Owner:** GPT/PUI89 Manufacturing Engineering  
**Status:** PROCESS FRAMEWORK — NOT A BUILD INSTRUCTION  
**Date:** 29 December 2026

## 1. Scope and responsibility
GPT/PUI89 authors all manufacturing engineering, released drawings, material/process specifications, assembly sequence, inspection characteristics, test procedures and acceptance criteria. The factory is only the physical prototype builder and returns factual build records. This framework is not permission to contact, order, fabricate or assemble.

## 2. Preconditions to physical work
No purchase or physical work until all applicable G2 conditions are met:
- Founder-approved product requirements, ODD and system architecture;
- released native CAD assembly and dimensioned drawings with datums/tolerances;
- released electrical schematics, PCB/harness drawings and connector pinouts;
- exact approved BOM, MPN/revision, quantity, datasheet and actual COO/lot evidence plan;
- Non-China ownership, sub-tier, material and production-input screening;
- approved materials, joining, finish, workmanship and process requirements;
- complete assembly sequence, torque/adhesive values where justified, ESD and safety controls;
- inspection plan, calibrated equipment requirements, build traveller and NCR/TQ/ECN process;
- approved test procedures and numeric acceptance criteria;
- written Founder G2 and separate purchase/build authorisation.

## 3. Controlled build sequence (future)
1. Configuration receipt: verify package revision, file hashes and approved release manifest.
2. Incoming inspection: match each item to exact manufacturer, MPN, revision, supplier, site, lot/serial and COO records; quarantine discrepancies.
3. Material verification: confirm grade, thickness/section, finish and certificates against released drawing.
4. Fabrication: follow only released drawings and process specifications; record machine/process settings where required.
5. Subassembly: assemble mechanical, electrical and electronic subassemblies using released instructions.
6. Harness/PCBA: follow released pinout, wire, crimp, connector, polarity, ESD and inspection requirements.
7. Final assembly: follow exploded assembly tree, fastener schedule, cable routing and service-access instructions.
8. In-process inspection: record critical dimensions, joints, electrical checks and nonconformities at defined hold points.
9. Configuration audit: reconcile as-built BOM, firmware/model hashes, serials, lots and approved deviations.
10. Controlled test: execute only released GPT/PUI89 procedures with calibrated equipment and preserve raw data.
11. Delivery: return prototype, build traveller, inspection records, as-built redlines, certificates, COO evidence, NCR/TQ/ECN history and test data.

## 4. Inspection plan template
| Characteristic | Reference | Method/equipment | Acceptance criterion | Record | State |
|---|---|---|---|---|---|
| Overall envelope | Released drawing | Calibrated dimensional instrument | Drawing tolerance | Inspection report | TBD |
| Mass | Released specification | Calibrated scale | Released mass limit | Weight record | TBD |
| Material/grade | BOM/drawing | Certificate/marking verification | Exact specified grade | Material cert | TBD |
| MPN/revision | BOM | Label and supplier document check | Exact match | Incoming log | TBD |
| COO/lot | BOM evidence matrix | Lot/COO documentation | Approved evidence | Provenance log | TBD |
| Fasteners/joints | Drawing/process spec | Visual and calibrated torque method if specified | Released spec only | Assembly traveller | TBD |
| Harness/polarity | Schematic/pinout | Continuity/polarity test | Released netlist/pinout | Electrical inspection | TBD |
| Guards/service access | Assembly drawing | Visual and specified gauge/probe | Risk-derived criterion | Inspection report | TBD |
| Firmware/model | Release manifest | Hash/version audit | Exact approved hashes | Configuration report | TBD |

No numeric tolerance, torque, crimp pull force, insulation test voltage or material grade is assigned without a released engineering source.

## 5. Change and nonconformance control
Any mismatch, damage, missing provenance, out-of-tolerance feature or unclear instruction triggers stop-and-query. Factory submits TQ/NCR with photos, measurements, lot and proposed disposition. GPT/PUI89 evaluates engineering impact. Any change to geometry, material, MPN, supplier, origin, process, firmware or test configuration requires formal ECN and written Founder approval before implementation. No verbal substitution is accepted.

## 6. Required factory deliverables
As-built BOM; manufacturer/MPN/revision; supplier and actual manufacturing site; lot/serial/COO records; material certificates; process records; assembly traveller; inspection reports and instrument calibration; firmware/model hashes; deviations/NCR/TQ/ECN; raw test data; packaging and delivery record. Factory does not author product design or determine acceptance criteria.

## 7. Current limitations
No complete native CAD assembly, released drawings, verified BOM, approved materials, harness, assembly tree or numeric inspection criteria currently exist. Therefore this framework cannot be used to build the robot.

## 8. Release
**HOLD — NOT FOR MANUFACTURE.** This is a GPT-authored process framework only.
