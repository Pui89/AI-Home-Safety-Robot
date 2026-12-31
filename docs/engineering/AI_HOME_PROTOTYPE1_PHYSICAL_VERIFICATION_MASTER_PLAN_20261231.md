# AI HOME Prototype 1 — Physical Verification Master Plan

**Document ID:** PUI89-AIH-PV-001 | **Revision:** 1.0 | **Date:** 31 December 2026  
**Status:** TEST PLAN ONLY — ALL PHYSICAL TESTS NOT RUN; ENGINEERING HOLD; NOT FOR MANUFACTURE  
**Applies to:** AI HOME / AIH-X1-001 / Prototype 1

## 1. Purpose and evidence boundary

This controlled matrix converts remaining physical-verification gaps into testable records. It complements the 95-function register, eight-work-package Fast Track baseline, preliminary hazard analysis, vibration pipeline, per-camera privacy interface, power architecture and mechanical clearance protocol.

A test plan is not a test result. Synthetic signals, unit tests, state models, reference CAD, datasheets and simulations cannot be promoted to physical PASS. Every physical test below starts as NOT RUN or HOLD. Do not change status without raw evidence and independent review.

No unapproved sensor, camera count, battery chemistry/topology, motor/gearbox, brake, rating, IP class, vibration threshold, speed, stopping distance, load or duty cycle is assumed. Numeric acceptance criteria must be derived from approved requirements, exact MPN datasheets, the intended-use envelope and competent engineering review before test execution.

## 2. Global prerequisites

Before any powered or moving test:
1. Founder-approved test authorization, risk assessment, test area, competent operator and emergency response plan.
2. Frozen test article ID and hardware/firmware/CAD revisions; exact MPN/lot and verified ZCOR-6 provenance for every installed component.
3. Approved schematic, wiring, mechanical drawings, guards, operating envelope, load cases and test-specific procedure.
4. Calibrated instruments with make/model/serial, calibration certificate, due date, range, resolution and uncertainty.
5. Independent emergency stop and energy-isolation method verified before the test; guarded/restraint fixture where applicable.
6. Raw data capture, synchronized timestamps, evidence hashes, deviations, corrective actions and independent reviewer.
7. Never use a person or animal as an obstacle or test subject. Use controlled surrogates and protected fixtures.

**Battery restriction:** No improvised cell/pack short-circuit, overcharge, crush, puncture, thermal abuse, propagation or destructive test. These require an appropriately qualified laboratory and approved procedure. This document authorizes no battery purchase, assembly, charging, energising or physical EVT.

**Electrical/motion restriction:** Do not energise an unreviewed circuit, bypass E-stop/interlocks, run exposed drivetrain parts, intentionally jam a live drive, or test near an unprotected stair edge.

## 3. Required evidence record

Each test record must contain Test ID; linked MFR/hazard/safety-function IDs; procedure and acceptance revision; device serial; hardware/firmware/CAD revision; exact manufacturer/MPN/lot; COO, actual manufacturing site, ownership/control and sub-tier evidence; operator/reviewer/date/location/environment; instrument identity and calibration; setup; raw data; processing script/version; plots; uncertainty; SHA-256 hashes; expected and actual result; deviations/CAPA; PASS/FAIL/NOT RUN; and retest linkage.

**PASS — PHYSICAL** requires approved criteria, all required raw evidence, calibrated instrumentation and reviewer sign-off. Missing any mandatory item means NOT VERIFIED / HOLD. A failed criterion remains FAIL until corrective action and successful retest. Do not relabel FAIL as HOLD to hide it.

## 4. Master physical test matrix

