# PUI89 AI HOME — Compact Layout and 5 kg Preferred Target Mass Plan

**Status:** Preliminary design study only. No components are selected, purchased, assembled, weighed or validated.  
**Revised design envelope:** 25–28 cm wide × 30–33 cm deep × 30–35 cm high, including wheels and fixed external features.  
**Preferred complete robot mass:** 5 kg, including battery and all installed parts.  
**Complete installed-system mass target and ceiling:** 4–6 kg target; 10 kg maximum complete-mass design ceiling including battery and all installed hardware. The 10 kg ceiling is not a payload rating.
**Payload:** TBD / not rated. Do not assign an initial or stretch payload until structural strength, traction, braking, stability, wheel loads, centre of gravity and endurance are calculated and validated.
**Use:** Indoor residential concept; supervised movement only if a mobility prototype is later developed.

## 1. Design rules

1. Design toward a preferred complete installed-system mass within the 4–6 kg target; never exceed the 10 kg complete-mass design ceiling without a formally revised engineering baseline.
2. The complete robot mass includes chassis, enclosure, wheels, motors, battery/BMS, computer, sensors, wiring, connectors, fasteners, guards and all installed accessories.
3. Payload is separate from robot mass and must be included in stability, wheel-load, torque, braking and runtime calculations.
4. Loaded-mass cases remain TBD until a payload is derived from structural, traction, braking, stability, wheel-load and endurance calculations. Do not assume 1 kg or 2 kg payload capacity.
5. Do not invent subsystem mass allocations before candidate components and mechanical architecture are selected. Record each candidate's datasheet mass and later measure the physical part.
6. Keep heavy components low and near the centreline. Avoid top-heavy sensor towers and unnecessary displays, duplicate controllers, oversized motors or decorative structure.
7. Certified household smoke/fire/CO/electrical protection remains primary. AI HOME must not control locks, breakers, valves, appliances or certified alarms.

## 2. Preliminary packaging envelope

| Parameter | Proposed range | CAD envelope for initial fit check |
|---|---:|---:|
| Width | 250–280 mm | 280 mm maximum |
| Nominal external envelope | 315 × 260 × 330 mm (L × W × H) | 315 × 260 × 330 mm nominal target; detailed clearances and tolerances require CAD verification |
| Height | 300–350 mm | 350 mm maximum |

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
| **Complete installed-system mass** |  |  | **TBD** | **TBD** | **TBD** | Target 4–6 kg; maximum complete-mass design ceiling 10 kg; verify by component BOM and scale |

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

- [ ] CAD verifies the nominal 315 × 260 × 330 mm external envelope, including wheels, sensor housing, guards and permanent features.
- [ ] Component-level mass ledger targets a 4–6 kg complete installed system and verifies that the complete mass remains below the 10 kg design ceiling; this is not a payload rating.
- [ ] Physical weighing confirms the assembled mass; estimates are not reported as measurements.
- [ ] Centre-of-gravity and tip-resistance analysis covers turns, slopes and emergency stops.
- [ ] Drive torque, speed, wheel loading, stopping distance and floor-transition limits are calculated.
- [ ] Payload remains TBD until independently calculated and physically validated; no rated payload is currently assigned.
- [ ] Battery energy, peak/continuous current, BMS, charging and thermal limits are documented.
- [ ] Electrical protection, fuse sizing, connector ratings and wiring diagram are reviewed.
- [ ] Sensor placement, coverage, blind spots, calibration and environmental limits are documented.
- [ ] Thermal dissipation, ventilation, ingress paths and maintenance access are assessed.
- [ ] Privacy/data-flow review is complete before camera/audio capture.
- [ ] Bench and supervised validation plans define pass/fail criteria and safe abort conditions.

## 6. Explicit limitations

This document does not establish that the proposed compact envelope, 4–6 kg complete-system target or 10 kg complete-mass ceiling is mechanically feasible. Payload remains TBD and is not rated. It does not establish a prototype, selected components, real sensor integration, runtime, navigation performance, waterproofing, fire resistance, IP rating, certified alarm function or safety certification. Stair climbing and outdoor terrain operation are out of scope. Unknown values remain TBD.

## 7. Review record

Record revisions, reviewers, exact changed values, supporting datasheets/calculations, physical weighing records and unresolved risks. Never convert a planning target or supplier-listed mass into a measured result without weighing the actual installed part.
