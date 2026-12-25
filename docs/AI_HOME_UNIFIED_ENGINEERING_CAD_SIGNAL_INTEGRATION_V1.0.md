# PUI89 AI HOME — Unified Engineering, CAD and Multimodal Signal Integration Standard

**Revision:** 1.0  
**Date:** 26 December 2026  
**Status:** DOCUMENTED / IMPLEMENTATION NOT YET VERIFIED  
**Authority:** Product-level integration specification; subordinate to approved safety, requirements and manufacturing-control documents.  
**Scope:** The existing AI HOME four-wheel indoor assistant only. This document does not create a new product or authorize procurement, fabrication, deployment or autonomous hazardous action.

## 1. Purpose and governing rule

This document consolidates the AI HOME engineering disciplines into one traceable system: mechanical CAD/DFMA, structure, mobility, power, electronics, sensors, signal acquisition, time synchronization, multimodal fusion, AI, embedded software, ROS 2 integration, privacy, cybersecurity, safety, simulation, verification, manufacturing and maintenance.

A component appearing in a document or CAD model is not evidence that it has been selected, purchased, installed, integrated or tested. Unknown values remain TBD/HOLD. No subsystem may silently treat missing, stale, contradictory or out-of-range data as safe.

## 2. Product constraints that remain locked

- Four-wheel indoor mobile robot; no stairs/lift traversal in the baseline.
- Envelope target: width 250–280 mm; depth 300–330 mm; height 300–350 mm.
- Complete mass target: 4–6 kg including battery and installed hardware.
- Maximum complete-mass design ceiling: 10 kg; this is not the target.
- Payload: TBD until structural, traction, braking and stability calculations and controlled tests.
- No face recognition, identity inference, demographic inference or persistent cross-session identity.
- No model output directly commands motors, locks, breakers, valves, appliances or safety devices.
- AI HOME does not replace certified smoke, fire, CO, gas, electrical or water-protection devices.
- Procurement and supplier approval remain HOLD until exact part, manufacturer, factory, country of origin, rights and traceability evidence pass the PUI89 non-China sourcing policy.

## 3. Unified system architecture

All supported input modalities must be represented by versioned, typed and timestamped observations. Sensor-specific adapters normalize raw device output; they do not erase provenance or uncertainty.

```text
Physical sensors / user inputs / device health
                 |
       Sensor-specific adapters
                 |
   Validation + calibration + timestamps
                 |
       Canonical Observation contract
                 |
   Synchronization / association / quality
                 |
     Per-modality perception outputs
                 |
   Multimodal evidence fusion + uncertainty
                 |
      WorldState + change tracking
                 |
          Independent safety gate
                 |
       Human-readable report/alert
                 |
       Human review / confirmation
                 |
      Bounded ActionProposal only
                 |
      Policy / permission / interlock
                 |
   Future supervised non-hazardous interface
```

The above is a target architecture, not a claim of an implemented end-to-end pipeline. The safety gate and hardware interlocks must remain independent of model confidence. A perception model cannot override an emergency stop, cliff response, bumper stop, motor-disable or battery protection circuit.

### 3.1 Canonical Observation fields

Every observation must carry, as applicable:

- schema_version, observation_id, device_id, sensor_id, sensor_model and firmware_version;
- modality, signal_name, raw_reference or bounded payload, value and unit;
- source_timestamp, receive_timestamp, clock_domain and synchronization_status;
- frame_id / coordinate_frame, location_or_zone where supported;
- calibration_id, calibration_date and calibration_status;
- health_state, quality_flags, validity_range and freshness;
- uncertainty representation and method; do not fabricate confidence scores;
- provenance, processing_version, privacy_classification and retention_class;
- fault_state and evidence references.

The canonical WorldState must distinguish directly observed facts, derived estimates, predictions and unknown values. Preserve source-level observations so fused conclusions can be audited and recomputed.

### 3.2 Required data-quality and fusion behaviour

- Reject malformed, non-finite, out-of-range, unauthenticated or schema-incompatible input.
- Mark stale, missing, unsynchronized, uncalibrated or degraded sensors explicitly.
- Use monotonic time for within-device ordering and retain wall-clock time for traceability.
- Estimate and record inter-sensor clock offset and drift; never silently fuse unsynchronized timestamps.
- Handle duplicates, out-of-order packets, dropouts, stuck values, drift, bias, saturation, occlusion and contradictory modalities.
- Apply modality-specific confidence/uncertainty models; do not average incomparable scores.
- Use sensor health and operating envelope before using a measurement as evidence.
- When evidence is insufficient or contradictory, return INSUFFICIENT_EVIDENCE / UNKNOWN and request human review where appropriate.
- Record which sensors contributed to each fused result and which were excluded, with reasons.
- Run fault-injection and negative-control tests; measure false alarms, missed detections, latency and degraded-mode behaviour.

