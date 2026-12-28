# AI HOME Rev X1 — CAD and Analysis Gate Plan V1.0

**Status:** EXECUTION CONTROL / NOT A RELEASE APPROVAL  
**Rule:** Unknown physical inputs remain TBD; no fabricated dimensions or performance claims.

## Gate 0 — Native document foundation
- [x] Author FreeCAD macro source for native reference document.
- [ ] Execute macro in FreeCAD.
- [ ] Reopen FCStd; inspect object tree and bounding box.
- [ ] Record FreeCAD version, OS, run log and SHA-256.
- **Exit:** native file independently reopens and passes datum checks.

## Gate 1 — Component evidence and provenance
- [ ] Exact candidate MPN for each selected item.
- [ ] Official datasheet and dimensioned drawing.
- [ ] Actual manufacturing origin / lot traceability.
- [ ] Ownership and China-dependency screen.
- [ ] Licence, lifecycle, safety approvals and ongoing costs.
- **Exit:** every installed BOM item is DATASHEET_VERIFIED and ORIGIN_VERIFIED; unknowns remain excluded.

## Gate 2 — Packaging and detailed CAD
- [ ] Wheel/drive architecture selected from evidenced candidates.
- [ ] Component envelope solids imported from official drawings or controlled manufacturer models.
- [ ] Wheel sweep, caster envelope, cable routing, guards and service access modelled.
- [ ] Tolerance stack and assembly sequence checked.
- [ ] STEP export/re-import and native document audit.
- **Exit:** no unresolved interference; clearances tied to tolerance and service requirements.

## Gate 3 — Mass properties and mechanical analysis
- [ ] BOM-derived mass ledger with verified values and uncertainty.
- [ ] CoG from actual component placements.
- [ ] Wheel reactions and support polygon.
- [ ] Tip stability for static, turning, braking and slope cases.
- [ ] Structural load paths and payload cases.
- **Exit:** calculations independently reviewed; payload remains unrated until physical validation.

## Gate 4 — Drive, braking and safety
- [ ] Torque/speed/duty calculations from exact motor/gearbox and wheel data.
- [ ] Stopping distance and fault-response analysis.
- [ ] Independent E-stop/safe-state architecture and verification plan.
- [ ] Battery/BMS/charging protection and wiring review.
- [ ] Thermal paths, ventilation and worst-case duty analysis.
- **Exit:** qualified review and controlled bench-test plan accepted before powered mobility.

## Gate 5 — Simulation and software
- [ ] URDF/Xacro links/joints from verified CAD and mass/inertia properties.
- [ ] ROS 2/Gazebo world, contact/friction, sensors and controller parameters traceable to evidence.
- [ ] Synthetic/mock scenarios explicitly labelled; no hardware-fidelity claim.
- [ ] CI-independent local tests, reproducible configs and logs.
- **Exit:** model consistency checks pass; simulation remains simulation, not safety certification.

## Gate 6 — Prototype and release
- [ ] One prototype built under controlled work order by an accountable prime contractor.
- [ ] As-built BOM, serial/lot traceability and deviations captured.
- [ ] Physical mass, CoG, wheel load, braking, E-stop, electrical and thermal tests passed.
- [ ] Applicable regulatory/compliance assessment complete.
- [ ] Factory release pack signed and version-locked.
- **Exit:** explicit Founder approval after evidence review. Until then manufacturing release = HOLD.