| Test ID | Domain | Test | Setup / evidence required | Acceptance basis | Initial status |
|---|---|---|---|---|---|
| PV-VIB-001 | Vibration | Sensor MPN, range, bandwidth, noise, axes and provenance | Exact sensor, official datasheet, lot and ZCOR-6 evidence | All requirements trace to approved datasheet and verified Non-China provenance | HOLD |
| PV-VIB-002 | Vibration | Calibration and traceability | Calibrated reference shaker/table or accredited calibration method; multi-axis fixture; raw input/output | Error, uncertainty, linearity and repeatability meet approved sensor requirements | NOT RUN |
| PV-VIB-003 | Vibration | Mounted sensor orientation, resonance and noise floor | Final mount, calibrated reference, controlled excitation and mounting record | Mount transfer function and noise floor within approved limits | NOT RUN |
| PV-VIB-004 | Vibration | Motor/gearbox vibration under unloaded and rated loads | Guarded dynamometer, tachometer, torque/current/temperature instruments and accelerometer | Vibration, speed, load, temperature and repeatability within approved envelope | NOT RUN |
| PV-VIB-005 | Vibration | Wheel/bearing/fastener/chassis vibration under representative load | Final drivetrain, protected roller/floor fixture, load cell and reference accelerometer | No unacceptable looseness, resonance, wear or out-of-limit vibration | NOT RUN |
| PV-VIB-006 | Vibration | Environmental vibration at defined room/door/window/equipment points | Separate fixed-node sensor and calibrated reference | Coverage, sensitivity, false alarm and missed-event limits validated per location | NOT RUN |
| PV-MOB-001 | Mobility | Motor/gearbox torque-speed-current and thermal performance | Guarded dynamometer and calibrated torque/speed/current/temperature instruments | Approved duty cycle, load, speed and thermal envelope met | NOT RUN |
| PV-MOB-002 | Mobility | Wheel, bearing, axle and fastener load endurance | Representative load fixture and inspection records | No fracture, loosening, excessive runout or out-of-limit wear | NOT RUN |
| PV-MOB-003 | Mobility | Traction, thresholds, cable crossing and controlled turns | Protected indoor course, approved payload, motion tracking and current logs | Stable controllable motion within declared operating domain | NOT RUN |
| PV-SAF-001 | Safety | Physical E-stop latching and response | Reviewed safety circuit, guarded fixture and independent stop measurements | Hazardous drive energy inhibited; measured stop/hold meets risk-derived criteria | NOT RUN |
| PV-SAF-002 | Safety | Motor power isolation and residual-energy behaviour | Reviewed isolation circuit and calibrated electrical measurement | Independent isolation works in normal/single-fault/reset cases; residual hazards controlled | NOT RUN |
| PV-SAF-003 | Safety | Brake stopping and holding under load/slope | Approved brake/drive, controlled slope/load fixture and distance/time measurement | Stop and holding performance meets risk-derived criteria | NOT RUN |
| PV-SAF-004 | Safety | Restart prevention after E-stop, brownout, watchdog and fault | Controlled power-cycle/fault-injection rig and timestamped drive-output logs | No unexpected restart/motion; local reset is separate from start | NOT RUN |
| PV-SAF-005 | Safety | Cliff/edge detection and stopping margin | Protected drop-off surrogate, catch barrier, varied approach and sensor fault injection | Coverage and stopping margin meet frozen operating-domain matrix | NOT RUN |
| PV-SAF-006 | Safety | Obstacle detection/avoidance and protective stop | Surrogate obstacles across size/material/reflectivity/lighting/approach | Detection/stop criteria met; uncertainty produces safe stop | NOT RUN |
| PV-SAF-007 | Safety | Bumper, tilt, wheel slip/jam and unexpected-motion response | Guarded fixture and non-destructive controlled fault injection | Faults detected and safe state reached without hazardous restart | NOT RUN |
| PV-SAF-008 | Safety | Watchdog and stale/disconnected/conflicting safety inputs | Independent watchdog and signal-fault fixture | Invalidity/disagreement causes defined hardware safe state | NOT RUN |
| PV-PRIV-001 | Privacy | Opaque manual shutter for every installed camera | Final assembly, optical target and per-camera IDs | No usable optical path when closed; every image-capable camera accounted for | NOT RUN |
| PV-PRIV-002 | Privacy | Independent hardware capture inhibit per camera | Reviewed schematic, capture interface measurement and channel fault injection | Capture blocked despite software request; independent hardware barrier | NOT RUN |
| PV-PRIV-003 | Privacy | Open/short/disconnect, reboot, brownout and remote-override attempts | Safe camera test pattern, bus/data-path instrumentation | Fail-closed; no frames enter buffers, inference, storage, network or remote view while inhibited | NOT RUN |
| PV-PRIV-004 | Privacy | Per-camera channel independence and shutter durability | Exercise each channel separately; cycle/force/wear fixture | No channel masks/authorizes another; approved cycle/wear criteria met | NOT RUN |
| PV-PWR-001 | Power | Schematic, fuse/protection coordination and wiring review | Released schematic, exact datasheets, conductor/connector schedule | Ratings and protection coordination approved before energising | HOLD |
| PV-PWR-002 | Power | Cell/pack/BMS identity, provenance and documentation | Exact MPN/lot, certificates, COO/site/ownership/sub-tier records | Battery classification and required safety evidence accepted by competent reviewer | HOLD |
| PV-PWR-003 | Power | BMS voltage, balancing, over/under-voltage, overcurrent and temperature | Qualified battery lab, approved pack and calibrated channels | Protection thresholds/timing meet exact cell limits and safety analysis | NOT RUN |
| PV-PWR-004 | Power | Charger/dock polarity, contact, insertion and charge interlocks | Reviewed isolated fixture, approved charger/BMS and fault injection | Charging denied for invalid polarity/contact/temp/dock/interlock | NOT RUN |
| PV-PWR-005 | Power | Battery, motor driver, compute and enclosure thermal performance | Instrumented worst-case duty cycle and calibrated thermal instruments | All temperatures/gradients within exact manufacturer limits and reviewed margins | NOT RUN |
| PV-PWR-006 | Power | Runtime, brownout, low-battery reserve and safe shutdown | Approved pack, calibrated power analyser and representative duty cycle | Runtime/reserve requirements met without unsafe brownout or motion | NOT RUN |
| PV-MECH-001 | Mechanical | Native assembly fit, tolerances and dynamic swept-volume clearance | Released native FreeCAD assembly, actual part geometry and tolerance stack | No collision; residual clearance meets approved tolerance/deflection/wear budget | HOLD |
| PV-MECH-002 | Mechanical | Structural strength, stability, mass and CoG | Approved load cases, verified material properties, FEA review and controlled fixture | Approved load/stability criteria met with reviewed safety factors | HOLD |
| PV-MECH-003 | Mechanical | Guards, pinch points, service access and fastener retention | Final guards, access probes, service walkthrough and inspection | No unacceptable access/pinch hazard; service/retention criteria met | NOT RUN |
| PV-ENV-001 | Environment | Water ingress, dust exposure and condensation | Frozen ingress/IP target and qualified chamber/fixture | Declared rating met; no hazardous ingress or loss of safety function | HOLD |
| PV-EMC-001 | EMC | ESD immunity | Qualified EMC laboratory and calibrated IEC test equipment | Product-specific performance criteria and applicable levels met | HOLD |
| PV-EMC-002 | EMC | Radiated RF immunity | Qualified EMC lab, representative operating modes/cable layout | No unsafe motion, privacy failure or unacceptable degradation | HOLD |
| PV-EMC-003 | EMC | EFT/burst, surge and conducted RF as applicable | Qualified EMC lab; applicability based on final ports and wiring | Applicable method-specific criteria met; no hazardous failure | HOLD |
| PV-EMC-004 | EMC | Emissions and coexistence | Qualified EMC laboratory and final configuration | Applicable emissions and coexistence requirements met | HOLD |
| PV-DUR-001 | Durability | Duty-cycle endurance, wheel/bearing wear, fastener retention and cable flex | Representative final build, safe fixture and inspection intervals | Approved lifecycle profile met without unsafe degradation | NOT RUN |
| PV-DUR-002 | Durability | Drop/impact/transport and service-cycle robustness where applicable | Frozen handling profile, protected fixture and post-test inspection | No hazardous damage; approved performance criteria retained | NOT RUN |

