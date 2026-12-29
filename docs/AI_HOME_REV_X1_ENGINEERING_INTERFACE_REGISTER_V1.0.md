# AI HOME Rev X1 — Engineering Interface Register V1.0

**Status:** CONTROLLED WORKING REGISTER / ALL PHYSICAL INTERFACES HOLD  
**Geometry decision:** GEO-DCN-001  
**Owner target:** W 270 × D 320 × H 304 mm (provisional, not validated or frozen)

## 1. Purpose

This register is the common evidence contract for CAD packaging, BOM selection, mechanical/electrical analysis and simulation. Promote an interface from HOLD only when exact manufacturer/model/revision and source evidence are attached and reviewed. A generic family page is not an interface drawing.

## 2. Interface control table

| Interface | Required controlled inputs | Required evidence | State |
|---|---|---|---|
| Wheel / floor contact | Wheel OD, width, material, hub, rated load, friction assumptions, axle/bearing interface | Manufacturer datasheet, dimensioned drawing, load rating | HOLD / TBD |
| Drive motor + gearbox | MPN, output torque/speed, ratio, duty, current, voltage, shaft, mounting pattern, mass, thermal limits | Official datasheet, outline drawing, performance curves | HOLD / TBD |
| Support/caster wheel (if used) | Exact type, OD, trail/swivel geometry, load, mounting, floor-transition limits | Official drawing and datasheet | HOLD / architecture undecided |
| Chassis / frame | Material grade, thickness/section, joining method, mounting datums, allowable stress, mass | Material evidence, controlled drawing, analysis | HOLD / TBD |
| Battery pack + BMS | Cell/pack MPN, chemistry, voltage, capacity, peak/continuous current, protection, dimensions, mass, thermal limits | Cell/pack/BMS datasheets, traceability, safety docs, pack drawing | HOLD / TBD |
| Compute/control | Board MPN/revision, dimensions, mass, connectors, input range, peak/idle power, thermal envelope | Official datasheet, drawing, licence/security support | HOLD / TBD |
| Sensors | MPN, dimensions, FOV/range, accuracy, response, mounting, calibration, power, privacy behavior | Official datasheet, dimensioned drawing, interface/software docs | HOLD / TBD |
| Power distribution | Voltage rails, current budget, fuse curves, wire gauge, connector ratings, fault isolation | Official ratings, electrical schematic, protection calculation | HOLD / TBD |
| Enclosure / guards | Material grade, wall/section, fasteners, seals, impact/heat properties, service opening | Material datasheet, drawings, hazard-driven test criteria | HOLD / TBD |
| Service access | Tool envelope, access direction, connector mating space, cable bend radius, replacement sequence | Component drawings, service task analysis, assembly review | HOLD / TBD |
| Dock / charging | Contact geometry, polarity, current, interlocks, thermal/fault behavior | Charger/connector datasheets, electrical safety review | HOLD / TBD |

## 3. Non-China provenance gate

Each BOM line must separately record manufacturer legal name and ownership/beneficial-control evidence; exact MPN/revision and official source; country of manufacture for the actual item/lot; COO/lot/serial or supplier declaration; subassembly/material/process origins; distributor versus actual factory location; and China-origin dependency screen for components, firmware, models, cloud, compute, tooling and production inputs.

**Unknown, conflicting, distributor-only or unsupported origin evidence = HOLD.** A non-Chinese brand name or seller location does not prove non-China origin. No sourcing approval, purchase or supplier contact is authorized by this register.

## 4. Calculation input contract

| Analysis | Minimum inputs | Output | No-go condition |
|---|---|---|---|
| Mass budget | Exact item mass, quantity, mount/wire allowances | Installed mass and uncertainty | Critical mass unsupported |
| CoG | Each item mass and 3D installed coordinates | X/Y/Z CoG and sensitivity | Missing mass or placement |
| Wheel loads | CoG, wheel coordinates, support geometry, payload cases | Static wheel reactions and margins | Support geometry/load cases undefined |
| Tip stability | Support polygon, CoG, acceleration/slope/turn/brake cases | Tip margin / overturning moment | Dynamic inputs unjustified |
| Drive torque | Wheel radius, total mass, rolling resistance, slope, acceleration, efficiency | Required torque/speed per drive | Primary input assumed without evidence |
| Braking | Speed, mass, wheel-ground behavior, actuator/control response, fault cases | Stopping distance and safe-state design | No independent stop path / response unknown |
| Thermal | Component losses, duty, ambient, enclosure/material, ventilation | Temperatures and margins | Datasheet limits or heat path unknown |
| Electrical | Voltage/current envelopes, wire/connector/fuse ratings, fault cases | Schematics, protection and fault analysis | Ratings/fault clearing unverified |

## 5. Evidence status vocabulary

- TBD: value not yet established.
- HOLD: work cannot advance through dependent gate.
- RESEARCH_ONLY: candidate identified but not approved.
- DATASHEET_VERIFIED: official document matches exact MPN/revision.
- ORIGIN_VERIFIED: actual manufacturing/lot origin and ownership/dependency checks supported.
- CALCULATED: reproducible calculation with traceable inputs and assumptions.
- SIMULATED: simulation executed with documented model and parameters; not physical validation.
- PHYSICALLY_TESTED: controlled test report and calibrated-equipment evidence exist.
- APPROVED: designated reviewer/owner explicitly accepted the evidence.

## 6. Gate dependencies

1. Datasheet, outline drawing and origin evidence precede component approval.
2. Approved component interfaces precede detailed CAD packaging.
3. Detailed CAD and component masses/locations precede mass, CoG, wheel-load and clearance closure.
4. Mechanical architecture and verified drive data precede drive/braking calculations.
5. Exact battery/electrical components and ratings precede electrical/thermal verification.
6. Verified geometry and physical parameters precede high-fidelity ROS 2/Gazebo simulation.
7. Prototype and controlled validation precede manufacturing release.

No downstream gate may be marked PASS by substituting placeholders, generic catalogue dimensions or synthetic inputs for real hardware evidence.

---

## Document ownership and completion rule

**Document owner and authoring responsibility: GPT/PUI89.** GPT/PUI89 is responsible for preparing, maintaining, reconciling and technically reviewing this document and its linked engineering evidence. The factory is not the author or design owner; its role is limited to executing the released physical prototype build and returning factual as-built, inspection and physical-test records. GPT/PUI89 will incorporate and evaluate those records in the controlled documentation set.

A document is not considered technically closed merely because it has been drafted. Closure requires its stated inputs, evidence, calculations, reviews, traceability and acceptance criteria to be complete. Unknown values remain TBD/HOLD; no invented MPN, dimensions, origin, performance, test result or certification may be inserted to create an appearance of completion. This document does not authorise procurement, fabrication or physical testing.
