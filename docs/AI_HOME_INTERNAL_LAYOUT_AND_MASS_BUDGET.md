# PUI89 AI HOME — Compact Layout and Current Mass Budget

**Status:** Preliminary design study only. No components are selected, purchased, assembled, weighed or validated.  
**Revised design envelope:** 270 mm wide × 320 mm deep × 304 mm high, including wheels and fixed external features.  
**Complete robot mass target:** 4–6 kg, including battery and all installed parts.  
**Maximum complete-robot design ceiling:** 10 kg, including battery and all installed parts; this is a ceiling, not a target.  
**Payload:** TBD until structural, traction, braking and stability calculations and controlled tests establish a defensible limit.  
**Use:** Indoor residential concept; supervised movement only if a mobility prototype is later developed.

## 1. Design rules

1. Design toward the 4–6 kg complete-robot mass target; never exceed the 10 kg complete-robot design ceiling.
2. The complete robot mass includes chassis, enclosure, wheels, motors, battery/BMS, computer, sensors, wiring, connectors, fasteners, guards and all installed accessories.
3. Payload is separate from robot mass and remains TBD until stability, wheel-load, torque, braking and runtime calculations and controlled tests establish a defensible limit.
4. Do not assume a payload rating or use an unapproved payload case. Evaluate payload only after the robot configuration and operating conditions are defined.
5. Do not invent subsystem mass allocations before candidate components and mechanical architecture are selected. Record each candidate's datasheet mass and later measure the physical part.
6. Keep heavy components low and near the centreline. Avoid top-heavy sensor towers and unnecessary displays, duplicate controllers, oversized motors or decorative structure.
7. Certified household smoke/fire/CO/electrical protection remains primary. AI HOME must not control locks, breakers, valves, appliances or certified alarms.

## 2. Preliminary packaging envelope

| Parameter | Single controlled nominal target | Assembly / design-freeze status |
|---|---:|---|
| Width | 270 mm | HOLD — native master assembly and fit not verified |
| Length / depth | 320 mm | HOLD — native master assembly and fit not verified |
| Height | 304 mm | HOLD — native master assembly and fit not verified |

All reference CAD generators use `cad/AI_HOME_MASTER_ENVELOPE.json` (configuration `AIH-ENV-270-320-304`). This resolves the nominal target discrepancy across reference sets; it does not approve the physical assembly or freeze the design.

The envelope includes wheels, fixed sensor housing, guards and permanent external features. Internal zones are not frozen until a CAD layout and exact component dimensions are available.

**Packaging priorities**
- Base: protected wheel/drive arrangement, low centre of gravity and safe floor clearance.
- Lower central zone: battery enclosure, BMS and power protection.
- Middle zone: compute/control electronics and serviceable wiring.
- Upper zone: only the sensors and indicators required for the first product task.
- Reserve ventilation, cable bend radius, connector access, wheel sweep and maintenance clearance.

A candidate two-powered-wheel plus two-support-wheel layout may be evaluated, but no drive arrangement is selected. Motor count and wheel geometry remain TBD pending torque, stability, floor-transition and stopping calculations.

## 3. Component-level mass ledger — required before design freeze

No unsupported per-subsystem allocations are assigned at this stage. Populate this table from official manufacturer datasheets, supplier documentation and physical weighing.

| Subsystem / item | Manufacturer and exact model | Quantity | Datasheet mass (g) | Measured mass (g) | Mounts / wiring allowance (g) | Evidence / status |
|---|---|---:|---:|---:|---:|---|
| Chassis and frame | TBD | TBD | TBD | TBD | TBD | Pending |
| Enclosure and access panels | TBD | TBD | TBD | TBD | TBD | Pending |
| Wheels, motors and drive | TBD | TBD | TBD | TBD | TBD | Pending |
| Battery, BMS and containment | TBD | TBD | TBD | TBD | TBD | Pending |
| Compute and control electronics | TBD | TBD | TBD | TBD | TBD | Pending |
| Sensors and mounts | TBD | TBD | TBD | TBD | TBD | Pending |
| Power conversion, fuses and protection | TBD | TBD | TBD | TBD | TBD | Pending |
| Wiring, connectors and strain relief | TBD | TBD | TBD | TBD | TBD | Pending |
| Guards, fasteners and service parts | TBD | TBD | TBD | TBD | TBD | Pending |
| **Complete robot mass** |  |  | **TBD** | **TBD** | **TBD** | Target 4–6 kg; never exceed 10 kg |

