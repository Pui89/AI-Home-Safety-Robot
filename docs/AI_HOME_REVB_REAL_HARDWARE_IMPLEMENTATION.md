# PUI89 AI HOME — Rev B Real-Hardware Implementation Baseline

**Revision:** Rev B / Engineering implementation baseline  
**Status:** IMPLEMENTATION PLAN — NOT BUILT / NOT TESTED / NOT EU CONFORMITY ASSESSED  
**Branch:** `feat/ai-home-rev-b-real-hardware-implementation`

## 1. Controlled product envelope

| Parameter | Rev B baseline | Gate |
|---|---:|---|
| External width | 270 mm nominal | CAD envelope verification |
| External depth | 320 mm nominal | CAD envelope verification |
| External height | 304 mm nominal | CAD envelope verification |
| Complete robot mass | 4–6 kg target | Component mass ledger and measured weighing |
| Maximum complete mass | 10 kg absolute design ceiling | Reject configuration above ceiling |
| Mobility | Four-wheel, indoor, supervised | Mechanical and safety validation |
| Payload | TBD; no payload rating approved | Structural, traction, stability and braking evidence |

Dimensions include wheels and fixed external sensor housings. Complete mass includes battery, BMS, chassis, wheels, motors, compute, sensors, wiring, enclosure, guards and all installed hardware. Payload is additional and must be defined separately. The previous 6 kg hard ceiling and 8 kg target are superseded by this baseline; 10 kg is the ceiling, not a target.

## 2. Implementation sequence and release gates

| Gate | Work product | Exit evidence | Current status |
|---|---|---|---|
| G0 — Source audit | CAD/source inventory, repository file map, revision baseline | Exact source files, commit and dependencies recorded | IN PROGRESS / source files not yet located |
| G1 — Requirements freeze | Intended use, operating environment, envelope, mass, payload, speed and duty-cycle requirements | Approved requirements and traceability matrix | DOCUMENTED / values TBD |
| G2 — Mechanical design | Chassis, wheelbase, wheel diameter, guards, bumper, battery bay, service access and privacy shutter | CAD interference review, mass/CG calculation, drawings and tolerances | NOT IMPLEMENTED |
| G3 — Electrical design | Power tree, battery/BMS/charger, protection, wiring, connectors, grounding, motor drive and E-stop circuit | Schematics, exact datasheets, current/thermal calculations and independent review | NOT IMPLEMENTED |
| G4 — Software/firmware | Motor interface, encoder acquisition, watchdog, fault state, manual control and safe-stop interface | Hardware-independent tests plus HIL plan; no AI direct-to-actuator path | NOT VERIFIED |
| G5 — Design verification | FMEA/risk assessment, design review, simulation, test fixtures and manufacturing package | Closed critical design actions; approved test procedures | NOT STARTED |
| G6 — Design freeze | Released CAD, BOM, schematics, firmware, assembly and inspection instructions | Signed revision-controlled release package | NOT STARTED |
| G7 — Real hardware build | Manufacture/assemble one controlled prototype | Serialised build record, as-built BOM, inspection and photographs | NOT STARTED |
| G8 — Physical verification | Electrical, mobility, braking, obstacle/drop-off, thermal, endurance and privacy tests | Raw logs, calibrated instruments, pass/fail reports and corrective actions | NOT STARTED |
| G9 — EU conformity assessment | Applicable legislation/standards, technical documentation and conformity route | Product-specific legal review, required tests and EU declaration before placing on market | NOT STARTED |

Do not skip gates. Simulation cannot establish physical safety. A prototype build is not a conformity assessment.

## 3. Mechanical implementation requirements

- Preserve the 270 × 320 × 304 mm nominal envelope unless verified packaging or safety analysis requires a controlled change.
- Keep battery and other high-mass components low and close to the centreline.
- Define wheel diameter, wheelbase, track width, ground clearance, turning envelope and floor-transition limits from the actual motor/wheel geometry.
- Guard wheel/drive pinch and entanglement points; provide replaceable compliant bumpers and accessible service panels.
- Provide secure battery retention, protected cable routing, strain relief, ventilation and tool-controlled service access.
- Include a manually operated opaque camera lens cover. It must not have a motor/servo/solenoid; physical closure must inhibit capture in hardware. Camera and microphone controls remain separate.
- Calculate static and dynamic stability, tipping margin, wheel loading, chassis deflection and fastener retention for the final configuration.
- Payload remains unapproved until calculations and physical tests establish a rating.

