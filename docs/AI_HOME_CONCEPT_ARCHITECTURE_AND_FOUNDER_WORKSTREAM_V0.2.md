# PUI89 AI HOME — Product Concept, System Architecture and Founder Workstream v0.2

**Date:** 2026-12-28  
**Status:** CONCEPT BASELINE / ENGINEERING INPUTS OPEN / NOT FOR MANUFACTURE  
**Product:** AI HOME — camera-free privacy-first indoor home safety assistant  
**Configuration:** Four-wheel indoor mobile platform; no face recognition.

## 1. Product concept

AI HOME is a compact, privacy-first, indoor home safety assistant intended to provide local environmental awareness, household hazard-context reporting and supervised mobility. It is not a certified smoke/fire/CO/gas alarm, medical device, security enforcement device or substitute for certified household protections.

### Locked product envelope and mass targets
- Width: 250–280 mm.
- Depth: 300–330 mm.
- Height: 300–350 mm.
- Complete robot target mass: 4–6 kg including battery and all installed hardware.
- Absolute design ceiling: 10 kg complete; not the target.
- Four wheels, indoor operation.
- Payload: TBD after structural, traction, braking and stability analysis and controlled tests.
- No face ID, identity inference or persistent cross-session identity.
- No direct AI control of locks, breakers, valves, appliances or certified safety devices.

### Privacy-first camera-free concept
This v0.2 packaging concept excludes optical cameras. It retains the need for physical sensors and RF interfaces. Candidate modalities include radar/mmWave where the exact model supports the intended stationary-presence or motion task, ToF, ultrasonic, IMU, wheel encoders, bumpers, downward edge sensors, battery telemetry and local wireless communications. This is a proposed camera-free configuration and must be reconciled against the existing product requirements before design freeze. Sensor model, range, FOV, rate, calibration, power, origin and rights remain TBD.

## 2. System architecture

```
Sensors + physical controls + device health
    -> device-specific adapters
    -> timestamp / calibration / range / health validation
    -> canonical observation contract
    -> synchronization and signal quality
    -> per-modality estimates with uncertainty
    -> evidence fusion and local world state
    -> independent safety supervisor / hardwired protections
    -> user alert / explanation / evidence log
    -> human acknowledgement
    -> bounded, non-hazardous supervised action proposal
```

**Safety boundary:** AI perception is advisory. A model must never bypass an emergency stop, cliff/bumper stop, motor inhibit, battery protection or other independent safety control. On stale, missing, contradictory or invalid signals, the affected function must abstain and report UNKNOWN / INSUFFICIENT EVIDENCE.

### Functional blocks
1. Mechanical platform: four-wheel base, guarded moving parts, serviceable enclosure, low centre of gravity.
2. Power: battery pack, BMS, charger, main disconnect, fuse/protection, DC conversion and energy telemetry.
3. Motion: drive modules, wheel encoders, independent motor-disable and safe-stop path; exact topology not selected.
4. Perception: camera-free candidate sensor suite; exact modalities selected only after requirements and datasheet review.
5. RF/connectivity: local-only control/diagnostics as appropriate; antenna keep-outs and RF coexistence must be evaluated. No cloud dependency for essential functions.
6. Compute/control: separate safety-relevant low-level control from high-level AI compute; exact compute platform TBD.
7. Software: sensor drivers, time sync, signal quality, state estimation, evidence fusion, diagnostics, local UI and secure update/recovery.
8. Human interface: physical power, emergency stop, status indication, local service interface and accessible manual recovery.
9. Safety/security/privacy: hazard analysis, threat model, data minimization, local processing, access control and auditable state transitions.

## 3. Packaging CAD v0.2

- Native concept source: `cad/ai_home_v0_2/AI_HOME_CAMERA_FREE_PACKAGING_CONCEPT_V0_2.scad`
- 2D concept views: `cad/ai_home_v0_2/AI_HOME_CAMERA_FREE_PACKAGING_CONCEPT_V0_2.svg`
- Model units: mm.
- External envelope modeled: 260 × 315 × 334 mm (inside current target range).
- Four wheel/motor envelopes, battery envelope, compute envelope, sensor zone, bumper and RF keep-out placeholders are shown.
- These internal dimensions are assumptions for packaging exploration only. They are not selected part dimensions or fit proof.
- No STEP/FCStd release is claimed. Generate a neutral file only after opening and reviewing the source in a supported CAD tool.