## 5. Standards and test-method applicability

- ISO 12100: machinery risk assessment/risk reduction framework.
- ISO 13482: candidate personal-care robot standard; product classification and scope must be confirmed.
- ISO 13850 / ISO 13849-1 / IEC 60204-1: candidate E-stop, safety-related control and machinery electrical standards; applicability and required performance levels need competent review.
- IEC 62133-2: candidate portable sealed secondary lithium battery safety standard; includes mechanical vibration/shock test provisions. Confirm product/battery classification.
- IEC 62619: candidate industrial lithium battery safety standard; not assumed interchangeable with IEC 62133-2.
- IEC 61000-4-2 / -4-3 / -4-4 / -4-5 / -4-6: distinct EMC immunity methods (ESD, radiated RF, EFT/burst, surge, conducted RF). Select applicable tests/levels after final ports, environment and markets are classified.

Official public scope references:
- IEC 62133-2: https://webstore.iec.ch/en/publication/70017
- IEC 61000-4-2: https://webstore.iec.ch/en/publication/68954
- IEC 61000-4-3: https://webstore.iec.ch/en/publication/59849
- IEC 61000-4-4: https://webstore.iec.ch/en/publication/4222

IEC 62133-2:2017 + AMD1:2021 is the official IEC portable sealed secondary lithium-cell/battery safety publication referenced here. IEC 62137 is a different series concerning electronics assembly and solder-joint test methods, not the battery-safety standard intended by this plan. Applicability remains conditional on final battery and product classification. These public pages are scope references, not full standards or a compliance opinion. Do not purchase standards or engage paid labs during Zero-Cost preparation without separate Founder authorization.

## 6. Initial execution result

- Physical test cases registered: 37.
- Physical tests run on a real AI HOME prototype: **0**.
- Physical PASS: **0**.
- Physical FAIL: **0** (no physical test executed; this is not a passing result).
- Affected tests remain NOT RUN / HOLD until design inputs, exact MPN/provenance, qualified fixtures/labs and approved numeric acceptance criteria exist.
- No function is removed or deferred by this plan. All 95 requirements and eight Fast Track work packages remain in force.

**Decision: PHYSICAL VERIFICATION NOT RUN / ENGINEERING HOLD / EVT CLOSED / NOT FOR MANUFACTURE.**
