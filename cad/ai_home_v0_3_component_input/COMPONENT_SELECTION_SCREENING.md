# AI HOME component selection screening — evidence-led fast-track

**Status:** PRE-SELECTION / NO COMPONENT APPROVED  
**Mass reference:** approximately 6 kg target; 10 kg ceiling.  
**Sourcing rule:** China-origin/China-controlled parts excluded; unknown COO, ownership/control, site, sub-tier or material provenance = HOLD.  
**Release effect:** none. No procurement, fabrication, energization, charging, powered motion, EVT or manufacturing release is authorized.

## Primary-source candidate screened

### ez-Wheel SWD Core — ezSWDcore.14/C (family reference)

Manufacturer datasheet: https://www.ez-wheel.com/storage/upload/pdf/ezswdcore14-c-04032022-datasheet-en.pdf  
Manufacturer manual: https://www.ez-wheel.com/storage/upload/pdf/swd-products-v20x-04042024-user-manual-en.pdf  
Manufacturer product page: https://www.ez-wheel.com/en/safety-gear-motor

The datasheet lists 24 VDC, 20 Nm nominal at 100 rpm, 185 W S1, 37 Nm peak, 412 ppr safety encoder, CANopen Safety, IP66 electronics and 3.7 kg per unit. The manual shows a label example with item code 23327SC028A1 and “MADE IN FRANCE”.

**Disposition: REJECT against the current ~6 kg robot mass target.** Two units alone weigh 7.4 kg, before chassis, battery, compute, sensors, covers, wiring and fasteners. This is 1.4 kg above the target and 74% of the 10 kg ceiling. Do not revise the product mass target implicitly.

The French-origin label applies to the cited manual example only. It does not prove current orderable variant COO, ownership/control, sub-tier origin, cells/material origin or provenance of all variants. Exact current MPN/revision, option configuration, mass, CAD/STEP and written provenance remain unverified.

### ez-Wheel SWD Starter Kit ROS — architecture reference only

Manufacturer page: https://www.ez-wheel.com/en/development-kit-for-agv-and-amr

The manufacturer describes two SWD Core drives, an IDEC SE2L safety scanner, an industrial PC with ROS and a 24 V / 9 Ah battery. **Not selected**: total kit mass, envelope, exact order codes, battery chemistry/cell origin, PC model, full BOM and supplier provenance are not established for AI HOME. IDEC SE2L is only a named scanner family here; no exact model is approved.

## Component disposition

| Subsystem | Result | Missing evidence / decision |
|---|---|---|
| Motor / gearbox / drive wheel | ez-Wheel candidate rejected on mass | Need a lower-mass exact MPN with torque-speed-duty calculations, brake/encoder details, CAD/STEP, mass and provenance |
| Passive wheels, bearings, fasteners | HOLD | Load ratings, materials, fit/tolerance, exact MPN, CAD and provenance |
| Battery / BMS / charger | HOLD; none selected | Voltage window, chemistry, capacity, peak/continuous current, protection, charge profile, cell/BMS MPNs, UN 38.3 and provenance |
| Compute | HOLD; none selected | Workload/performance budget, memory/storage, OS lifecycle, thermal/power/I/O, mass, MPN and provenance |
| LiDAR / depth / IMU / encoder | HOLD; none selected | Coverage/FOV/range/resolution, blind zones, mounting, timing/interface, privacy, exact MPN/CAD and provenance |
| Harness / connectors / power distribution | HOLD | Schematics, pinouts, wire sizing, fusing, grounding, thermal/EMC ratings and exact MPNs |
| Chassis / enclosure | HOLD | Approved datum/keep-out layout, material, loads, service access, tolerances, mass and native CAD |

## Requirements still needed before defensible selection

1. Freeze operating and maximum mass, payload allowance, mass reserve and subsystem mass allocation.
2. Freeze wheel layout, drive topology, wheel diameter, track/wheelbase, floor friction, speed, acceleration/deceleration, turning radius, threshold/gap, slope, braking/holding and duty cycle.
3. Define load cases, mass distribution, centre-of-gravity envelope, impact/shock and tip-over criteria.
4. Define runtime, standby, charging window, average/peak power, motor startup/stall current, compute/sensor loads and battery reserve.
5. Define floor/environment, temperature/humidity, dust/liquid exposure, acoustic limit, cleaning agents and service life.
6. Define sensing coverage, minimum obstacle size, blind zones, mounting, data retention and physical capture inhibit. Face recognition remains excluded.
7. Approve mechanical datums, keep-out volumes, service access, tolerances, cable bend radii and thermal clearances.
8. Require documentary evidence for legal manufacturer, ownership/control, manufacturing site, sub-tier suppliers, cells, materials and process origin.

No values are invented to fill these gaps.

## Evidence acceptance rules

For every physical part require exact orderable MPN/revision/options and label; manufacturer datasheet, dimensioned drawing, native editable CAD and STEP; mass/dimensions/datums; connector/pinout and electrical/thermal limits; manufacturer COO and exact manufacturing site; ownership/control and relevant sub-tier provenance; applicable safety declarations/test reports; original files hashed from received bytes; independent review with date, scope, exceptions and HOLD/PASS per claim.

A distributor listing, search result, marketing statement, checkbox or NON_CHINA_VERIFIED field is not sufficient provenance evidence. A SHA-256 hash proves byte integrity only, not document authenticity or claim truth.

## Gate mapping

| Gate | Required evidence | Current |
|---|---|---|
| G01 CAD assembly | Exact-variant CAD, datum-controlled native assembly and linked part tree | HOLD |
| G02 interference | Exact-solid assembled-part checks and classified clearance/contact results | NOT_RUN |
| G03 mesh | Per-part mesh validation | NOT_RUN |
| G04 serviceability | Access, removal/replacement, cable routing, maintenance review | HOLD |
| G05 BOM | Exact MPN/revision, quantity, mass, datasheet and evidence lineage | HOLD |
| G06 instance register | Every instance linked to BOM and geometry | HOLD |
| G07 provenance | Independently reviewed COO/site/ownership/sub-tier/material evidence | HOLD |
| G08 battery/BMS | Pack/cell/BMS/charger design, protection, thermal and tests | HOLD |
| G09 electrical | Schematic, harness, connectors, wire sizing, fusing, grounding, EMC and power budget | HOLD |
| G10 FEA/thermal | Approved loads/materials/constraints, solver validation, mesh convergence, thermal cases | NOT_RUN |
| G11 safety/cyber | Hazard/risk analysis, safety architecture, fault injection, privacy/cyber tests | HOLD |
| G12 physical EVT | Controlled prototype, calibrated instruments, approved procedures and raw results | NOT_RUN |
| G13 Manufacturing Release | All prior gates closed and authorized sign-offs | HOLD |

## Current disposition

- Approved components: **0**.
- Independently verified supplier/component provenance packages: **0**.
- Native product assembly: **not available**.
- Product exact-solid interference: **not run**.
- Electrical schematic/harness/power budget: **not released**.
- Mass/CG, stability, FEA, thermal and physical EVT: **not verified**.
- Manufacturing Release: **HOLD**.

This screening rejects one sourced drive candidate against the current mass target. It does not claim all missing components have been found or any engineering gate closed.
