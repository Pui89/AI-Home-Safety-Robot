# AI HOME — First Prototype Engineering Closure Workpack

**Document ID:** P89-HOME-ENG-CLOSE-001  
**Revision:** 0.1 — engineering development draft  
**Date:** 29 December 2026  
**Scope:** One integrated AI HOME engineering prototype  
**Status:** ENGINEERING DEVELOPMENT / NOT RELEASED FOR MANUFACTURE

> This supplements the existing P89-HOME-RFQ-EVT-001 draft. It does not supersede controlled requirements, authorize procurement, issue an RFQ, approve a factory, or authorize fabrication. All unknown values remain TBD/HOLD.

## 1. Executive disposition

The current controlled target is 270 × 320 × 304 mm and 4–6 kg complete mass (10 kg ceiling). The repository's current STEP is one outer-envelope solid, not a component assembly. The master BOM contains ten subsystem placeholders. Exact motor, wheel, gearbox, battery/BMS/charger, compute and sensor MPNs are not selected or origin-cleared. Physical shutter, E-stop and motor-inhibit implementation is not evidenced.

This workpack advances the design basis, calculations, interfaces, evidence requirements and test plan that can be responsibly completed without inventing components or physical test results. **All eight build-readiness items remain HOLD.**

## 2. Inputs to freeze

| Parameter | Current state | Required closure |
|---|---|---|
| Envelope | 270 W × 320 D × 304 H mm, provisional | Component fit, guards, service access and cable bend radii |
| Complete mass | 4–6 kg target; 10 kg ceiling | Source-backed mass budget for every part |
| Mobility | Four-wheel indoor | Drive topology, wheel size/material, floors and speed |
| Payload | TBD | Calculate and physically validate; do not assume 1 or 2 kg |
| Speed/acceleration/grade | TBD | Owner-approved operating domain |
| Stopping | TBD | Worst-case delay, friction, braking and measured stopping distance |
| Battery | TBD | Chemistry, voltage, capacity, continuous/peak current and runtime |
| Sensors/compute | Candidate families only | Exact MPN, datasheet, interface, fit, power and origin |
| Privacy | No face ID; physical shutter required | Opaque shutter plus independent hardware capture inhibit |
| Supply chain | China-free parts and ownership | Evidence per BOM line, site, sub-tier and beneficial control |

## 3. Native FreeCAD assembly and CAD-to-BOM

### 3.1 Master coordinate system

FreeCAD FCStd is the editable mechanical master; neutral STEP is the exchange file. Units are millimetres. X = width, Y = depth, Z = height. Floor datum Z=0; centreline X=0 and Y=0. Provisional envelope bounds: X −135…+135, Y −160…+160, Z 0…304 mm. This is a keep-in envelope, not a released housing surface.

Define datums A (floor/base), B (longitudinal centre plane) and C (transverse centre plane). Use named parameters for envelope, wheel centres, chassis rails, battery bay, compute bay, sensor windows, shutter travel, E-stop access, service panels and harness routes.

### 3.2 Required assembly tree

| Assembly | Required child parts / interfaces | Evidence |
|---|---|---|
| A00_MASTER | Envelope, datums, keep-in/keep-out zones | Parameter sheet and revision |
| A10_CHASSIS | Base/frame, cross-members, bosses, inserts | Material, process, joints, section properties |
| A20_DRIVE | Four wheel assemblies, motors/gearboxes, couplings, bearings, guards | Vendor geometry, ratings, clearances |
| A30_POWER | Battery enclosure/retention, BMS, fuse, disconnect, charge port, wiring | Pack envelope, protection, thermal and cable design |
| A40_COMPUTE | Compute, safety controller, PCB/carrier, heat spreader | Exact MPN, thermal and connector access |
| A50_SENSORS | Sensor models, windows, mounts and calibration datums | FOV, coverage and interference review |
| A60_PRIVACY | Opaque shutter, guides, spring/actuator, hardwired interlock | Optical obstruction and capture-inhibit proof |
| A70_SAFETY | E-stop, motor-power inhibit, bumper, cliff sensors, guards | Independent circuit and service access |
| A80_ENCLOSURE | Panels, fasteners, ventilation | Material, wall thickness, service |
| A90_HARNESS | Cable assemblies, connectors, clips, strain relief | Wire schedule, bend radius and segregation |

Every part needs unique part number, revision, drawing ID and BOM line ID. Vendor STEP models must be tied to exact MPN and revision. Do not model an invented vendor part as if selected.

### 3.3 Assembly checks and drawing set

