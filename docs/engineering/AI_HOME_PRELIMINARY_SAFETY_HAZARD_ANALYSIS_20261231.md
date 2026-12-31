# AI HOME Prototype 1 — Preliminary Safety Hazard Analysis

**Document ID:** PUI89-AIH-SAF-HAZ-001  
**Revision:** 1.0 — 31 December 2026  
**Status:** PRELIMINARY HAZARD IDENTIFICATION — RISK RATINGS / PLr NOT APPROVED

## 1. Boundary

This is a structured hazard-identification baseline using an ISO 12100-style method. It is not a completed risk assessment, PLr determination, certification or authorization to build. Severity, exposure, avoidability, risk reduction and required Performance Level (PLr) must be determined by a competent safety engineer against frozen intended use, exact hardware, operating domain and target markets. No numerical risk score or PLr is invented.

## 2. Architecture rules

- Safety functions must not depend on AI, application, voice, network, cloud or remote services.
- The software state model is an analysis aid only; it cannot operate an E-stop, brake, drive inhibit or physical output.
- Define each complete safety function as input → safety logic → final output → diagnostic feedback.
- Loss, disagreement, staleness, invalidity or disconnection of safety input must cause the hazard-specific safe state.
- Reset is local and deliberate; reset is separate from start and must never initiate motion.
- Removing drive torque without controlling residual motion can itself create a hazard; brake/hold behaviour must be assessed.
- Trace every hazard to safety requirement, exact component, circuit, revision, test procedure, raw evidence and reviewer.

## 3. Preliminary hazard register

Risk ratings and PLr remain TBD pending competent assessment. Proposed controls below are design requirements, not implementation evidence.

| ID | Hazardous event | Potential harm | Required risk-reduction design | Verification required | Status |
|---|---|---|---|---|---|
| H-001 | Robot contacts person/pet | Impact, trapping | Bounded speed/domain, independent protective stop | Detection coverage and measured stopping distance/time | OPEN |
| H-002 | E-stop does not remove/inhibit drive energy | Continued motion | Physical latching E-stop, feedback monitoring, defined brake/energy state | Circuit review, fault injection and measured stop | OPEN |
| H-003 | Restart after E-stop, brownout or reset | Unexpected motion | Fault latch, deliberate local reset, separate start | Power-cycle and restart-sequence tests | OPEN |
| H-004 | Cliff/edge sensor misses a drop | Fall, impact | Independent edge sensing and validated stopping margin | Edge matrix, sensor fault and approach tests | OPEN |
| H-005 | Tip-over on ramp, threshold or cable | Impact, battery damage | Stability envelope, tilt response and safe stop | Stability analysis and controlled physical test | OPEN |
| H-006 | Bumper stuck/disconnected/masked | Continued pushing | Fail-closed contact channel and diagnostics | Stuck-on/off, open/short and response tests | OPEN |
| H-007 | Wheel slip/jam/cable entanglement | Heat, damage, trapping | Motion/current plausibility, guards, bounded drive and stop | Controlled jam/slip/entanglement tests | OPEN |
| H-008 | Watchdog heartbeat lost / controller hangs | Uncontrolled drive | Independent watchdog and hardware-default inhibit | Task stall, clock loss and output fault tests | OPEN |
| H-009 | Brake feedback disagrees with command | Roll-away | Independent feedback and holding verification | Load/slope holding and brake-fault tests | OPEN |
| H-010 | Safety sensor stale/invalid/disagrees | Missed hazard | Timestamp/quality checks; disagreement to safe state | Stale, frozen, biased and conflicting-data tests | OPEN |
| H-011 | Drive/wiring short or overload | Fire, burns | Coordinated fuse, conductors, connectors and isolation | Fault-current and protection-coordination review | OPEN |
| H-012 | Cell/pack overcharge, imbalance or internal fault | Fire, burns | Qualified cells/pack, BMS and independent protection | Exact pack evidence and qualified battery tests | OPEN |
| H-013 | Dock polarity/contact/interlock fault | Arcing, heat, fire | Protected charge path and interlocks | Reverse polarity, bounce, contamination and short tests | OPEN |
| H-014 | Liquid ingress / condensation | Short, loss of safety function | Segregated zones, drainage, seals and safe response | Ingress/condensation and electrical tests | OPEN |
| H-015 | Camera captures while privacy expected | Privacy violation | Per-camera opaque manual shutter and independent hardware inhibit | Optical occlusion, inhibit and frame-path tests | OPEN |
| H-016 | Service/recovery exposes moving/electrical parts | Pinch, shock, strain | Service-safe state, guards, isolation and lift points | Service walkthrough and access review | OPEN |
| H-017 | Battery/motor/compute overheating | Burns, fire, degradation | Thermal budget, sensors and independent cutoff | Instrumented worst-case thermal test | OPEN |
| H-018 | EMC upset corrupts safety sensing/control | Unexpected motion | EMC-aware design, diagnostics and safe response | Immunity/emissions and fault tests | OPEN |
| H-019 | Child/pet reaches wheels/connectors | Pinch, shock | Guarding, access control and low-energy design | Probe/accessibility and misuse assessment | OPEN |
| H-020 | Localization confidence lost during motion | Collision/fall | Independent confidence monitor and protective stop | Dropout, drift and recovery tests | OPEN |

## 4. Safety function register

| Function | Trigger | Required response | Reset rule | Evidence |
|---|---|---|---|---|
| SF-01 E-stop | Physical actuator | Inhibit hazardous drive energy and achieve defined stop/hold | Local reset, separate start | Circuit, PLr review, fault tests, measured stop |
| SF-02 Drive interlock | E-stop, guard, watchdog or safety fault | Default inhibit | Safe preconditions and local reset | Complete input/logic/output validation |
| SF-03 Cliff protection | Edge detection or invalid state | Stop before boundary | Supervised recovery | Coverage and stopping-margin tests |
| SF-04 Tip-over | Tilt/stability envelope exceeded | Stop and prevent unsafe restart | Inspection/reset as risk analysis requires | Calibrated tilt and stability tests |
| SF-05 Bumper | Contact or sensor fault | Stop/hold | Deliberate recovery | Contact and fault-injection tests |
| SF-06 Slip/jam | Motion/current mismatch | Stop drive and latch as required | Clear obstruction and inspect | Controlled jam/slip and thermal tests |
| SF-07 Watchdog | Heartbeat timeout | Independent hardware drive inhibit | Controlled restart after diagnostics | Timing and output measurements |
| SF-08 Battery/thermal | Cell/current/voltage/temp fault | Independent protection/isolation | Qualified recovery process | Exact parts and physical fault tests |

## 5. Closure actions

1. Freeze intended purpose, users, environment, speed/load/gradient and foreseeable misuse.
2. Complete competent ISO 12100 risk assessment for every hazard.
3. Determine PLr separately for every safety function.
4. Select architecture only after PLr, exact component data, fault assumptions and common-cause analysis.
5. Release E-stop, drive isolation, brake/hold and restart circuit/interface drawings.
6. Validate sensor coverage and failure response in the defined operating domain.
7. Derive measurable acceptance limits from risk analysis and datasheets.
8. Obtain independent competent review before powered EVT.

**Decision:** All 20 hazards and eight safety functions remain OPEN. No PLr or safety circuit is approved. Software fault-injection is not physical safety validation. EVT CLOSED / ENGINEERING HOLD / NOT FOR MANUFACTURE.