## 4. AI HOME signal and sensor catalogue

All entries below are candidate modalities or safety inputs, not a finalized BOM. Exact model, interface, range, field of view, sampling rate, power, mounting, operating limits and non-China origin are TBD until evidence is reviewed.

| Signal family | Candidate source | Intended role | Key limits / checks |
|---|---|---|---|
| Visual | RGB camera | Scene context, object/obstacle evidence | Privacy angle, lighting, occlusion, data minimization |
| Depth | RGB-D / depth sensor | Geometry, floor and obstacle distance | Sunlight/material limits, blind zones, depth confidence |
| Planar geometry | 2D LiDAR | Mapping, localization, obstacle geometry | Reflective/transparent/absorptive surfaces, scan rate, occlusion |
| Radio presence/motion | 60 GHz mmWave radar | Presence and motion evidence, including stationary-presence capability only if exact model supports it | Model-specific stationary detection, multipath, enclosure/motor interference, false alarms |
| Thermal motion | PIR | Low-power motion trigger | Does not establish stationary occupancy; thermal contrast and range limits |
| Near-field distance | ToF | Close obstacle/edge support | Material, angle, sunlight, crosstalk and blind-zone limits |
| Acoustic ranging | Ultrasonic | Supplementary distance evidence | Soft/angled surfaces, cross-talk, temperature and beam width |
| Contact | Bumper switches | Physical contact detection | Coverage, debounce, stuck/open/short fault |
| Ground/edge | Downward cliff sensors | Edge/stair drop-off detection | Floor reflectance, edge geometry, contamination and stopping margin |
| Wheel motion | Encoders | Wheel speed and odometry | Slip, wheel diameter, backlash and missed counts |
| Inertial | IMU | Angular rate, acceleration and tilt | Bias, drift, vibration and calibration |
| Environmental | Smoke / CO / gas / temperature / water modules | Hazard-specific supplementary evidence | Exact analyte, certification/rating, cross-sensitivity, placement, calibration and reference-instrument tests |
| Electrical health | Battery voltage/current, BMS temperature and status | Power and battery health | Independent protection, fuse, cutoff and safe charging |
| Safety controls | E-stop, motor-disable, watchdog, dock interlock | Independent protective state | Hardware-level behaviour and fault-injection verification |
| User input | Buttons / approved local interface | Intent and acknowledgement | Authentication, accessibility, explicit confirmation |

No modality is mandatory merely because it is listed. Select the minimum set that meets validated requirements. Do not claim that PIR detects a stationary person, that generic gas modules are certified life-safety devices, or that a camera alone provides reliable occupancy truth.

## 5. Signal-to-function mapping

| Function | Primary evidence | Supporting / independent evidence | Required abstention |
|---|---|---|---|
| Indoor mapping/localization | LiDAR and wheel odometry | IMU, visual/depth features | Poor geometry, drift or loss of localization |
| Obstacle/floor geometry | Depth and LiDAR | ToF, ultrasonic, bumper | Occlusion, invalid depth or conflicting range |
| Occupancy/presence | Radar if validated for target state | RGB/depth or PIR motion as context | Stationary-presence not validated, privacy restrictions, contradictory evidence |
| Human-aware movement | Geometry and tracked motion without identity | Radar motion, bumper | Uncertain person/obstacle location |
| Edge/cliff protection | Downward cliff sensors | Geometry, bumper and odometry | Sensor disagreement or insufficient stopping margin |
| Contact response | Bumper | Motor current / motion state | Sensor fault; stop and inspect |
| Hazard advisory | Exact hazard-rated module and validated signal path | Independent reference measurement where tested | Sensor uncalibrated, cross-sensitive, out of range or unverified |
| Robot health | Battery/BMS, motor, compute and sensor diagnostics | Temperature/current/voltage | Missing health telemetry or unsafe limits |

Examples: camera absence is not proof of an empty room; PIR silence is not proof that no person is present; radar presence is not proof of identity; a generic smoke/gas reading is not a certified emergency determination. Report evidence and limitations, not unsupported certainty.

## 6. CAD and engineering toolchain — free/open-source baseline

### 6.1 Primary mechanical CAD

**FreeCAD is the primary mechanical CAD authority** for AI HOME: parametric part design, constrained sketches, assemblies, engineering drawings, mass properties, STEP exchange and controlled revisions. Use the official stable release, not weekly/development builds, for controlled design work.

At the date of this document, the official FreeCAD site lists **26.3 (3 December 2026)**. Its release notes describe material-aware mass properties, centre of gravity, inertia, Assembly improvements, CAM improvements and FEM improvements. FreeCAD is LGPL-2.0-or-later. Official links:
- Download: https://www.freecad.org/download/
- Release notes: https://www.freecad.org/releases/26-3/
- License: https://www.freecad.org/