Check interference, minimum clearance, wheel sweep, bumper/shutter travel, E-stop access, cable bend radius, connector insertion, battery extraction, service panel removal, sensor coverage/blind zones, thermal airflow, mass properties, centre of gravity, inertia, tolerance stack-up and manufacturing/tool access.

Required 2D drawings: chassis/frame; each custom bracket; wheel/motor mount; battery enclosure and retention; compute/sensor plates; shutter parts; guards; enclosure panels; assembly; harness; exploded service view. Each drawing must state units, projection, scale, material/grade, process, finish, critical/general tolerances, datums, revision, part/BOM IDs, quantity and inspection notes.

**CAD exit criterion:** editable native assembly + exact vendor models + released drawings + clash/clearance report + mass/CoG/inertia report + CAD-to-BOM audit. The FreeCAD runtime and exact component geometry were unavailable in this run, so no FCStd assembly or manufacturing drawing is claimed.

## 4. Motor, wheel, gearbox and stopping calculations

### 4.1 Required inputs

Complete mass and payload; wheel radius/material; driven-wheel count; maximum speed; acceleration; uphill grade; rolling resistance by floor; drivetrain efficiency; duty cycle; turning requirement; threshold height; floor friction; controller latency; brake build-up time; design margin.

### 4.2 First-order screening equations

- Grade force: Fg = m × g × (G/100), where G is grade percent. Small-angle screening approximation only.
- Rolling resistance: Fr = Crr × m × g.
- Acceleration force: Fa = m × a.
- Tractive force: Ft = Fg + Fr + Fa.
- Total wheel torque: Tw = Ft × wheel radius.
- Output torque per driven wheel: Tout = (Tw / driven-wheel count) × design factor / drivetrain efficiency.
- Wheel speed: RPM = v / (2πr) × 60.
- Approximate motor input power: Pin = Ft × v × design factor / efficiency.

This omits turning scrub, wheel unloading, obstacle impact, gearbox transients, thermal derating, battery sag and traction saturation. Do not select a motor from these equations alone.

Ideal constant-deceleration stop screening: deceleration = v / stop time; distance = v × stop time / 2; brake force = mass × deceleration. This excludes sensing/controller delay, brake build-up, slope, friction, slip and safety margin. Real stopping must be measured on approved worst-case surfaces and include all delays.

### 4.3 Candidate motor/gearbox evidence

For each exact candidate capture manufacturer and MPN; voltage; continuous/peak torque; speed-torque curve; stall/continuous current; thermal limits; ratio/efficiency/backlash; shaft and bearing loads; brake behaviour; encoder resolution; mounting drawing; mass; lifecycle; warranty and lead time. Verify against manufacturer datasheets. Confirm torque-speed/duty, thermal steady state, traction, gearbox loads, safe stop on control failure, and complete fit/mass before selection.

A new calculator is included at engineering/ai_home_calculations/ai_home_sizing.py. It requires explicit SI inputs and produces screening estimates only. Its five unit tests passed locally; this validates arithmetic/input rejection, not a selected motor or physical stopping performance.

## 5. Battery, BMS, charger and electrical protection

### 5.1 Architecture to close

Battery pack → pack fuse near source → service disconnect/protected distribution → separately protected motor, compute, sensor and auxiliary branches. E-stop/motor inhibit must have a hardware path independent of AI and cloud. Charging requires a compatible manufacturer-approved charger and a defined charge interlock. Chemistry, voltage and grounding remain TBD.

### 5.2 Required calculations

- Energy: E(Wh) = sum of each load power × duty factor × operating time in hours.
- Capacity screening: Ah ≥ E(Wh) / (nominal voltage × usable depth-of-discharge × system efficiency), then account for ageing, temperature and reserve.
- Continuous current: worst credible simultaneous branch loads at minimum operating voltage.
- Peak current: motor acceleration/stall/transients plus compute/sensor startup, supported by datasheets or measurement.
- Fuse coordination: DC voltage and interrupt ratings, time-current curve, cable ampacity, connector rating, pack fault current and downstream limits.
- Voltage drop: conductor length/resistance/current per branch.
- Thermal: cells, BMS, connectors, fuse, wiring and enclosure at worst credible duty.
- Charger: chemistry-specific algorithm, voltage/current, temperature sensing, termination, reverse protection and connector keying.

Required evidence: exact pack/cell and BMS MPN; pack drawing/site; protection thresholds; current ratings; balancing; temperature sensors; fuse and charger MPN; connector/cable gauge; insulation/creepage/clearance; charge interlock; impact protection; safety data; transport documentation; COO and ownership. Do not use unverified cells or a generic charger. No energisation before signed electrical review.

