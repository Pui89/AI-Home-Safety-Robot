# PUI89 AI HOME — Mechanical & Mobility Engineering Calculation Contract

**Document ID:** P89-HOME-MECH-002  
**Date:** 26 December 2026  
**Status:** IMPLEMENTED AS ENGINEERING METHOD / INPUTS NOT YET VERIFIED / NO HARDWARE RELEASE  
**Applies to:** Existing four-wheel indoor AI HOME only  
**Authority:** Subordinate to the product requirements, unified engineering standard, safety gate and manufacturing controls.

## 1. Purpose and release boundary

This contract turns the AI HOME mechanical and mobility workstream into a reproducible calculation and verification sequence. It defines the inputs, equations, required evidence and stop conditions before a drive layout, motor, wheel, battery, payload or fabrication drawing can be frozen.

It does not select a supplier or part, authorize purchasing, establish a payload rating, prove a stopping distance, or authorize autonomous operation. Unknown inputs remain TBD. Calculations based on assumptions must be labelled illustrative and cannot be promoted to measured or verified results.

## 2. Locked product constraints

| Parameter | Controlled value | Status |
|---|---:|---|
| Width | 250–280 mm | Proposed envelope |
| Depth | 300–330 mm | Proposed envelope |
| Height | 300–350 mm | Proposed envelope |
| Complete mass target | 4–6 kg, all installed hardware and battery | Target only |
| Complete mass ceiling | 10 kg | Design ceiling, not target |
| Payload | TBD | No rating |
| Mobility | Four-wheel, indoor, supervised initial tests | Product scope |
| Stairs / lifts / outdoor terrain | Out of baseline scope | Not supported |
| Initial motion | Low-speed, supervised, controlled test area | Proposed test restriction |

The complete-mass ledger must include chassis, enclosure, wheels, motors, gearboxes, drivers, battery/BMS, compute, sensors, wiring, connectors, fasteners, guards and all permanently installed items. Payload is accounted separately and cannot be used to hide installed mass.

## 3. Required input register — no silent defaults

Before numeric sizing, record each input with value, unit, source, revision, date, uncertainty and reviewer.

| Input group | Required parameters | Evidence required |
|---|---|---|
| Mass | Empty/installed mass, payload scenarios, per-wheel mass distribution | Component datasheets and measured mass when available |
| Geometry | Wheel radius, wheelbase, track width, ground clearance, CG coordinates and height | Controlled CAD and mass properties |
| Motion | Maximum test speed, acceleration, deceleration, turning rate, duty cycle | Approved operating requirements |
| Floor | Surface type, slope, transition height, friction range, contamination conditions | Defined test surfaces and measured/traceable assumptions |
| Drive | Drive topology, wheel count driven, gearbox ratio, efficiency, motor torque-speed curve | Exact manufacturer datasheets |
| Electrical | Battery voltage range, BMS limits, motor-driver current, wiring/fuse ratings | Datasheets and reviewed power schematic |
| Safety | E-stop architecture, independent motor inhibit, bumper/cliff response | Schematic, hazard analysis and test procedure |
| Environment | Temperature, dust/spill exposure, acoustic and ventilation constraints | Product operating-domain specification |

Missing or contradictory critical input = HOLD. A catalogue headline, generic motor listing or nominal voltage alone is not adequate evidence.

## 4. Calculation sequence

### 4.1 Wheel loading and mass distribution

For total supported mass:

\[
m_{total}=m_{robot}+m_{payload}
\]

\[
W=m_{total}g
\]

For four wheels, do not assume equal quarter-load without a justified symmetric geometry and CG. Obtain reactions from a static support model using the actual wheel contact coordinates and CG. For a rectangular support polygon, calculate the vertical reactions from force and moment equilibrium. Include payload location and battery/compute placement.

Required outputs: each wheel's static reaction, worst-case reaction under allowed payload placement, design load case and margin. Check wheel, bearing, axle, bracket, chassis and floor-contact limits independently.

### 4.2 Traction and wheel torque

