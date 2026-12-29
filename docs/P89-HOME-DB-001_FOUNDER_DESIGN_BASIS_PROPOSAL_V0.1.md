# AI HOME — Founder Design-Basis Proposal and Requirements Freeze V0.1

**Document ID:** P89-HOME-DB-001  
**Revision:** 0.1 — GPT engineering proposal; owner approval required  
**Date:** 29 December 2026  
**Applies to:** AI HOME first integrated engineering prototype  
**Status:** PROPOSED DESIGN BASIS — NOT A RELEASED SPECIFICATION

## 1. Purpose and decision rule

This document turns unknown design inputs into explicit proposed requirements so that engineering can proceed consistently. Values marked **PROPOSED** are engineering starting points, not facts, measured capabilities, vendor selections, or owner-approved commitments. Values marked **TBD** must remain open until evidence exists. No proposed value authorises procurement, factory contact, RFQ, or fabrication.

The current envelope target remains 270 W × 320 D × 304 H mm. Complete mass target remains 4–6 kg with a 10 kg ceiling. A 6 kg calculation point is for preliminary sizing only; the actual as-built mass must be measured.

## 2. Proposed operating design domain (ODD)

| Parameter | Proposed baseline | Rationale / closure evidence |
|---|---|---|
| Primary environment | Indoor, private residential spaces | Keep first prototype away from public/industrial use |
| Floor | Dry, hard, level indoor floor only for initial EVT | Each floor finish must be tested; carpet, wet floors and loose rugs excluded until separately qualified |
| Maximum commanded speed | 0.30 m/s | Conservative initial low-speed engineering cap; verify stopping and sensing |
| Maximum commanded acceleration | 0.20 m/s² | Initial low-jerk target; verify traction and stability |
| Maximum continuous floor grade | 5% uphill/downhill | Proposed test boundary, not yet validated |
| Payload | 0 kg approved payload initially | No payload rating until structure, traction, stability and stopping are verified |
| Complete robot mass | 6.0 kg design calculation point; 10 kg absolute target ceiling | 6 kg is not a measured value; mass budget and CoG must be closed |
| Drive architecture | Four-wheel indoor platform; drive topology TBD | Compare differential drive, 4WD and caster layouts against turning scrub, stability and failure-stop behaviour |
| Threshold / step crossing | Not permitted in initial ODD | Do not claim obstacle-climbing ability |
| Stairs / edges | No stair operation; cliff detection and physical barriers required for test | A sensor alone is not a substitute for controlled test restraint |
| Water / wet operation | Prohibited | Indoor prototype is not waterproof |
| Outdoor / public operation | Prohibited | Outside initial ODD |
| Remote/cloud dependence | No cloud dependency for protective stop functions | Local hardware safety path required |
| Face identification | Prohibited | No face ID requirement or implementation |
| Image capture privacy | Camera shutter plus independent hardware capture inhibit required if a camera is installed | Both optical and electrical states must be tested |
| Runtime | TBD | Must be calculated from measured load profile and verified battery test |
| Noise / acoustic limits | TBD | Define after component shortlist and measurement |
| Ambient temperature / humidity | TBD | Set from selected battery, compute and sensor manufacturer limits |

## 3. Proposed motion and stopping requirements

These are prototype engineering targets for test planning only. They do not establish safe performance before instrumented verification.

1. Speed shall be software-limited to 0.30 m/s in the initial indoor ODD, with an independent safety controller capable of commanding the safe state.
2. Acceleration command shall be limited to 0.20 m/s² pending traction and stability verification.
3. The robot shall detect stale motion commands, controller watchdog expiry, loss of required safety sensor health and E-stop activation, and enter a defined hardware safe state.
4. Preliminary stopping target: stop from 0.30 m/s within 1.0 s and 0.15 m on each approved dry floor condition. These are provisional targets, not proven acceptance limits; risk review must confirm them before testing.
5. Stopping test must include command/compute latency, safety controller latency, brake or drive-disable response, battery state, load, floor friction and downhill grade.
6. Motor disable alone is not assumed to stop the robot. The final design must define coast, dynamic braking, mechanical brake or other fail-safe behaviour, including loss of electrical power.
7. No motor/gearbox MPN may be selected until wheel radius, topology, measured mass budget, grade, turning duty, thermal duty and stopping architecture are agreed.

## 4. Mechanical architecture decision to investigate

Compare at least:
- two independently controlled driven wheels plus two passive support wheels;
- four driven wheels with independent or paired control.

Selection criteria: turning scrub on hard floors, wheel unloading, threshold exclusion, stability polygon, controllability with one drive fault, brake/fail-safe state, packaging, noise, serviceability, mass and non-China traceability.

Do not silently lock either architecture. Record the trade study and design review decision before freezing wheel centres and motor mounts.

## 5. Electrical design basis

### 5.1 Required architecture