### 6.2 Supporting tools

| Tool | Role | Rule |
|---|---|---|
| KiCad | Schematics, PCB layout, ERC/DRC, electronics design | Primary electronics CAD; use stable release |
| OpenSCAD | Reproducible script-driven parametric parts | Supplement, not master assembly |
| Blender | Visualization, scene assets and synthetic rendering | Not the dimensional manufacturing CAD authority |
| BlenderProc / Kubric | Synthetic RGB/depth/video and automatic simulator-derived labels where applicable | Verify each dependency, license and hardware requirement |
| ROS 2 | Runtime integration, messages, transforms, lifecycle and diagnostics | Exact distribution and package versions must be pinned after compatibility review |
| Gazebo / compatible simulator | Robot, sensor and environment simulation | Validate sensor models against physical measurements before trusting simulation |
| OpenCV / FFmpeg | Image/video processing and test fixtures | Pin versions and licenses |
| Gmsh + CalculiX (through FreeCAD FEM where supported) | Mesh generation and structural analysis | Results require mesh convergence, boundary-condition review and engineering interpretation |

Do not treat a render, STL mesh or visual fit as proof of manufacturing tolerance. Preserve native editable source, neutral STEP, 2D drawings and revision metadata. STL is for mesh/printing workflows and must not replace STEP as the principal solid-exchange artifact.

### 6.3 CAD accuracy and release rules

- Use millimetres and explicit coordinate systems; define master datums and interface control dimensions.
- Fully constrain sketches where practical; avoid unconstrained geometry in released critical features.
- Use named parameters and expressions for the locked envelope and interface dimensions.
- Define material, manufacturing process, tolerance, surface finish and critical-to-quality features per part; unknown = TBD.
- Use Assembly joints and check interference, clearances, cable routing, service access, fastener access, centre of gravity and wheel/floor contact.
- Calculate mass from material density and verified component masses; do not infer total mass from appearance.
- Export and reopen STEP; compare solids, bounding boxes, volumes and part counts against native CAD.
- Generate 2D PDF/DXF drawings with units, scale, datums, tolerances, revision and approval state.
- Perform design review, tolerance stack-up, DFMEA and independent checks before manufacturing release.
- Every released file must carry document number, revision, author/checker/approver, date and SHA-256.

## 7. Electrical, compute and firmware integration

- Separate and document battery/BMS, motor, compute, sensor and safety power rails.
- Calculate continuous, peak, startup and stall current; fuse, wire gauge, connector rating, thermal rise, runtime and charging conditions.
- Define exact bus/interface for every device (e.g., USB, Ethernet, UART, I2C, SPI, CAN or GPIO) only after exact component selection.
- Provide watchdog, brownout handling, safe boot, motor disable, E-stop and communication timeout behaviour.
- Drivers must publish health, timestamp and diagnostic state; failed sensors must transition to explicit degraded/unknown state.
- Firmware and ROS 2 nodes must have versioned interfaces, startup/shutdown behaviour, resource budgets and regression tests.
- No direct actuator authority from generative AI or perception models. Motion control and protective stop logic remain bounded, deterministic and independently tested.

## 8. ROS 2 and software interface boundaries

Use a layered node architecture: device drivers → timestamp/TF and calibration → modality-specific processing → observation gateway → synchronization/fusion → WorldState → safety supervisor → report/UI. Keep motor controller and safety interlocks in a separate protected path.

Each node requires documented topics/services/actions, message schema, QoS, rate, frame, timeout, lifecycle state, CPU/RAM budget, failure mode, test and owner. Do not claim ROS 2 integration until launch files, package manifests, message definitions, runtime logs and tests exist. The exact ROS 2 distribution is TBD pending OS, driver and simulator compatibility; pin a supported stable distribution rather than mixing releases.

## 9. Privacy, security, sourcing and licensing

- No face recognition, identity inference, demographic inference or persistent cross-session identity.
- Raw audio/video is not shared by default; collection requires a defined purpose, lawful basis/consent where applicable, access controls, minimization, retention and deletion.
- Encrypt sensitive data at rest/in transit where applicable; protect device identity, keys, update chain and logs.
- Treat sensor firmware, network messages, model outputs, dependencies, CAD libraries and external files as untrusted.
- Verify commercial-use and modification rights for every model, weight, dataset, CAD asset, library and dependency.
- PUI89 non-China origin rule applies to hardware, sensors, robotics, compute, components, raw materials, manufacturing inputs, models/weights, cloud/infrastructure, dependencies and platforms. Record manufacturer, factory, origin and traceability evidence. Unknown = HOLD.
- Do not infer country of origin from brand, marketplace or seller address.

## 10. Verification and validation gates

