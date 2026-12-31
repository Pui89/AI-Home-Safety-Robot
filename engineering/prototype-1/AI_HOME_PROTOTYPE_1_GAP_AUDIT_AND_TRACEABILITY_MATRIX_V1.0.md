# AI HOME Prototype 1 — System Gap Audit & Function-to-System Traceability Matrix

**Document ID:** AIH-P1-GAP-TRACE-001  
**Revision:** 1.0 — 31 December 2026  
**Baseline:** Function Register Rev 1.2, MFR-001–MFR-095  
**Status:** WORKING ENGINEERING AUDIT — NOT FOUNDER-FROZEN; NOT A DESIGN FREEZE OR MANUFACTURING RELEASE

## 1. Purpose and audit method

This audit compares the 95-row function register with the product requirements, hardware specification, system architecture, safety/cybersecurity requirements, sensor integration, power/five-sense baseline, offline plan, verification plan, threat model, CAD/factory gap-closure documents and existing tests.

The audit found that several safety and integrity requirements existed in other documents but were not independently represented as functions in the register. Twenty additional function rows (MFR-076–MFR-095) have therefore been added. They are distinct control/verification requirements, not claims that new hardware exists.

This is a repository-level requirements gap audit. It cannot prove completeness against every applicable product-safety standard, market regulation, final circuit, exact sensor, or physical hazard. A qualified safety/EMC review remains necessary after architecture and intended markets are frozen.

## 2. Newly registered gaps (20)

| New ID | Gap now explicitly represented | Why it must be separate | Current evidence boundary |
|---|---|---|---|
| MFR-076 | Fail-safe braking and holding | Exact brake/drive topology, floor gradient, load and stopping tests; no brake type assumed. | PLANNED only; design and tests open |
| MFR-077 | Safety-gated power-up and restart | Independent safety controller and hardware interlocks; startup self-check alone is not proof of safety. | PLANNED only; design and tests open |
| MFR-078 | Localisation-confidence motion inhibit | Depends on localisation sensors and independent stop path; no unsupervised navigation claim. | PLANNED only; design and tests open |
| MFR-079 | Independent safety-command arbitration | Deterministic safety path and hardware drive inhibit; no model-direct actuator authority. | PLANNED only; design and tests open |
| MFR-080 | Battery short-circuit and overcurrent protection supervision | Independent fuse/BMS/protection design; exact trip limits from approved cells and circuit analysis. | PLANNED only; design and tests open |
| MFR-081 | Cell imbalance and voltage-limit supervision | Exact cell chemistry, series configuration, BMS and cell datasheets required; no chemistry assumed. | PLANNED only; design and tests open |
| MFR-082 | Battery thermal fault isolation | Qualified pack/BMS hardware and thermal hazard analysis; AI inference is not the protection layer. | PLANNED only; design and tests open |
| MFR-083 | Internal liquid-ingress detection and response | Distinct from room leak sensing; requires enclosure zones, sensor placement and electrical isolation design. | PLANNED only; design and tests open |
| MFR-084 | Internal condensation-risk monitoring | Requires internal RH/temperature placement and environmental chamber validation; no IP rating implied. | PLANNED only; design and tests open |
| MFR-085 | Charging polarity and contact-fault protection | Independent electrical protection and fault injection; exact charger/dock topology remains TBD. | PLANNED only; design and tests open |
| MFR-086 | Dock approach obstruction and alignment recovery | Depends on dock geometry, navigation confidence, contact sensing and bounded retry rules. | PLANNED only; design and tests open |
| MFR-087 | Wheel and drivetrain pinch-point guarding | Mechanical hazard analysis, CAD access review and physical probe/inspection tests; not software-only. | PLANNED only; design and tests open |
| MFR-088 | Unexpected-motion detection | Requires independent motion feedback and verified power isolation; thresholds from measured tests. | PLANNED only; design and tests open |
| MFR-089 | Calibration drift and due-status supervision | Reference instruments, sensor-specific drift limits and calibration records required. | PLANNED only; design and tests open |
| MFR-090 | Cross-sensor disagreement detection | Only valid for genuinely independent/compatible channels; correlation and false agreement risks must be assessed. | PLANNED only; design and tests open |
| MFR-091 | Local storage integrity and capacity supervision | Storage endurance, filesystem behaviour, retention and recovery tests required. | PLANNED only; design and tests open |
| MFR-092 | Secure boot and firmware integrity verification | Hardware root-of-trust capability and update chain must be evidenced; no feature claim until selected platform supports it. | PLANNED only; design and tests open |
| MFR-093 | Authenticated local access and session revocation | Local-first identity/access architecture; cloud account or paid service is not assumed. | PLANNED only; design and tests open |
| MFR-094 | Notification queue and delivery-state reporting | Optional remote companion only; no cloud dependency for core safety or local operation. | PLANNED only; design and tests open |
| MFR-095 | EMC and electrical-noise health resilience | Requires EMC design review and applicable immunity/emissions testing; not a claim of certification. | PLANNED only; design and tests open |