## 4. Electrical architecture — design constraints, not a wiring instruction

Logical architecture: battery cells/pack → chemistry-compatible BMS → main disconnect and coordinated protection → power distribution → separately protected regulated rails for compute, logic/sensors and motor power.

- Do not connect a 4S LiFePO4 pack directly to a nominal 12 V motor bus. Its full-charge voltage is above 12 V. A regulated motor supply or a revised motor/pack architecture must be selected from exact datasheets and measured loads.
- Do not carry forward a 15 A fuse, 20 A BMS limit or 2.5 A motor-current setting as approved values. Recalculate continuous, peak, stall, startup and fault currents; coordinate fuse, BMS, wiring, connectors, PCB traces, driver limits and thermal ratings.
- The four previously proposed motors have a stated 5.5 A stall current each; 22 A aggregate is a theoretical simultaneous-stall reference, not a normal operating-current prediction. Verify the exact motor model/datasheet and driver configuration before use.
- Define motor-driver topology and channel allocation explicitly for four motors, encoders and differential/skid steering. Verify current limiting, regenerative energy handling, thermal shutdown and fault reporting for the exact controller revision.
- E-stop must act through an independently engineered safety-related circuit and must not rely on ROS 2, Linux, the AI computer, Wi-Fi or an application. Define the safe stopping method; simply removing motor power may allow coasting.
- Use a separate deterministic supervisor/watchdog for movement permission and fault handling. AI/model outputs may request a task but cannot directly energise actuators.
- Battery chemistry, cell origin, pack construction, BMS, charger, temperature sensing, enclosure and transport documentation require traceable evidence and compatibility review.

No fuse rating, wire gauge, connector, battery capacity, charger, driver or rail converter is approved by this document.

## 5. Minimum mobility safety requirements

Before any powered movement test, complete a product-specific risk assessment and approve:
- independent, physically accessible emergency stop and deliberate reset;
- bounded speed/acceleration and a measured stopping-distance envelope;
- wheel guarding, pinch-point review and compliant bumper sensing;
- obstacle and drop-off detection with verified coverage and fault response;
- safe response to encoder failure, sensor obstruction, localisation loss, watchdog timeout, communication loss, low battery, overtemperature and brownout;
- no automatic motion restart after power restoration or fault reset;
- supervised test enclosure, remote power isolation where appropriate, exclusion zone and documented test operator.

Numeric speed, acceleration, stopping-distance and detection thresholds remain TBD until derived from risk assessment, component limits and controlled tests.

## 6. Supply-chain eligibility and evidence

PUI89 policy prohibits China-origin components, materials, subassemblies, equipment and manufacturing inputs, and Chinese ownership/control or prohibited Chinese business/manufacturing partnerships. Each BOM line must include:
- manufacturer, exact model/part number, revision and official datasheet;
- country of manufacture/origin evidence for the actual item and relevant subcomponents;
- supplier legal identity and ownership/control screening;
- material grade, lot/serial/traceability where applicable;
- applicable safety, EMC, battery and transport documents;
- licence/terms for software, firmware, models and dependencies;
- dated quotation and total landed-cost estimate before any future purchase approval.

Missing or ambiguous evidence = HOLD / NOT VERIFIED. Distributor location or brand headquarters alone does not establish country of origin. No supplier is approved by inclusion in a candidate list. No purchasing is authorised by this plan.

## 7. EU market-access workstream

Determine the product's intended use, classification, applicable Union legislation and conformity-assessment route before design freeze. Assess applicability and current harmonised standards for machinery/product safety, EMC, radio equipment if radio is present, RoHS, batteries, WEEE, cybersecurity and other relevant requirements. Do not assume every standard applies or that a component CE mark certifies the complete robot.