- Battery pack in mechanically retained, protected compartment.
- Pack fuse located as close to the energy source as practical and rated for DC voltage and interrupt duty.
- Service disconnect accessible without removing hazardous covers.
- Separately protected motor, compute, sensing and auxiliary branches.
- Hardware E-stop / motor inhibit independent of the AI application and cloud.
- Charger interlock preventing drive operation during charging.
- Battery temperature monitoring and BMS fault handling.
- Camera power/capture inhibit designed as a separate privacy safety function.
- No charging unattended during development testing; use a controlled fire-safe test area and battery-appropriate procedure.

### 5.2 Values intentionally not frozen

Battery chemistry, series count, nominal voltage, capacity, continuous/peak current, cell MPN, BMS MPN, charger MPN, fuse, contactor, wire gauge and connector are **TBD**. They depend on actual motor and compute loads, duty cycle, packaging and thermal review. Do not choose a pack voltage based on a guessed motor.

### 5.3 Calculation inputs to collect

For every electrical load: manufacturer, exact MPN, nominal/minimum/maximum voltage, continuous/peak current, startup/stall current, duty factor, thermal limits, connector and wire recommendation. Measure the complete system current profile in bench tests before runtime sizing.

## 6. Sensor and compute requirements

No exact sensor/compute MPN is approved by this document. Each candidate must pass:
- manufacturer identity and exact model/revision verified against official datasheet;
- dimensions, mounting, mass, voltage/current, thermal limits and interface verified;
- required coverage, FOV, range, blind zones, update rate and latency evidenced;
- offline operation for safety-relevant functions;
- diagnostics for stale, missing, saturated or failed sensor data;
- commercial-use licence and firmware/software dependency review;
- COO, actual manufacturing site, ownership/control and sub-tier evidence;
- no China-origin part/material/subassembly/equipment/manufacturing input within the user's exclusion scope.

A sensor family or vendor brand name is not an approved BOM line. Unknown evidence = HOLD.

## 7. Privacy and safety requirements

### 7.1 Camera shutter and capture inhibit

If a camera is present, require a manually operable opaque physical shutter with positive mechanical retention, a position-sensing interlock and an independent hardware camera-power or capture-path inhibit. Broken wire, loss of control power or uncertain state shall default to capture disabled. A software command, UI icon or LED alone is insufficient evidence. Camera optical obstruction and electrical capture inhibition must be tested separately. No face identification.

### 7.2 E-stop and safe state

Require a mechanically latching, reachable E-stop that removes drive-producing capability through a hardware path independent of application software. Reset shall not initiate motion. Define safe behaviour on power loss, controller crash, stale command, sensor fault and communication loss. Exact circuit architecture and components require electrical risk review.

### 7.3 Stability and mobility

Use as-built component masses and locations to calculate CoG, wheel reactions and static support-polygon margins. Assess braking, turning, slope and wheel-unloading cases. Verify with restrained fixtures and instrumented tests before free movement. No operation around people, pets or stairs during initial mobility trials.

## 8. Required owner decisions before detailed design freeze

The following are the only decisions that cannot responsibly be inferred from current repository evidence:
1. Confirm the proposed initial ODD: dry indoor hard floors, no payload, no thresholds, no wet/outdoor/stair operation.
2. Confirm the provisional motion targets: 0.30 m/s maximum, 0.20 m/s² acceleration, 5% grade, and 1.0 s / 0.15 m preliminary stop target.
3. Approve a drive topology after the two-layout trade study; GPT must not claim one is already selected.
4. Confirm whether camera hardware is included in EVT. If included, shutter and hardware capture inhibit are mandatory; if omitted, document the omission and ensure no alternate image-capture path.
5. Set required runtime only after a measured load budget; do not invent battery capacity.

## 9. Gate and evidence policy

| Gate | Evidence | Status |
|---|---|---|
| DB-01 ODD | Owner-approved signed design basis | PROPOSED |
| DB-02 Drive topology | Trade study and approved architecture | HOLD |
| DB-03 CAD master | Editable FCStd, exact component models, clash/mass/CoG report | HOLD |
| DB-04 Drive sizing | Frozen inputs, datasheets, calculations, thermal/traction review | HOLD |
| DB-05 Electrical | Load schedule, schematic, protection coordination, fault/thermal review | HOLD |
| DB-06 MPN and supply chain | Exact manufacturer MPN and signed origin/ownership/sub-tier evidence | HOLD |
| DB-07 Privacy | Built shutter/interlock and fault-injection results | HOLD |
| DB-08 Physical safety | E-stop, stopping, stability and mobility raw test records | HOLD |
| DB-09 Manufacturing package | Released CAD, drawings, BOM, inspection plan and traveller | HOLD |

## 10. Current GPT disposition

GPT can define and maintain the proposed ODD, requirements, calculation methods, architecture trade study, interface definitions, test protocols, evidence register and software/geometry checks. GPT cannot truthfully manufacture vendor-issued COO/ownership declarations, inspect physical hardware, certify a safety circuit, measure braking/stability, or claim an FCStd assembly without a FreeCAD-capable execution environment and real component models.

**This is a design-basis proposal for review. It is not a manufacturing release, procurement approval, RFQ, or authorization to fabricate.**