## 3. Function-to-system traceability matrix

Every function must ultimately link to a controlled requirement, exact system interface, approved BOM line/MPN, CAD/electrical/software revision, numeric acceptance criterion, test procedure, raw evidence and reviewer. The matrix below identifies the primary subsystem and evidence route; it does **not** mean those interfaces or parts are already selected.

| Function ID | Function | Primary system/interface | Required BOM group (all exact MPNs TBD) | Minimum verification route | Status |
|---|---|---|---|---|---|
| MFR-001 | Indoor supervised mobility | Mobility / drive / docking / protective stop | Drive, wheel, brake, dock, safety controller | Static review + simulation + supervised physical tests | TBD / HOLD |
| MFR-002 | Differential/selected drive control | Mobility / drive / docking / protective stop | Drive, wheel, brake, dock, safety controller | Static review + simulation + supervised physical tests | TBD / HOLD |
| MFR-003 | Obstacle detection | Mobility / drive / docking / protective stop | Drive, wheel, brake, dock, safety controller | Static review + simulation + supervised physical tests | TBD / HOLD |
| MFR-004 | Obstacle avoidance | Mobility / drive / docking / protective stop | Drive, wheel, brake, dock, safety controller | Static review + simulation + supervised physical tests | TBD / HOLD |
| MFR-005 | Protective stop on obstacle uncertainty | Mobility / drive / docking / protective stop | Drive, wheel, brake, dock, safety controller | Static review + simulation + supervised physical tests | TBD / HOLD |
| MFR-006 | Physical emergency stop | Mobility / drive / docking / protective stop | Drive, wheel, brake, dock, safety controller | Static review + simulation + supervised physical tests | TBD / HOLD |
| MFR-007 | Motor disable / restart interlock | Mobility / drive / docking / protective stop | Drive, wheel, brake, dock, safety controller | Static review + simulation + supervised physical tests | TBD / HOLD |
| MFR-008 | Localisation / position awareness | Mobility / drive / docking / protective stop | Drive, wheel, brake, dock, safety controller | Static review + simulation + supervised physical tests | TBD / HOLD |
| MFR-009 | Dock approach and alignment | Mobility / drive / docking / protective stop | Drive, wheel, brake, dock, safety controller | Static review + simulation + supervised physical tests | TBD / HOLD |
| MFR-010 | Automatic charging initiation | Mobility / drive / docking / protective stop | Drive, wheel, brake, dock, safety controller | Static review + simulation + supervised physical tests | TBD / HOLD |
| MFR-011 | Charging completion and charge-state reporting | Mobility / drive / docking / protective stop | Drive, wheel, brake, dock, safety controller | Static review + simulation + supervised physical tests | TBD / HOLD |
| MFR-012 | Safe low-battery behaviour | Mobility / drive / docking / protective stop | Drive, wheel, brake, dock, safety controller | Static review + simulation + supervised physical tests | TBD / HOLD |
| MFR-013 | Temperature measurement | Environmental sensing | Environmental sensor, sensor mount, harness | Contract tests + calibration + controlled bench tests | TBD / HOLD |
| MFR-014 | Relative-humidity measurement | Environmental sensing | Environmental sensor, sensor mount, harness | Contract tests + calibration + controlled bench tests | TBD / HOLD |
| MFR-015 | Water-leak / water-presence detection | Environmental sensing | Environmental sensor, sensor mount, harness | Contract tests + calibration + controlled bench tests | TBD / HOLD |
| MFR-016 | Moisture trend monitoring | Environmental sensing | Environmental sensor, sensor mount, harness | Contract tests + calibration + controlled bench tests | TBD / HOLD |
| MFR-017 | Abnormal temperature trend alert | Environmental sensing | Environmental sensor, sensor mount, harness | Contract tests + calibration + controlled bench tests | TBD / HOLD |
| MFR-018 | Environmental change detection | Environmental sensing | Environmental sensor, sensor mount, harness | Contract tests + calibration + controlled bench tests | TBD / HOLD |
| MFR-019 | Ambient light measurement | Environmental sensing | Environmental sensor, sensor mount, harness | Contract tests + calibration + controlled bench tests | TBD / HOLD |
| MFR-020 | Sound-level/event awareness | Environmental sensing | Environmental sensor, sensor mount, harness | Contract tests + calibration + controlled bench tests | TBD / HOLD |
| MFR-021 | Odour / air-quality proxy sensing | Environmental sensing | Environmental sensor, sensor mount, harness | Contract tests + calibration + controlled bench tests | TBD / HOLD |
| MFR-022 | Visual scene/context analysis | Vision/audio privacy and capture control | Each camera + dedicated shutter + independent capture inhibit; microphone control | Data-flow tests + per-device physical inspection/fault injection | TBD / HOLD |
| MFR-023 | Camera physical privacy shutter — one per camera | Vision/audio privacy and capture control | Each camera + dedicated shutter + independent capture inhibit; microphone control | Data-flow tests + per-device physical inspection/fault injection | TBD / HOLD |
| MFR-024 | Per-camera hardware capture inhibit | Vision/audio privacy and capture control | Each camera + dedicated shutter + independent capture inhibit; microphone control | Data-flow tests + per-device physical inspection/fault injection | TBD / HOLD |
| MFR-025 | Camera shutter fault / unknown-state handling | Vision/audio privacy and capture control | Each camera + dedicated shutter + independent capture inhibit; microphone control | Data-flow tests + per-device physical inspection/fault injection | TBD / HOLD |
| MFR-026 | No face recognition / resident identification | Vision/audio privacy and capture control | Each camera + dedicated shutter + independent capture inhibit; microphone control | Data-flow tests + per-device physical inspection/fault injection | TBD / HOLD |
| MFR-027 | Microphone privacy control | Vision/audio privacy and capture control | Each camera + dedicated shutter + independent capture inhibit; microphone control | Data-flow tests + per-device physical inspection/fault injection | TBD / HOLD |
| MFR-028 | No persistent indoor image/video by default | Vision/audio privacy and capture control | Each camera + dedicated shutter + independent capture inhibit; microphone control | Data-flow tests + per-device physical inspection/fault injection | TBD / HOLD |
| MFR-029 | Sensor health monitoring | Data, event, software, offline, security and service | Compute, MCU, storage, UI, network/security interfaces | Unit/contract/security tests + offline integration | TBD / HOLD |
| MFR-030 | Observation provenance | Data, event, software, offline, security and service | Compute, MCU, storage, UI, network/security interfaces | Unit/contract/security tests + offline integration | TBD / HOLD |
| MFR-031 | Uncertainty-aware event assessment | Data, event, software, offline, security and service | Compute, MCU, storage, UI, network/security interfaces | Unit/contract/security tests + offline integration | TBD / HOLD |
| MFR-032 | Event severity and prioritisation | Data, event, software, offline, security and service | Compute, MCU, storage, UI, network/security interfaces | Unit/contract/security tests + offline integration | TBD / HOLD |
| MFR-033 | Evidence-linked explanations | Data, event, software, offline, security and service | Compute, MCU, storage, UI, network/security interfaces | Unit/contract/security tests + offline integration | TBD / HOLD |
| MFR-034 | Human-reviewed recommendations | Data, event, software, offline, security and service | Compute, MCU, storage, UI, network/security interfaces | Unit/contract/security tests + offline integration | TBD / HOLD |
| MFR-035 | Local event history | Data, event, software, offline, security and service | Compute, MCU, storage, UI, network/security interfaces | Unit/contract/security tests + offline integration | TBD / HOLD |
| MFR-036 | Alert acknowledgement / dismissal | Data, event, software, offline, security and service | Compute, MCU, storage, UI, network/security interfaces | Unit/contract/security tests + offline integration | TBD / HOLD |
| MFR-037 | Local status interface | Data, event, software, offline, security and service | Compute, MCU, storage, UI, network/security interfaces | Unit/contract/security tests + offline integration | TBD / HOLD |
| MFR-038 | Local-first/offline operation | Data, event, software, offline, security and service | Compute, MCU, storage, UI, network/security interfaces | Unit/contract/security tests + offline integration | TBD / HOLD |
| MFR-039 | Remote companion / notifications | Data, event, software, offline, security and service | Compute, MCU, storage, UI, network/security interfaces | Unit/contract/security tests + offline integration | TBD / HOLD |
| MFR-040 | Multi-unit household event coordination | Data, event, software, offline, security and service | Compute, MCU, storage, UI, network/security interfaces | Unit/contract/security tests + offline integration | TBD / HOLD |
| MFR-041 | Fault logging and recovery | Data, event, software, offline, security and service | Compute, MCU, storage, UI, network/security interfaces | Unit/contract/security tests + offline integration | TBD / HOLD |
| MFR-042 | Secure update and rollback | Data, event, software, offline, security and service | Compute, MCU, storage, UI, network/security interfaces | Unit/contract/security tests + offline integration | TBD / HOLD |
| MFR-043 | User permissions and pairing | Data, event, software, offline, security and service | Compute, MCU, storage, UI, network/security interfaces | Unit/contract/security tests + offline integration | TBD / HOLD |
| MFR-044 | Maintenance and diagnostics | Data, event, software, offline, security and service | Compute, MCU, storage, UI, network/security interfaces | Unit/contract/security tests + offline integration | TBD / HOLD |
| MFR-045 | Calibration / reference status | Data, event, software, offline, security and service | Compute, MCU, storage, UI, network/security interfaces | Unit/contract/security tests + offline integration | TBD / HOLD |
| MFR-046 | Multi-floor assignment / coverage status | Data, event, software, offline, security and service | Compute, MCU, storage, UI, network/security interfaces | Unit/contract/security tests + offline integration | TBD / HOLD |
| MFR-047 | Data export and deletion | Data, event, software, offline, security and service | Compute, MCU, storage, UI, network/security interfaces | Unit/contract/security tests + offline integration | TBD / HOLD |
| MFR-048 | Startup self-check | Data, event, software, offline, security and service | Compute, MCU, storage, UI, network/security interfaces | Unit/contract/security tests + offline integration | TBD / HOLD |
| MFR-049 | Safe shutdown and recovery | Data, event, software, offline, security and service | Compute, MCU, storage, UI, network/security interfaces | Unit/contract/security tests + offline integration | TBD / HOLD |
| MFR-050 | Product manual and quick-start support | Data, event, software, offline, security and service | Compute, MCU, storage, UI, network/security interfaces | Unit/contract/security tests + offline integration | TBD / HOLD |
| MFR-051 | Robot vibration measurement | Vibration sensing and condition monitoring | IMU / vibration sensor + mounts + drive components | Calibration + reference instrument + motor/load/surface bench tests | TBD / HOLD |
| MFR-052 | Motor and gearbox vibration condition monitoring | Vibration sensing and condition monitoring | IMU / vibration sensor + mounts + drive components | Calibration + reference instrument + motor/load/surface bench tests | TBD / HOLD |
| MFR-053 | Wheel, bearing and fastener vibration anomaly monitoring | Vibration sensing and condition monitoring | IMU / vibration sensor + mounts + drive components | Calibration + reference instrument + motor/load/surface bench tests | TBD / HOLD |
| MFR-054 | Environmental vibration observation | Vibration sensing and condition monitoring | IMU / vibration sensor + mounts + drive components | Calibration + reference instrument + motor/load/surface bench tests | TBD / HOLD |
| MFR-055 | Tilt, pitch, roll and tip-over risk monitoring | Mobility perception and collision/edge safety | Range/depth sensors, bumper, encoders, drive, wheel guards | Simulation + coverage tests + supervised physical tests | TBD / HOLD |
| MFR-056 | Cliff, stair-edge and drop-off detection | Mobility perception and collision/edge safety | Range/depth sensors, bumper, encoders, drive, wheel guards | Simulation + coverage tests + supervised physical tests | TBD / HOLD |
| MFR-057 | Physical bumper/contact detection | Mobility perception and collision/edge safety | Range/depth sensors, bumper, encoders, drive, wheel guards | Simulation + coverage tests + supervised physical tests | TBD / HOLD |
| MFR-058 | Wheel jam, slip and traction-loss detection | Mobility perception and collision/edge safety | Range/depth sensors, bumper, encoders, drive, wheel guards | Simulation + coverage tests + supervised physical tests | TBD / HOLD |
| MFR-059 | Person and pet presence awareness | Mobility perception and collision/edge safety | Range/depth sensors, bumper, encoders, drive, wheel guards | Simulation + coverage tests + supervised physical tests | TBD / HOLD |
| MFR-060 | Threshold, cable and floor-hazard awareness | Mobility perception and collision/edge safety | Range/depth sensors, bumper, encoders, drive, wheel guards | Simulation + coverage tests + supervised physical tests | TBD / HOLD |
| MFR-061 | Internal electronics temperature monitoring | Power, battery, charging, sensor health and status | Cells/pack/BMS/charger, power rails, thermal sensors, indicators | Electrical analysis + protection fault injection + battery/thermal lab tests | TBD / HOLD |
| MFR-062 | Battery temperature and pack health monitoring | Power, battery, charging, sensor health and status | Cells/pack/BMS/charger, power rails, thermal sensors, indicators | Electrical analysis + protection fault injection + battery/thermal lab tests | TBD / HOLD |
| MFR-063 | Power-rail voltage/current monitoring | Power, battery, charging, sensor health and status | Cells/pack/BMS/charger, power rails, thermal sensors, indicators | Electrical analysis + protection fault injection + battery/thermal lab tests | TBD / HOLD |
| MFR-064 | Charging foreign-object and abnormal-heat protection | Power, battery, charging, sensor health and status | Cells/pack/BMS/charger, power rails, thermal sensors, indicators | Electrical analysis + protection fault injection + battery/thermal lab tests | TBD / HOLD |
| MFR-065 | Dock connection and charge interlock verification | Power, battery, charging, sensor health and status | Cells/pack/BMS/charger, power rails, thermal sensors, indicators | Electrical analysis + protection fault injection + battery/thermal lab tests | TBD / HOLD |
| MFR-066 | Sensor obstruction and contamination detection | Power, battery, charging, sensor health and status | Cells/pack/BMS/charger, power rails, thermal sensors, indicators | Electrical analysis + protection fault injection + battery/thermal lab tests | TBD / HOLD |
| MFR-067 | Enclosure-open / service-state detection | Power, battery, charging, sensor health and status | Cells/pack/BMS/charger, power rails, thermal sensors, indicators | Electrical analysis + protection fault injection + battery/thermal lab tests | TBD / HOLD |
| MFR-068 | Watchdog and control-heartbeat supervision | Power, battery, charging, sensor health and status | Cells/pack/BMS/charger, power rails, thermal sensors, indicators | Electrical analysis + protection fault injection + battery/thermal lab tests | TBD / HOLD |
| MFR-069 | Audible/visual status indication | Power, battery, charging, sensor health and status | Cells/pack/BMS/charger, power rails, thermal sensors, indicators | Electrical analysis + protection fault injection + battery/thermal lab tests | TBD / HOLD |
| MFR-070 | Local map and permitted-zone configuration | Mapping, safe motion, mechanical service and recovery | Compute, localization sensors, harness, fasteners, service interfaces | Simulation + CAD inspection + supervised physical tests | TBD / HOLD |
| MFR-071 | Sensor-to-sensor time synchronisation | Mapping, safe motion, mechanical service and recovery | Compute, localization sensors, harness, fasteners, service interfaces | Simulation + CAD inspection + supervised physical tests | TBD / HOLD |
| MFR-072 | Safe motion envelope enforcement | Mapping, safe motion, mechanical service and recovery | Compute, localization sensors, harness, fasteners, service interfaces | Simulation + CAD inspection + supervised physical tests | TBD / HOLD |
| MFR-073 | Cable routing and entanglement protection | Mapping, safe motion, mechanical service and recovery | Compute, localization sensors, harness, fasteners, service interfaces | Simulation + CAD inspection + supervised physical tests | TBD / HOLD |
| MFR-074 | Mechanical fastener/structure inspection support | Mapping, safe motion, mechanical service and recovery | Compute, localization sensors, harness, fasteners, service interfaces | Simulation + CAD inspection + supervised physical tests | TBD / HOLD |
| MFR-075 | Safe manual recovery and transport mode | Mapping, safe motion, mechanical service and recovery | Compute, localization sensors, harness, fasteners, service interfaces | Simulation + CAD inspection + supervised physical tests | TBD / HOLD |
| MFR-076 | Fail-safe braking and holding | Independent drive safety chain | Brake, motor power isolation, safety MCU, watchdog | Schematic review + fault injection + E-stop/stop-distance physical tests | TBD / HOLD |
| MFR-077 | Safety-gated power-up and restart | Independent drive safety chain | Brake, motor power isolation, safety MCU, watchdog | Schematic review + fault injection + E-stop/stop-distance physical tests | TBD / HOLD |
| MFR-078 | Localisation-confidence motion inhibit | Independent drive safety chain | Brake, motor power isolation, safety MCU, watchdog | Schematic review + fault injection + E-stop/stop-distance physical tests | TBD / HOLD |
| MFR-079 | Independent safety-command arbitration | Independent drive safety chain | Brake, motor power isolation, safety MCU, watchdog | Schematic review + fault injection + E-stop/stop-distance physical tests | TBD / HOLD |
| MFR-080 | Battery short-circuit and overcurrent protection supervision | Battery electrical and thermal protection | Cells, BMS, fuse, contactors, pack enclosure, thermal sensors | Datasheet review + electrical fault tests + qualified battery lab | TBD / HOLD |
| MFR-081 | Cell imbalance and voltage-limit supervision | Battery electrical and thermal protection | Cells, BMS, fuse, contactors, pack enclosure, thermal sensors | Datasheet review + electrical fault tests + qualified battery lab | TBD / HOLD |
| MFR-082 | Battery thermal fault isolation | Battery electrical and thermal protection | Cells, BMS, fuse, contactors, pack enclosure, thermal sensors | Datasheet review + electrical fault tests + qualified battery lab | TBD / HOLD |
| MFR-083 | Internal liquid-ingress detection and response | Enclosure environmental protection | Internal liquid/condensation sensors, seals, enclosure, isolation | Ingress/condensation chamber tests + safe-state verification | TBD / HOLD |
| MFR-084 | Internal condensation-risk monitoring | Enclosure environmental protection | Internal liquid/condensation sensors, seals, enclosure, isolation | Ingress/condensation chamber tests + safe-state verification | TBD / HOLD |
| MFR-085 | Charging polarity and contact-fault protection | Docking and charge electrical safety | Dock contacts, alignment sensors, charger, BMS, protection | Misalignment/reverse-polarity/contact-fault bench tests | TBD / HOLD |
| MFR-086 | Dock approach obstruction and alignment recovery | Docking and charge electrical safety | Dock contacts, alignment sensors, charger, BMS, protection | Misalignment/reverse-polarity/contact-fault bench tests | TBD / HOLD |
| MFR-087 | Wheel and drivetrain pinch-point guarding | Mechanical guarding and motion integrity | Wheel/gear guards, encoders, brake, drive isolation | CAD access review + probe/entrapment and unexpected-motion tests | TBD / HOLD |
| MFR-088 | Unexpected-motion detection | Mechanical guarding and motion integrity | Wheel/gear guards, encoders, brake, drive isolation | CAD access review + probe/entrapment and unexpected-motion tests | TBD / HOLD |
| MFR-089 | Calibration drift and due-status supervision | Measurement quality and sensor fusion | Sensor registry, reference instruments, calibration records | Calibration drift and cross-sensor fault-injection tests | TBD / HOLD |
| MFR-090 | Cross-sensor disagreement detection | Measurement quality and sensor fusion | Sensor registry, reference instruments, calibration records | Calibration drift and cross-sensor fault-injection tests | TBD / HOLD |
| MFR-091 | Local storage integrity and capacity supervision | Local data integrity | Storage, filesystem, event log, retention controls | Capacity exhaustion, power-loss, corruption and recovery tests | TBD / HOLD |
| MFR-092 | Secure boot and firmware integrity verification | Platform boot and firmware trust | Compute/MCU boot chain, secure storage, firmware | Platform capability review + tamper/rollback tests | TBD / HOLD |
| MFR-093 | Authenticated local access and session revocation | Local identity and access control | Local UI, pairing/authentication, credential/session store | Threat review + access-control and revocation tests | TBD / HOLD |
| MFR-094 | Notification queue and delivery-state reporting | Notification transport state | Local event queue, optional companion interface | Offline/queue/retry/delivery-state tests; local alerts independent | TBD / HOLD |
| MFR-095 | EMC and electrical-noise health resilience | EMC and electrical-noise resilience | PCB, harness, grounding, shielding, sensors, radio | EMC design review + applicable immunity/emissions laboratory tests | TBD / HOLD |