## 4. Engineering input closure

| Domain | Current concept | Required before freeze |
|---|---|---|
| Mobility | Four-wheel indoor | Wheel layout, drive topology, motor/gearbox, braking, floor transitions, stopping distance |
| Structure | Low deck and enclosure envelope | Loads, material grade, thickness, joints, fasteners, FEA and physical proof |
| Battery | Lower central packaging zone | Cell provenance, chemistry, capacity, BMS, charger, fuse, containment and thermal analysis |
| Compute | Mid-level placeholder | Exact board, power/thermal budget, OS, lifecycle and non-China origin |
| Sensors | Camera-free candidate suite | Exact sensor MPNs, datasheets, range, FOV, rate, calibration, blind spots and validation |
| RF | Antenna keep-out placeholders | Radio module, antenna pattern, placement, coexistence, emissions and non-China provenance |
| Wiring | Not modelled | Harness drawings, connector ratings, strain relief, fuse sizing and service routing |
| Safety | Independent safety supervisor required | Hazard analysis, safe states, E-stop, motor inhibit, watchdog, cliff/bumper response and fault injection |
| Thermal | Not modelled | Worst-case power, enclosure airflow/conduction and component temperature margins |
| Privacy | Camera-free concept | Verify no optical capture path, mic policy, data retention, access control and threat model |
| Manufacturing | Not released | DFMA, tolerances, materials/process, drawings, inspection and prime-contractor handover |
| Verification | Test intent only | Procedures, acceptance limits, instruments, raw evidence and independent review |

## 5. Initial quantitative checks (design targets only)

- Envelope fit: 260 ≤ 280 mm width; 315 ≤ 330 mm depth; 334 ≤ 350 mm height.
- Minimum target clearances to maximum envelope: 20 mm width, 15 mm depth, 16 mm height.
- Mass feasibility: NOT ASSESSED. No part-level selected mass data exists in this concept.
- Stability, wheel load, torque, braking, runtime, thermal, ingress and structural strength: NOT ASSESSED.
- Payload: TBD; do not allocate or advertise a payload rating.

## 6. BOM selection policy

The BOM is a requirements-led selection register, not a list of approved parts. Every purchased line must have exact manufacturer, MPN, quantity, datasheet, lifecycle, price and quote date, country of origin, manufacturing site, beneficial ownership/control screening, materials, certifications, commercial-use rights, mass and source evidence. Apply ZCOR-6: no China-origin hardware, sensors, components, subassemblies, materials, equipment or manufacturing inputs; no Chinese ownership/control, JVs or strategic/manufacturing partners. Unknown evidence = HOLD. No procurement or supplier outreach is authorized by this document.

## 7. Founder workstream coverage

| Founder responsibility | Assistant execution | Current state |
|---|---|---|
| Product concept / architecture | Concept brief, interfaces, subsystem boundaries, safety/privacy and operating assumptions | DOCUMENTED v0.2; review open |
| CAD 3D / 2D | Parametric OpenSCAD packaging model and SVG concept views | CREATED; CAD application validation pending |
| Engineering specifications | Envelope, mass, interfaces, sensor/RF, safety, power and verification inputs | PARTIAL; values remain open |
| BOM / component selection | Requirements-led BOM register and evidence gates | REGISTER CREATED; no part approved |

## 8. Next engineering gates
- G1: approve camera-free modality set and user/operating scenarios.
- G2: select candidate drive architecture using torque, speed, wheel load, braking and mass calculations.
- G3: exact component catalogue and ZCOR-6 evidence.
- G4: component-level CAD, assembly constraints and full part/instance BOM.
- G5: structural, stability, power, thermal and RF analysis.
- G6: 2D drawings with tolerances, material/process and inspection.
- G7: independent safety review and bench test procedures.
- G8: one accountable prime contractor handoff after source package is mature.

**Release statement:** This is a concept and packaging study. It is not a prototype, manufacturing drawing set, approved BOM, verified engineering design or safety-certified product.