## 6. Sensor, compute and exact MPN

Candidate families include 2D LiDAR, RGB-D/depth, mmWave radar, PIR, ToF, ultrasonic, bumper, downward cliff, encoders, IMU, hazard-specific modules and local compute. These are capability categories only; this workpack approves no exact MPN.

For each candidate record legal manufacturer, exact MPN and revision, manufacturer datasheet and STEP, manufacturing site and actual COO, ownership/control and relevant sub-tiers, voltage/current/thermal limits, dimensions/mass/mounting, FOV/range/blind zones, update rate/latency/timestamps, calibration/health diagnostics, interface/driver/licence, offline operation, lifecycle, warranty, evidence URL/access date, SHA-256 and reviewer decision.

Choose the minimum sensor set that satisfies a named requirement, covers blind zones, supports timestamp/health handling, works offline for protective functions, fits the power/thermal budget and has verified commercial rights. Brand headquarters or seller location is not COO evidence. Unknown provenance = HOLD.

## 7. China-free origin and ownership

Screen the delivered item and relevant subassemblies, materials and manufacturing inputs—not merely the seller address or brand nationality. Each BOM line requires:
1. Legal manufacturer and beneficial ownership/control evidence, including parent, controlling shareholders and relevant JV/strategic control.
2. Actual manufacturing site and country of origin for the delivered item.
3. Subassembly, critical material and manufacturing-input declarations within the exclusion scope.
4. Supplier/distribution chain, lot/serial traceability and evidence authenticity.
5. Software, firmware, model, cloud and platform dependency provenance where relevant.
6. Change-notification obligations for site, ownership, sub-tier or material changes.

Prefer manufacturer-issued COO/origin declaration tied to exact MPN and site, site address, ownership statement with supporting corporate records, critical sub-tier declarations and lot traceability. Distributor statements alone are insufficient without manufacturer backing. UNKNOWN, NOT PROVIDED, CONFLICTING or UNVERIFIABLE = HOLD. Every substitute must be screened again.

## 8. Physical camera shutter and hardware capture inhibit

A software toggle or LED is not a physical privacy control. Separate optical obstruction from electronic capture inhibition:

- A manually operated opaque, mechanically retained shutter fully covers the camera aperture. Software cannot open it.
- A positive-position switch/interlock senses the shutter's physically closed state.
- The interlock drives camera-power isolation or equivalent hardware capture inhibit. Prove that alternate power/data paths, buffers or secondary cameras cannot continue capture.
- Broken wire, controller power loss or uncertain state defaults to capture disabled.
- Independent visible indicator reports actual hardware state. Software reads back the interlock; a command alone never proves closed.
- Log shutter and hardware state without retaining image content. No face identification or persistent identity.
- Microphone mute is a separate control; camera shutter does not mute audio.

Test optical opacity under backlight; all shutter positions; interlock open/short/disconnect faults; every capture API; power/data isolation with instruments; reboot/brownout/watchdog; alternate sensor paths. Retain raw logs and photos. Acceptance limits must be approved before testing. Status remains NOT IMPLEMENTED / NOT TESTED.

## 9. Physical E-stop, stability and mobility

### 9.1 E-stop and motor inhibit

Use a reachable mechanically latching E-stop in a hardware safety chain appropriate to final voltage/current and risk assessment. Reset must be deliberate and must not cause motion. A separate hardware motor inhibit/watchdog forces the defined safe state on controller failure, stale commands, comms loss or safety-sensor fault. AI/cloud cannot override or re-enable the chain. Define brake behaviour on power loss, manual isolation and safe recovery.

### 9.2 Stability and structure

Use actual component masses and positions. Calculate total mass, CoG, wheel reactions for approved payload positions, static tip margins about each support-polygon edge, dynamic acceleration/braking/turning, wheel unloading, threshold interaction and contact. Review frame, joints, mounts and fasteners for applicable load cases and fatigue. No payload rating until calculations and physical tests agree.

### 9.3 Mobility sequence

1. Unpowered dimensional, fastener, wheel and guard inspection.
2. Bench power-up with wheels lifted; verify current, direction, encoder, thermal and stop paths.
3. Low-speed motion in secured unoccupied area with spotter/barriers.
4. Straight, turn, reverse, start/stop and floor transitions on each approved surface.
5. Instrument stopping distance at defined speed/load/surface/battery state; include worst credible delays/faults.
6. Test bumper, cliff/edge, wheel entrapment, manual isolation and recovery with safe fixtures.
7. Repeat after corrective action and record as-built revision, raw data and deviations.