For a defined grade angle \(\theta\), acceleration \(a\), rolling-resistance coefficient \(C_{rr}\) and total mass:

\[
F_{req}=m_{total}a+m_{total}g\sin(\theta)+C_{rr}m_{total}g\cos(\theta)
\]

If \(n_d\) wheels are driven and load sharing is justified:

\[
T_{wheel,ideal}=\frac{F_{req}r}{n_d}
\]

Motor-side torque must account for drivetrain efficiency \(\eta\) and gearbox ratio \(G\):

\[
T_{motor}=\frac{T_{wheel}}{G\eta}
\]

Use the manufacturer's continuous and peak torque-speed curves at the actual voltage, temperature and duty cycle. Include starting, turning, floor transitions, obstruction recovery and thermal derating. Do not use stall torque as a continuous operating rating. If load sharing, friction or efficiency is unknown, keep the sizing result provisional and test conservatively.

### 4.3 Speed and power

\[
\omega_{wheel}=\frac{v}{r}
\qquad
P_{mechanical}=F_{req}v
\]

Electrical input must include motor/driver losses and all non-drive loads. Build a time-based duty-cycle budget for compute, sensors, communications, idle, movement, safe-stop reserve and shutdown. Battery capacity must be calculated from the permitted voltage window, usable energy, current limits, temperature and ageing—not nominal amp-hours alone.

### 4.4 Stopping distance and stop architecture

A first-order level-floor estimate is:

\[
d_{stop}=v t_{latency}+\frac{v^2}{2a_{brake}}
\]

This estimate is not a safety claim. Measure end-to-end detection-to-stop latency and physical stopping distance under worst-case approved mass, floor, battery state, wheel wear and direction. Include sensor processing, controller, driver response, mechanical coast-down and uncertainty.

The E-stop and motor-inhibit path must be independent of AI inference and network availability. Software stop requests do not substitute for a physical E-stop, hardware motor-disable or power-stage protection. Define and test loss-of-power, stuck-command, processor hang, communication timeout and one-wheel fault cases.

### 4.5 Stability and tip margin

Use the actual support polygon formed by wheel contact patches and the CG projection. For each acceleration, deceleration, turning, slope and payload case, calculate the effective load-transfer moment and remaining support-polygon margin. A simple static CG-inside-polygon check is necessary but not sufficient for dynamic stability.

Do not publish a maximum slope, payload, turning speed or tip angle until the model is reviewed and controlled physical tests confirm the result with a documented margin.

### 4.6 Structural and service checks

The CAD review must include chassis bending/torsion, fastener pull-out, wheel/axle brackets, enclosure impact, battery retention, vibration, fatigue-sensitive joints, cable strain relief, sensor mounting, thermal paths and maintenance access. Record material grade, thickness, process, tolerances and joining method. Unknown material properties or undocumented joints remain HOLD.

## 5. Required engineering outputs

1. Controlled editable CAD assembly with coordinate system, wheel contact locations, component envelopes and CG report.
2. Component-level mass ledger and explicit payload cases.
3. Drive topology trade study with rationale; do not assume four powered wheels or omnidirectional drive.
4. Wheel reaction, torque-speed, traction, current and thermal calculations.
5. Battery/power budget and independent protection architecture.
6. Stopping-distance and stability analysis with worst-case conditions.
7. Structural/fastener review and serviceability assessment.
8. Test procedures, calibrated instruments, raw logs, configuration IDs and SHA-256 evidence manifest.

## 6. Verification matrix