Prepare a technical file with risk assessment, drawings, BOM, schematics, calculations, software/cybersecurity records, instructions, test reports, manufacturing controls and EU Declaration of Conformity as applicable. Confirm transition dates and legal obligations against the actual date the product is placed on the EU market. No CE/conformity claim is authorised until the full applicable process is completed.

## 8. Prototype verification matrix

| ID | Verification | Required evidence | Status |
|---|---|---|---|
| RB-MECH-01 | External envelope | CAD measurement and as-built measurement | NOT TESTED |
| RB-MASS-01 | Complete mass | Component ledger and calibrated scale record | NOT TESTED |
| RB-STAB-01 | CG/tip resistance | Calculation, defined test surface and supervised results | NOT TESTED |
| RB-DRV-01 | Torque/speed/current | Exact motor/wheel data and measured loaded tests | NOT TESTED |
| RB-PWR-01 | Power rails and protection | Schematics, load tests, fault tests and thermal records | NOT TESTED |
| RB-ESTOP-01 | Independent E-stop | Circuit inspection, stop measurements and reset/fault tests | NOT TESTED |
| RB-SAFE-01 | Obstacle/drop-off response | Coverage map, repeatable test cases and stopping traces | NOT TESTED |
| RB-THERM-01 | Thermal endurance | Instrumented worst-case duty-cycle report | NOT TESTED |
| RB-PRIV-01 | Manual camera shutter | Physical inspection, cycle/wear, inhibit and fault-injection evidence | NOT TESTED |
| RB-CYB-01 | Secure update/offline/fault handling | Threat review, software inventory and negative tests | NOT TESTED |
| RB-EMC-01 | EMC/electrical safety | Applicable test-lab reports for final configuration | NOT TESTED |
| RB-EU-01 | Conformity file | Product-specific legal/technical review and required declarations | NOT STARTED |

## 9. Build record template

For each prototype, record build ID/serial, released design revision, date, operator, supplier and origin evidence, as-built BOM, component lot/serial numbers, firmware/software hashes, assembly inspection, deviations, instrument calibration, test setup, raw logs, failures, corrective actions and retest links.

## 10. Current implementation truth

- Rev B engineering baseline and cross-linked implementation artifacts are documented.
- Preliminary envelope CAD source and simulation-only motion supervisor now exist; neither is a released manufacturing design or physical control system.
- A representative local assertion run passed five motion-supervisor checks; full repository CI has not been executed.
- Exact hardware selection, verified non-China BOM, procurement and assembly remain NOT VERIFIED / NOT BUILT.
- Physical safety validation and EU conformity remain NOT TESTED / NOT CERTIFIED.


## 11. Rev B implementation artifacts

- Parametric external-envelope CAD study: [cad/AI_HOME_REVB_ENVELOPE.scad](../cad/AI_HOME_REVB_ENVELOPE.scad). This is an envelope/packaging reference only, not a manufacturing-ready chassis.
- Fail-closed motion proposal supervisor: [src/pui89_home/robot.py](../src/pui89_home/robot.py). Simulation/contract layer only; no motor-driver or hardware I/O.
- Motion safety contract tests: [tests/test_robot_motion_proposal.py](../tests/test_robot_motion_proposal.py). The isolated motion-proposal test suite passed 9 tests after strict input-type hardening; full repository CI and GitHub Actions have not been executed in this session. Full repository CI and GitHub Actions have not been executed in this session.
- Non-China BOM evidence register: [AI HOME Rev B Non-China BOM Evidence Register](AI_HOME_REVB_NON_CHINA_BOM_EVIDENCE_REGISTER.md). Current verified and approved BOM count: zero.
- Rev B controlled mass, power, layout and sourcing records have been aligned to 4–6 kg target, 10 kg absolute ceiling and payload TBD.

**Updated implementation truth:** CAD envelope source and simulation-only motion supervisor are IMPLEMENTED as preliminary software artifacts, not validated engineering designs. Physical hardware, manufacturable CAD, verified BOM, physical safety tests and EU conformity remain outstanding.