## 4. Cross-cutting design controls not counted as separate user functions

The following remain mandatory engineering requirements even when they are not counted as an additional user-facing function:
- Physical E-stop, independent drive power inhibit, brake/hold response, restart interlock and safety-command priority.
- Per-camera dedicated manual opaque shutter and independent hardware capture inhibit; CLOSED/UNKNOWN/FAULT must block capture and downstream image use.
- Separate physical/electrical microphone mute if any microphone is fitted.
- No face recognition, no certified-alarm replacement, no AI-direct hazardous actuation, no unverified remote shutter control.
- Non-China origin/control evidence for every component, material, production input and critical sub-tier; unknown evidence = HOLD.
- Complete native CAD, drawings, ICD, wiring, BOM, mass/CoG, thermal, FEA, EMC, environmental and serviceability closure.
- Human authority, local-first operation, offline-safe behaviour, data minimisation and no unsupported safety claims.

## 5. Verification campaign — run everything that is executable, do not fake physical tests

| Level | What can be run now | What it establishes | What it cannot establish |
|---|---|---|---|
| T0 | Requirements consistency, IDs, links, schemas, static security/workflow review | Repository/document contracts | Runtime, physical safety or sensor performance |
| T1 | Dependency-free Python unit/contract tests, compileall, adapter tests | Tested software behaviour for covered cases | Sensor accuracy, calibration or mechanical safety |
| T2 | Reproducible reference CAD and available simulations | Only the exact reference geometry/model and assumptions tested | Full approved robot assembly, dynamic tolerance/swept volume or physical performance |
| T3 | Sensor calibration, motor/gearbox vibration, battery/charger, EMC and fault-injection bench tests | Exact selected hardware under recorded bench conditions | Whole-home performance or certification |
| T4 | Supervised mobility, edge/drop-off, person/pet, braking, ingress, durability and coverage tests | Performance only in the documented controlled environment | Universal reliability, unattended safety or certification |