Never test in an occupied home or use a person/animal as an obstacle. Stair-edge tests require engineered restraint and independent spotter.

## 10. Verification matrix

| ID | Test | Preconditions and record | Status |
|---|---|---|---|
| CAD-01 | Native assembly/envelope | FCStd, STEP, assembly tree, revision | HOLD |
| CAD-02 | Clash/clearance/service access | Vendor models, cable paths, clash report | HOLD |
| CAD-03 | Mass/CoG/inertia | Exact masses/materials and sourced report | HOLD |
| MEC-01 | Structure/joints | Loads, material, boundary conditions, review | HOLD |
| MOB-01 | Motor/gearbox sizing | Frozen operating domain and datasheet cross-check | HOLD |
| MOB-02 | Stopping distance | Approved speed/load/surfaces, raw instrumented trials | HOLD |
| MOB-03 | Stability/tip | As-built mass properties and controlled fixture test | HOLD |
| ELE-01 | Power budget/voltage drop | Exact load list, schematic and calculations | HOLD |
| ELE-02 | Battery/BMS/charger | Exact pack/charger, fault and thermal logs | HOLD |
| SAF-01 | E-stop/motor inhibit | Signed circuit and fault-injection logs | HOLD |
| PRI-01 | Shutter/capture inhibit | Optical/electrical evidence and negative tests | HOLD |
| SNS-01 | Sensor coverage/calibration | Exact MPN, coverage and fault logs | HOLD |
| SCM-01 | Origin/ownership | Signed line-by-line evidence register | HOLD |
| MFG-01 | Build process/inspection | Released drawings/BOM and traveller | HOLD |
| HDO-01 | Handover/recovery | As-built files, manuals, spares, open risks | HOLD |

Each record must include requirement/procedure revision, robot serial/configuration, BOM and software hashes, operator/date, environment, instrument/calibration, setup, raw data, approved acceptance limit, result, deviations, corrective action and retest link.

## 11. Single accountable prime contractor

The prime owns integration across mechanical, electrical, battery, embedded, sensing, sourcing, fabrication, assembly, test and handover, including subcontractors. Deliverables: named technical lead; editable native CAD/schematics/source; exact MPN BOM and origin evidence; signed engineering calculations/reviews; process and inspection plan; assembly traveller; calibrated test procedures/raw data/results/retests; as-built serial/lot records; service, maintenance, recovery, spares and training; IP/licence/confidentiality/warranty/liability/exit terms.

Quote engineering closure separately from fabrication, tooling/NRE, components, assembly, testing and handover. Cost reduction may use standard traceable non-China parts, reduced part count, accessible assembly and avoiding unnecessary production tooling. It must not reduce material grade, protection, safety margin or inspection.

## 12. Gate sequence

- G0 Requirements: owner approves one primary use case, operating domain, surfaces, speed, payload policy, privacy and exclusions.
- G1 Design: native CAD, interfaces, mechanical calculations, mass/CoG, power tree, privacy and risk review.
- G2 Supply chain: every BOM line has verified MPN, manufacturer/site, COO, ownership/control, sub-tier and rights evidence.
- G3 Build readiness: released drawings/BOM, approved materials/parts, manufacturing/inspection plan, E-stop/shutter design, procedures and approved acceptance limits.
- G4 Separate build authorisation: Founder approves exact revision, factory, scope, budget, BOM and restrictions in writing.
- G5 EVT: controlled bench and supervised mobility tests, raw evidence, corrective actions and retests.
- G6 Handover: as-built records, source, manuals, maintenance/recovery, spares and open-risk disposition.

A document, simulation, unit test or quotation alone does not pass a physical gate.

## 13. Work completed and remaining

Completed: assembly tree/datums/drawing checklist; drive and ideal-stop screening equations; input-driven SI calculator; battery/electrical closure calculations; MPN and origin/ownership evidence requirements; shutter and E-stop architecture; physical validation sequence. Five calculator unit tests passed in local Python. This is formula/input validation only.

Not completed: native FreeCAD assembly (FreeCAD runtime and exact vendor models unavailable); production drawings; selected drive components; battery/BMS/charger; sensor/compute MPN; verified COO/ownership; physical shutter/E-stop; stability/mobility tests. These require vendor evidence, competent engineering review, hardware and calibrated instruments.

**Final disposition: engineering work advanced; all eight build-readiness items remain HOLD pending accepted evidence.**