| Gate | Required evidence | Current status |
|---|---|---|
| G0 Requirements and hazard analysis | Traceable requirements, use cases, hazard log, risk controls | NOT YET VERIFIED |
| G1 CAD and mechanical | Native CAD, assembly tree, STEP, drawings, tolerance, interference, mass/CoG | NOT YET VERIFIED |
| G2 Electrical and power | Schematics, PCB, power budget, fuse/wire/thermal calculations, BMS/charging design | NOT YET VERIFIED |
| G3 Sensor and origin | Exact part numbers, datasheets, calibration, interfaces, origin/rights evidence | NOT YET VERIFIED |
| G4 Firmware and ROS 2 | Source, pinned dependencies, drivers, contracts, logs, diagnostics | NOT YET VERIFIED |
| G5 Fusion and AI | Reproducible pipeline, baselines, uncertainty, fault injection, negative controls | NOT YET VERIFIED |
| G6 Simulation | Scenario definitions, simulator configuration, automatic GT, reproducible runs | NOT YET VERIFIED |
| G7 Bench and physical tests | Calibration, stopping, cliff, bumper, E-stop, runtime, thermal and fault-recovery reports | NOT YET VERIFIED |
| G8 Manufacturing release | Approved BOM, drawings, work instructions, inspection plan, supplier qualification | NOT YET VERIFIED |
| G9 Product validation | Requirements coverage, independent review, privacy/security and safety evidence | NOT YET VERIFIED |

Simulation, bench and physical test results must be reported separately. No safety, life-safety, manufacturability, production readiness or product-performance claim may be made without the relevant evidence.

## 11. CAD-to-BOM completeness: the “28 parts” clarification

The R05 reference CAD has been described as containing 28 modeled parts. This is a CAD-model count only. It is **not** proof of 28 unique purchasable part numbers, the complete assembly quantity, a complete BOM, or a manufacturing-ready package.

The audit must separately count and reconcile:
1. native CAD bodies/objects;
2. unique manufactured part numbers;
3. assembly instances and quantities;
4. purchased COTS components;
5. required but unmodeled hardware, fasteners, cables, connectors and safety items;
6. electrical/electronic assemblies and sensor modules;
7. firmware/software/configuration;
8. assembly fixtures, test equipment and manufacturing consumables.

Each item requires a unique BOM line ID, source CAD/drawing reference, quantity, material/specification, process, tolerance, mass, interface, supplier/manufacturer, origin evidence, rights, status and verification reference. Do not add assumed items to make the list appear complete. Mark unknown entries OPEN/TBD/HOLD. The R05 package remains a design reference until the full audit and release gates pass.

## 12. Implementation order

1. Freeze requirements, interface definitions and hazard analysis.
2. Intake the controlled R05 native CAD and STEP source package, then audit geometry objects, part numbers and assembly instances using the R05 audit protocol.
3. Establish FreeCAD master assembly and controlled part/drawing IDs; update geometry only from approved requirements.
4. Build the sensor/electrical interface matrix and power budget; keep unselected components TBD.
5. Define canonical Observation/WorldState/FailureReport contracts and sensor-health semantics.
6. Implement one modality at a time with recorded replay tests; then timestamp synchronization and fusion.
7. Add fault injection, uncertainty, negative controls and safety supervisor tests before connecting actuators.
8. Simulate and bench-test; proceed to supervised physical tests only after safety review.
9. Complete BOM, sourcing, manufacturing handoff and product validation gates.

## 13. Current truthful status

- Unified target architecture and engineering toolchain: DOCUMENTED.
- FreeCAD primary mechanical CAD decision: DOCUMENTED; not yet installed or used to verify/rebuild R05 in this change.
- Sensor catalogue and signal contracts: DOCUMENTED.
- Signal drivers, calibration, synchronization, fusion pipeline and ROS 2 runtime: NOT YET VERIFIED.
- R05 native CAD / STEP source files in inspected main tree: NOT FOUND; source intake required.
- STEP geometry inventory utility: IMPLEMENTED and synthetic-test-checked with CadQuery 2.8.0; R05 source not yet available for execution.
- Complete CAD/BOM reconciliation of the 28 R05 parts: NOT YET VERIFIED; see [R05 CAD Source Control and 28-Part Audit](AI_HOME_R05_CAD_SOURCE_CONTROL_AND_28_PART_AUDIT_V1.0.md), [audit template](AI_HOME_R05_CAD_BOM_AUDIT_TEMPLATE.csv) and [STEP inventory tool](../tools/ai_home_step_geometry_inventory.py).
- Exact components, non-China origin, suppliers, prototype, physical tests and product validation: NOT YET VERIFIED.

**No procurement, paid service, cloud/GPU spend, physical build or manufacturing authorization is granted by this document.**