## 6. Current verification status

**Verified source head before this documentation correction:** `2071d214e2913bc13c9107276ab753b38be2009e`  
**Branch:** `engineering/ai-home-evidence-gate-integration-20261231`  
**Pull request:** [#207 — Integrate AI HOME component evidence and 13-gate release controls](https://github.com/Pui89/AI-Home-Safety-Robot/pull/207) — OPEN / DRAFT / UNMERGED.

All six GitHub Actions workflows completed successfully on that exact source head:

1. **AI HOME Full Unit Test Suite:** 166 tests PASS; compileall PASS. The integrated engineering audit and CAD artifact inventory both execute and correctly preserve HOLD. [Run 53002499161](https://github.com/Pui89/AI-Home-Safety-Robot/actions/runs/53002499161)
2. **AI HOME Controlled Component Input Package:** 15 validator tests PASS. Actual package remains HOLD: 0 component rows, 0 interface rows, 0 evidence rows and 3 blockers. [Run 53002499146](https://github.com/Pui89/AI-Home-Safety-Robot/actions/runs/53002499146)
3. **AI HOME R04 Reference CAD Reproduction:** PASS for reference geometry only: 20 STEP solids, 190 static pairs, 0 volumetric collisions, 0 non-contact clearance failures, 3.22 mm minimum non-contact clearance, 270 × 320 × 304 mm reference envelope; URDF parses. Four drive interfaces remain HOLD. [Run 53002499163](https://github.com/Pui89/AI-Home-Safety-Robot/actions/runs/53002499163)
4. **PUI89 Shared AI Core Adapter:** SUCCESS. [Run 53002499156](https://github.com/Pui89/AI-Home-Safety-Robot/actions/runs/53002499156)
5. **PUI89 Security Audit:** SUCCESS for the static repository baseline only; not penetration testing or product cybersecurity validation. [Run 53002499191](https://github.com/Pui89/AI-Home-Safety-Robot/actions/runs/53002499191)
6. **PUI89 Repository Quality Gate:** SUCCESS. [Run 53002499168](https://github.com/Pui89/AI-Home-Safety-Robot/actions/runs/53002499168)

### MFR-001–MFR-095 function disposition audit

The master function inventory and crosswalk each contain exactly 95 ordered, non-empty function rows. The crosswalk has no missing source links or blank acceptance/dependency/verification fields. Its current disposition counts are:

- 74 **PLANNED — P1**
- 7 **INTEGRATION REQUIRED**
- 12 **RESEARCH / FEASIBILITY**
- 1 **OUT OF SCOPE / PROHIBITED** (no face recognition / resident identification)
- 1 microphone privacy requirement conditional on microphone hardware being included

For all 95 rows, implementation status is **NOT_VERIFIED**, deferral status is **NOT_DECIDED**, and evidence/Founder-approval references are blank. This is intentional: no source file, test report or physical evidence currently justifies an IMPLEMENTED/VERIFIED claim or an approved deferral. The 95-row crosswalk is requirements traceability, not proof of 95 implemented functions.

The separate 31-row F01–F03/platform/privacy register is a narrower coverage subregister; it must not be mistaken for the 95-function master inventory. The maximum-three-deferral rule remains binding at final design-freeze review, with explicit technical rationale and Founder approval required for every deferral.

### Integrated release-gate audit

The 13-gate engineering audit reports **0/13 closed, 6 partial, 7 HOLD/NOT RUN and 13 blockers**. This is the intended fail-closed outcome. The audit checks register structure and evidence-reference syntax only; it does not authenticate evidence, run CAD/FEA/electrical/supplier/safety tests or close physical gates.

The R04 results are limited to reproducible reference geometry and do not establish a complete physical robot assembly, connected drive, dynamic swept-volume clearance, tolerance compliance, material strength or physical safety. The four drive-interface gaps remain explicit HOLD.

The component-input validator passing means its schema and fail-closed behaviour are tested; the actual component package is empty. Hardware-dependent tests remain NOT RUN until exact approved hardware, primary-source MPN evidence, calibrated instruments, controlled fixtures and separate safe-test authorisation exist. CI success is not evidence of physical implementation or product certification.

## 7. Non-negotiable scope and deferral rule

Prototype 1 must implement the greatest practical number of planned functions. The maximum of three applies only to functions formally deferred after technical assessment and explicit Founder approval. A missing design, MPN, integration or test is HOLD, not an approved deferral. If more than three functions remain genuinely infeasible, factory design closure must not proceed.

## 8. Current conclusion

**Requirements inventory: 95 functions registered (MFR-001–MFR-095); all 95 remain NOT_VERIFIED / NOT_DECIDED. System-level gap audit: 20 additional requirements explicitly represented. Software/repository verification: 6/6 workflows successful on source head `2071d214e2913bc13c9107276ab753b38be2009e`. Product engineering gates: 0/13 closed. Engineering and physical status: HOLD. NOT READY FOR EVT. NOT FOR MANUFACTURE.**

No component purchase, supplier commitment, factory payment, deposit, fabrication or manufacturing release is authorised by this document.


## Latest software reference and exact-head Fast Track update — 1 January 2027

**Exact PR #207 head:** `c30ee2945a177343f3e91e9b95bc28edd994b4b9` — OPEN / DRAFT / UNMERGED.

Added dependency-free software reference layers:
- `src/pui89_home/observation.py`: schema, provenance flags, timestamp ordering/freshness, finite numeric values, uncertainty, declared sensor health and calibration checks; invalid/unsupported inputs HOLD.
- `src/pui89_home/privacy.py`: per-camera fail-closed policy; closed/unknown/faulted shutter, uncertain/active/faulted capture inhibit, missing independent inhibit or missing owner physical-open confirmation BLOCK. Even a complete software precheck never authorizes capture.
- `src/pui89_home/review_events.py`: evidence-linked severity, human-review, acknowledgement and dismissal reference objects; in-memory only.
- Regression suite: `tests/test_ai_home_software_reference_layers.py`; scope and non-claims: `docs/AI_HOME_SOFTWARE_REFERENCE_LAYERS_V1.0.md`.

Exact-head GitHub Actions: **6/6 SUCCESS**.
- Full Unit Test Suite: **215/215 PASS**, compileall PASS; 13-gate audit intentionally HOLD (0 closed, 6 partial, 7 HOLD/NOT RUN, 13 blockers). [Run 53012218978](https://github.com/Pui89/AI-Home-Safety-Robot/actions/runs/53012218978).
- Controlled Component Input Package: 15 package-contract + 13 provenance tests PASS; actual production package HOLD (0 component, 0 interface, 0 evidence rows; 3 blockers). [Run 53012218968](https://github.com/Pui89/AI-Home-Safety-Robot/actions/runs/53012218968).
- R04 reference CAD: SUCCESS for reference geometry only (20 reference solids, 190 static pairs, 0 collisions, 0 clearance-fail pairs, 3.22 mm minimum non-contact clearance); four drive interfaces remain unverified. [Run 53012219084](https://github.com/Pui89/AI-Home-Safety-Robot/actions/runs/53012219084).
- Shared AI Core adapter: 8 adapter + 3 shared-core tests PASS. [Run 53012219011](https://github.com/Pui89/AI-Home-Safety-Robot/actions/runs/53012219011).
- Static repository security baseline SUCCESS, not penetration testing. [Run 53012218977](https://github.com/Pui89/AI-Home-Safety-Robot/actions/runs/53012218977).
- Repository quality gate SUCCESS. [Run 53012219186](https://github.com/Pui89/AI-Home-Safety-Robot/actions/runs/53012219186).

**Function status:** MFR-001–MFR-095 remain NOT_VERIFIED / NOT_DECIDED. The new code provides software-only reference behavior for parts of the observation, privacy and human-review domains; it does not connect to sensors, cameras, shutters, storage, notifications, motors or other hardware. No MFR row is promoted to IMPLEMENTED or VERIFIED. Physical and product evidence remains outstanding.

**Engineering status remains PRE-EVT / NOT READY FOR EVT / NOT FOR MANUFACTURE.** No phase change or physical activity is authorized.


## Additional software supervision increment — 1 January 2027

Code baseline: `0104b35aa40940c0471de43f32b593a06aa4930b`.

Added `src/pui89_home/supervision.py` for configurable same-unit sensor disagreement assessment, calibration due-date status, heartbeat freshness, threshold-based informational environmental-change review, and declared software startup self-checks. Added `tests/test_ai_home_supervision.py`. Malformed units, invalid/missing thresholds, boolean-as-number values, non-finite/overflowing numbers and invalid/future/stale timestamps fail closed. These functions do not calibrate sensors, verify hardware watchdogs, operate startup/power controls, detect actual hazards, or authorise movement.

Related function areas include MFR-016–MFR-018, MFR-029, MFR-031, MFR-045, MFR-048, MFR-068, MFR-071, MFR-089 and MFR-090. This is software-reference coverage only. **All MFR-001–MFR-095 remain NOT_VERIFIED / NOT_DECIDED**; no product-level status is promoted.

The exact code baseline's Full Unit Test Suite reports **244 tests PASS** and compileall PASS; the 13-gate engineering audit remains correctly HOLD (0 closed, 6 partial, 7 HOLD/NOT RUN, 13 blockers). Full Fast Track results are recorded on PR #207 after completion of all six workflows.