| ID | Test / analysis | Required evidence | Release condition |
|---|---|---|---|
| M-01 | Envelope and interference | CAD report, assembly review | All parts fit; service and sensor coverage reviewed |
| M-02 | Mass and CG | BOM, measured component masses, CAD mass properties | Complete mass within approved limit; CG traceable |
| M-03 | Wheel load | Static model and load test | Every component within reviewed ratings |
| M-04 | Drive sizing | Torque-speed/current/thermal calculation | Continuous and transient duty supported |
| M-05 | Traction and turning | Controlled floor tests | No uncontrolled slip, tip or wheel unloading |
| M-06 | Stop performance | Repeated measured stop tests | Approved stopping limit met across defined cases |
| M-07 | E-stop / motor inhibit | Fault-injection and hardware test records | Independent stop path works under defined faults |
| M-08 | Battery and thermal | Power logs, temperature records, protection tests | No limit exceeded; safe shutdown verified |
| M-09 | Durability / service | Cycle tests, inspection, repair record | No unacceptable loosening, damage or inaccessible service item |

Each result must state PASS, FAIL, HOLD or NOT TESTED, plus conditions, sample count, instrument, calibration, software/firmware revision, raw-data location and reviewer. Simulation and physical results must be reported separately.

## 7. Fail-closed rules

- Do not move if E-stop, motor inhibit, bumper/cliff protection or required controller health is unavailable.
- Do not move if localization, wheel feedback, floor/edge sensing or obstacle evidence is stale, contradictory or outside its validated operating envelope.
- Do not exceed a verified mass, payload, speed, slope, temperature, current or battery limit.
- On unknown load, wheel slip, sensor disagreement, communication loss or unexpected motion: command safe stop, inhibit further motion as designed, record the fault and require supervised recovery.
- AI perception may provide evidence and recommendations; it must never override the deterministic safety path.

## 8. Current implementation status

| Item | Status |
|---|---|
| Locked envelope and mass targets recorded | DOCUMENTED |
| Calculation method and input contract | IMPLEMENTED IN THIS DOCUMENT |
| Exact motor, wheel, gearbox, battery or driver selected | NOT YET VERIFIED |
| Numeric torque, traction, stopping or stability result | NOT YET VERIFIED |
| Payload rating | TBD / NOT VERIFIED |
| Controlled CAD mass properties and CG | NOT YET VERIFIED |
| Hardware E-stop and motor-inhibit integration | NOT YET VERIFIED |
| Bench or physical mobility tests | NOT YET VERIFIED |
| Manufacturing release | NOT AUTHORIZED |

## 9. Executable calculation implementation

The pure-Python standard-library calculator is maintained at `tools/ai_home_mobility_calculator.py`. It validates typed numeric inputs and traceable evidence references before calculating first-order static corner reactions, longitudinal force, wheel/motor torque, angular speed, drive power/current, simplified stopping distance and energy/runtime estimates.

Related controlled inputs:
- `docs/engineering/AI_HOME_MOBILITY_INPUT_TEMPLATE.json` — blank template; null/TBD values must be populated only from evidence.
- `docs/engineering/AI_HOME_COMPONENT_DATASHEET_REGISTER.csv` — exact manufacturer/model, datasheet revision, mass, electrical/mechanical ratings, manufacturing site, origin and ownership evidence.
- `tests/test_ai_home_mobility_calculator.py` — synthetic unit fixtures only; values are explicitly not AI HOME specifications.

Run regression tests from the repository root with:

```bash
python -m unittest discover -s tests -p "test_ai_home_mobility_calculator.py"
```

Run a calculation only after all required fields in the input JSON are populated from controlled sources:

```bash
python tools/ai_home_mobility_calculator.py path/to/reviewed_input.json --output path/to/calculation_report.json
```

The calculator rejects missing/untraceable evidence and invalid numeric inputs. Its output remains an estimate and always retains a HOLD disposition. It does not calculate dynamic load transfer, traction limits, turning scrub, validated braking, structural strength, thermal derating or safety certification. An independent engineering review and physical tests remain mandatory.

**Execution status:** calculator and synthetic regression tests added to the repository. Test execution has NOT YET BEEN VERIFIED; no Actions workflow was triggered.

## 10. Next engineering gate

Populate the input register only from controlled CAD, exact datasheets and measured evidence. Then perform an independent calculation review before any component selection or fabrication release. If any required input remains unknown, retain HOLD and continue with non-hazardous design analysis; do not substitute guessed values.