Do not declare the target achieved from estimates alone. Report the measured assembled mass, scale resolution, configuration, battery state and included accessories.

## 4. Preliminary BOM categories

| BOM group | Required evidence before selection |
|---|---|
| Chassis/frame and enclosure | CAD, material datasheets, strength/stability review, mass and manufacturing method |
| Wheels and drive units | Official datasheets, torque/speed/braking calculations, guarded moving parts and mass |
| Battery pack and BMS | Cell provenance, official datasheets, protection design, charging and thermal review, complete mass |
| Compute/control unit | Exact model, supported software, measured power/RAM/storage, licence and mass |
| Environmental sensors | Measurement range, accuracy, drift, calibration and placement data |
| Power conversion and protection | Voltage/current budget, fuse/protection calculations and component ratings |
| Wiring/connectors | Current rating, insulation, strain relief, temperature and service ratings |
| Fasteners, seals and guards | Material/grade, retention, serviceability, inspection and mass |

No purchases, supplier contact, account creation, trials, package installations or paid services are authorised. Research must use official, freely accessible manufacturer documentation where available; country of origin, licence, ongoing cost and safety approvals require separate review.

## 5. Engineering gates before design freeze

- [ ] Reconciled native CAD and controlled drawings establish the complete external envelope against GEO-DCN-001; no CAD envelope or tolerance is approved while Design Freeze is HOLD.
- [ ] Component-level mass ledger targets 4–6 kg and proves the complete robot remains at or below 10 kg.
- [ ] Physical weighing confirms the assembled mass; estimates are not reported as measurements.
- [ ] Centre-of-gravity and tip-resistance analysis covers turns, slopes and emergency stops.
- [ ] Drive torque, speed, wheel loading, stopping distance and floor-transition limits are calculated.
- [ ] Payload remains TBD until structural, traction, braking and stability calculations and controlled tests establish a defensible limit.
- [ ] Battery energy, peak/continuous current, BMS, charging and thermal limits are documented.
- [ ] Electrical protection, fuse sizing, connector ratings and wiring diagram are reviewed.
- [ ] Sensor placement, coverage, blind spots, calibration and environmental limits are documented.
- [ ] Thermal dissipation, ventilation, ingress paths and maintenance access are assessed.
- [ ] Privacy/data-flow review is complete before camera/audio capture.
- [ ] Bench and supervised validation plans define pass/fail criteria and safe abort conditions.

## 6. Explicit limitations

This document does not establish that the proposed compact envelope or 4–6 kg mass target is mechanically feasible, nor does it establish any payload capacity. It does not establish a prototype, selected components, real sensor integration, runtime, navigation performance, waterproofing, fire resistance, IP rating, certified alarm function or safety certification. Stair climbing and outdoor terrain operation are out of scope. Unknown values remain TBD.

## 7. Review record

Record revisions, reviewers, exact changed values, supporting datasheets/calculations, physical weighing records and unresolved risks. Never convert a planning target or supplier-listed mass into a measured result without weighing the actual installed part.


---

**Geometry control — GEO-DCN-001:** Owner target W 270 × D 320 × H 304 mm is provisional and not validated/frozen. Historical R05 W 260 × D 315 × H 334 mm is reference-only and not for manufacture. Native CAD reconciliation, packaging/clearance, mass/CG review and Founder Design Freeze remain HOLD. See `docs/AI_HOME_GEOMETRY_BASELINE_DECISION_GEO-DCN-001.md`.

## Controlled dimensions and area-capacity baseline — 2026-12-29

Nominal design target: **270 × 320 × 304 mm (W × D × H)** within the broader envelope W 250–280 mm, D 300–330 mm, H 300–350 mm. Complete mass target 4–6 kg including battery and installed hardware; maximum design ceiling 10 kg; payload TBD. These are targets, not measured values.

**CAD closure item:** Rev X2 exported STL measures **270 × 320 × 262 mm**, 42 mm below nominal height. The internal package and mass/CG cannot be frozen until the actual CAD geometry, selected component instances and BOM are reconciled. Historical R05 remains a separate reference.

Area planning target: **150 m² per robot per accessible floor**, not validated. One robot is assigned to one floor only; larger floors may require multiple robots. Physical 50/100/150 m² trials are NOT RUN. See [controlled baseline](AI_HOME_CONTROLLED_PRODUCT_DIMENSIONS_AND_AREA_CAPACITY_BASELINE_V1.0.md).
