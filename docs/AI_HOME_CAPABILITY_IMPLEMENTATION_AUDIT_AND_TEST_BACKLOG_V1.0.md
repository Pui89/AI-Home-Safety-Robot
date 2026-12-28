# AI HOME — Capability Implementation Audit & Verification Backlog

**Document ID:** AIH-AUDIT-CAP-001  
**Revision:** 1.0  
**Audit date:** 2026-12-28  
**Audited ref:** `feat/master-completeness-control-20261228`  
**Scope:** repository source inspection only; no code was executed in this audit.  
**Status:** STATIC REVIEW COMPLETE FOR THE FILES LISTED; runtime, model, hardware and physical verification NOT PERFORMED.

## 1. Audit method and status definitions

Reviewed source modules, tests, CAD reference generator and engineering documents. Status meanings:
- **PARTIAL** — some code exists, but end-to-end behaviour, required interfaces or performance evidence is missing.
- **SPECIFICATION ONLY** — requirements/docs exist; no corresponding product implementation was located in the inspected source.
- **NOT IMPLEMENTED** — no implementation located in inspected files.
- **NOT VERIFIED** — code/document exists but has not been executed or independently validated in this audit.
- **PASS** — reserved for a defined acceptance test executed against the identified product revision with retained evidence. No AI capability is marked PASS here.

This is not an exhaustive audit of every possible external dependency or hidden hardware configuration. It is a reproducible source-level baseline to direct the next implementation phase.

## 2. Source files inspected

- `pui89_models/hf_vision.py`
- `pui89_models/pui89_shared_core_v01.py`
- `pui89_perception/indoor.py`
- `src/pui89_home/safety_gate.py`
- `tests/test_hf_vision_adapter.py`
- `tests/test_indoor_perception.py`
- `tests/test_safety_gate.py`
- `tests/test_shared_core_v01.py`
- `tests/test_g1_home_invalid_action_boundary.py`
- `cad/ai_home_v0_1/build_ai_home_envelope.py`
- `cad/ai_home_v0_1/GEOMETRY_VALIDATION.json`
- `docs/SENSOR_INTEGRATION_SPECIFICATION.md`
- `docs/VERIFICATION_AND_VALIDATION_PLAN.md`
- `docs/SAFETY_AND_CYBERSECURITY_REQUIREMENTS.md`
- `docs/AI_HOME_UNIFIED_ENGINEERING_CAD_SIGNAL_INTEGRATION_V1.0.md`
- `config/pui89_shared_core_adapter_profile.v0.1.json`

## 3. AIH-AI-001…020 implementation audit

| Capability ID | Capability | Static source finding | Audit status | Evidence needed to close |
|---|---|---|---|---|
| AIH-AI-001 | Sensor ingestion and health | IndoorFrame accepts camera availability/frame age; no physical sensor drivers or full device-health manager found in inspected modules | PARTIAL | per-device adapters, health state machine, disconnect/stale/stuck/fault tests |
| AIH-AI-002 | Calibration and synchronization | No camera intrinsic/extrinsic calibration manager or cross-sensor clock synchronizer found | SPECIFICATION ONLY | calibration data model, tooling, sync estimator, measured residual/skew |
| AIH-AI-003 | 360° environmental representation | No multi-camera stitching/coverage map or physical blind-zone representation found | NOT IMPLEMENTED | selected optical/ranging layout, calibrated transforms, coverage grid and physical sweep |
| AIH-AI-004 | Person detection | OWLv2 adapter can produce text-conditioned candidate boxes; no verified inference/accuracy result | PARTIAL | approved local model + provenance, representative locked dataset, per-condition P/R and latency |
| AIH-AI-005 | Anonymous person tracking | Person count can be derived from supplied detections; no temporal tracker/ephemeral track lifecycle found | NOT IMPLEMENTED | multi-frame tracker, expiry policy, privacy tests, occlusion/ID-switch metrics |
| AIH-AI-006 | Object/obstacle detection | OWLv2 candidate proposals and deterministic label aggregation exist; no product-level obstacle perception | PARTIAL | approved class ontology, metric range, unknown-class behaviour, confusion matrix |
| AIH-AI-007 | Depth/spatial estimation | DPT-Hybrid relative-depth output exists; code explicitly does not provide metric distance | PARTIAL | calibrated metric depth/ranging sensor, uncertainty, surfaces/range validation |
| AIH-AI-008 | Localization and mapping | Localization confidence is an input to a decision function; no SLAM, map store or localization engine found | NOT IMPLEMENTED | map/pose engine, drift and relocalization tests, map versioning |
| AIH-AI-009 | Traversability and path planning | No costmap, planner, trajectory controller or route execution located | NOT IMPLEMENTED | map-based planner, footprint/clearance model, obstacle and blocked-route tests |
| AIH-AI-010 | Dynamic obstacle prediction | No temporal motion prediction model or trajectory risk estimator located | NOT IMPLEMENTED | tracking-to-prediction pipeline, horizon/error metrics and conservative yield tests |
| AIH-AI-011 | Audio event detection | No audio acquisition/classification implementation located | NOT IMPLEMENTED / OPTIONAL | if retained: hardware, mute/privacy path, event ontology and acoustic validation |
| AIH-AI-012 | Environmental anomaly detection | No sensor-specific anomaly implementation located in inspected code; generic sensor specification only | SPECIFICATION ONLY | exact sensors, calibration, drift/cross-sensitivity and per-class tests |
| AIH-AI-013 | Event fusion and risk assessment | Observation wrapper and single-frame decision logic exist; no time-aligned multimodal fusion/risk engine | PARTIAL | synchronization, association, conflict resolution, uncertainty propagation and fault injection |
| AIH-AI-014 | Patrol scheduling and zone coverage | No route scheduler, zone database, dwell/revisit or floor-coverage execution located | NOT IMPLEMENTED | mission state machine, floor maps, 100/150 m² repeatable qualification |
| AIH-AI-015 | Alert prioritisation | Advisory proposal object exists; no notification transport, queue, acknowledgement or escalation policy located | PARTIAL | local alert pipeline, severity policy, deduplication, delivery/latency tests |
| AIH-AI-016 | Robot self-diagnostics | No unified CPU/GPU/RAM/storage/thermal/motor/battery/radio diagnostic collector located | NOT IMPLEMENTED | health aggregator, thresholds, logs and injected-fault tests |
| AIH-AI-017 | Degraded-mode management | Indoor perception returns SAFE_HOLD on certain invalid/stale/uncertain inputs; reference safety gate fails closed | PARTIAL | system-wide mode manager, actuator interlock, sensor-specific safe-state tests |
| AIH-AI-018 | Recovery and docking | No docking controller, dock sensor interface or recovery planner located | NOT IMPLEMENTED | dock hardware/ICD, alignment state machine, retries, no-charge fault tests |
| AIH-AI-019 | Model lifecycle/provenance | Adapter names OWLv2 and DPT; download is opt-in, but exact weight hashes/licence/origin are not enforced by code | PARTIAL | model registry, pinned revisions/hashes, licence and origin gate, signed update/rollback |
| AIH-AI-020 | Performance monitoring | No runtime metrics collector or drift/latency/thermal performance monitor located | NOT IMPLEMENTED | telemetry budget, percentile metrics, resource profiling and regression thresholds |

**Conclusion:** none of the 20 capabilities can be marked product-level PASS from this static audit. Some reusable software foundations exist, but navigation, tracking, patrol, 360° perception, diagnostics, docking and hardware control remain absent or unverified in the inspected source.

## 4. Test inventory and execution status

The repository contains five relevant Python test files. Source inspection finds 31 test methods across them:
- `test_hf_vision_adapter.py`: 8 methods; guardrails/import behaviour only. Explicitly does not load model weights or run inference.
- `test_indoor_perception.py`: 10 methods; deterministic logic using synthetic candidate detections and frame metadata.
- `test_safety_gate.py`: 6 methods; software-only fail-closed proposal gate.
- `test_shared_core_v01.py`: 3 methods; schema/advisory wrapper contract.
- `test_g1_home_invalid_action_boundary.py`: 4 methods; invalid/non-authorised proposal boundary.

**Execution status for this audit: NOT RUN.** The 31-method count is a static source count, not a passing test result. No CI workflow was triggered. No model was downloaded and no inference was run.

## 5. CAD, camera placement and electrical interface findings

### CAD
The inspected `build_ai_home_envelope.py` creates a single rectangular outer-envelope reference solid of 260 × 315 × 334 mm. Its own report says chassis, wheels, motors, battery, BMS, compute, sensors, wiring, connectors, fasteners, guards and dock are not represented. Component fit, interference, clearance, tolerance stack, mass, centre of gravity, stability and manufacturability are not verified.

Therefore this CAD file is **not** a camera/sensor placement CAD assembly and cannot establish FOV, occlusion, 360° coverage or production fit.

### Camera/sensor architecture
Five camera modules remain a candidate architecture only. No exact camera manufacturer/part number, lens, mount transform, optical calibration, FOV dataset or physical coverage evidence was located in the inspected source.

### Signal/electrical ICD
The inspected engineering documents describe interface fields and required signal families, but the reviewed sensor specification is a generic temperature/humidity channel contract. A complete released ICD with every selected device's voltage, current, pinout, connector, protocol, bandwidth, timing, grounding, shielding, EMC behaviour, watchdog and fault state was not located.

## 6. Immediate implementation sequence

1. **Freeze interfaces before selecting devices:** create a controlled device register and complete ICD templates for every camera, ranging sensor, cliff sensor, bumper, IMU, encoder, motor driver, battery/BMS, charger/dock and radio. Unknown part/origin remains HOLD.
2. **Build a camera/sensor placement CAD assembly:** import only verified vendor geometry; define optical frames; compute FOV volumes and self-occlusion; produce blind-zone maps at floor and relevant target heights. Keep five-camera option open until measured trade study.
3. **Implement a deterministic sensor gateway:** typed messages, source/device IDs, monotonic timestamps, calibration ID, health, freshness, quality and provenance; negative tests for malformed/stale/out-of-order/disconnected inputs.
4. **Implement a time-aligned perception pipeline:** individual modality adapters, calibration, tracking, metric geometry, fusion and explicit unknown/uncertainty outputs. Model inference must remain local and pinned to reviewed model artifacts.
5. **Implement navigation and mission state machines:** mapping/localization, costmap, path planning, speed limits, safe stop, hybrid watch-zone/patrol scheduler, floor identity, missed-zone reporting and docking only after hardware interface review.
6. **Integrate independent safety controller/interlocks:** physical E-stop, cliff/drop protection, bumper, watchdog, motor disable and battery protection. Model output must never bypass these controls.
7. **Add product-level diagnostics and resource budgets:** sensor/motor/battery/radio/compute health; event latency; CPU/GPU/RAM/storage/power/thermal budgets; offline behaviour.
8. **Run tests in stages:** static/unit → contract/integration → simulation → bench/HIL → supervised physical tests → DVT. Preserve raw logs and failures.
9. **Complete BOM/provenance and regulatory dossier:** exact part numbers, manufacturer, COO, manufacturing site, ownership/control, upstream critical components, licences, hashes, safety and compliance evidence.

## 7. Proposed minimum product integration test matrix

| Test ID | Scenario | Required result |
|---|---|---|
| AIH-INT-001 | Camera/sensor disconnected at runtime | Device fault raised; stale data invalidated; defined safe mode |
| AIH-INT-002 | Sensor timestamp skew exceeds approved limit | Fusion rejects or degrades affected result; skew logged |
| AIH-INT-003 | Camera blocked/covered | Obstruction/degraded state visible; coverage not falsely claimed |
| AIH-INT-004 | Person enters/occludes patrol route | Conservative yield/stop; anonymous ephemeral track only |
| AIH-INT-005 | Unknown object or low-confidence detection | Remains unknown/uncertain; no unsupported hazard/safe claim |
| AIH-INT-006 | Metric range sensor conflicts with depth camera | Conflict preserved; conservative action; no silent averaging |
| AIH-INT-007 | Localization lost during patrol | Stop/hold; no blind route continuation |
| AIH-INT-008 | Route blocked for full mission segment | Report incomplete zone and request user intervention |
| AIH-INT-009 | Multi-floor map mismatch | Mission inhibited; correct floor identity required |
| AIH-INT-010 | Wi-Fi/internet lost | Local safety and supported patrol remain functional; alert buffering disclosed |
| AIH-INT-011 | Battery low / BMS fault | Safe return if qualified, otherwise controlled stop and alert |
| AIH-INT-012 | Compute overload / thermal limit | Reduce non-critical workload; safe degraded mode; no watchdog loss |
| AIH-INT-013 | Dock misalignment / charger fault | Charging inhibited; fault recorded; no repeated unsafe contact |
| AIH-INT-014 | Emergency stop pressed | Independent hardware path removes drive authority; stopping distance recorded |
| AIH-INT-015 | Power loss during firmware/model update | Recover to known-good signed image or remain safely disabled |
| AIH-INT-016 | User privacy mode / physical shutter closed | Capture hardware inhibit verified; no image persistence |
| AIH-INT-017 | Hybrid mission interrupted by event | Mission state consistent; event evidence and patrol interruption logged |
| AIH-INT-018 | 100 m² and 150 m² floor scenarios | Per-floor coverage/revisit and missed-zone metrics reported separately |

All tests require approved procedures, calibrated instruments, exact hardware/software/model revisions, sample IDs, raw evidence and reviewer sign-off. No threshold is considered approved solely by appearing in this proposed matrix.

## 8. Release decision

**Current decision: HOLD — NOT READY FOR FACTORY PRODUCTION RELEASE OR EU MARKET PLACEMENT.**

The repository has useful requirements, reference geometry, model adapters, deterministic perception logic and software safety boundaries. It does not yet demonstrate an integrated mobile robot, complete AI capability set, physical 360° coverage, 150 m² per-floor operation, verified component BOM/COO, product-level safety, or EU conformity.

The next engineering milestone is a controlled, testable sensor/compute/mobility interface baseline and executable integration skeleton—not a marketing claim or a certification statement.


## 9. Follow-on implementation — sensor ICD, placement and power/thermal scaffolding

Committed after the static audit:
- `config/ai_home_sensor_signal_icd_v1.json`: 28 candidate device/function records, class-specific mandatory interface fields and provenance/ownership/licence gates. All records remain HOLD; no device has been selected.
- `config/ai_home_camera_sensor_placement_v1.json`: candidate five-camera topology and four cliff-sensor locations; physical transforms/FOV/occlusion remain null. No 360° coverage claim.
- `docs/AI_HOME_SENSOR_SIGNAL_ICD_AND_CAMERA_PLACEMENT_V1.0.md`: controlled integration baseline.
- `tools/validate_ai_home_interfaces.py` and `tests/test_ai_home_interface_registers.py`: dependency-free structural/provenance preflight and tests.
- `tools/calc_ai_home_power_thermal.py`, `config/ai_home_power_thermal_budget_v1.json`, and `tests/test_ai_home_power_thermal.py`: explicit-input runtime/power/thermal calculator; null values are rejected rather than guessed.
- `tests/test_ai_home_input_hardening.py`: malformed input regression tests.
- `pui89_perception/indoor.py`: rejects malformed types/numeric values before perception aggregation.
- `src/pui89_home/safety_gate.py`: non-boolean evidence and action flags fail closed.

### Test status after this change

18 new test methods were authored across three files. The pre-existing 31 + new 18 = 49 methods are present by source count. The repository's Python test suite was **not executed** in this environment, and no GitHub Actions workflow was started. Five isolated Python checks of the power/runtime/thermal arithmetic fixture passed; they are not repository test execution.

### Remaining physical/integration blockers

No exact sensor/camera/compute/motor/battery/charger/radio part numbers, vendor datasheets, approved non-China origin evidence, measured electrical interfaces, calibrated camera intrinsics/extrinsics, component CAD, ray-traced FOV, physical blind-zone sweep, measured battery capacity/current, enclosure thermal resistance, runtime test, ROS 2 runtime, simulator, HIL or physical robot evidence is available in this implementation. Factory and EU release remain HOLD.


## 10. Additional AI HOME-specific gaps and physical qualification

A physical test procedure is now committed at `docs/AI_HOME_PHYSICAL_END_TO_END_QUALIFICATION_PLAN_V1.0.md`. It specifies the actual robot tests for full azimuth/height/range coverage, a surveyed 15 × 10 m (150 m²) floor, ground-truth SLAM/navigation, privacy-safe tracking, dynamic prediction, fault injection, docking, resource/thermal/runtime and endurance.

### Missing from the earlier capability list / still required before a real product

- Camera and ranging hardware drivers, sensor-health telemetry and raw timestamp preservation.
- Hardware clock synchronization and measured inter-sensor skew.
- Camera intrinsics/extrinsics, lens distortion, depth metric calibration and uncertainty.
- Multi-camera stitching/fusion and vertical FOV/near-field coverage analysis.
- ROS 2 nodes, lifecycle management, QoS, watchdogs, launch/bring-up, diagnostics and recorded replay.
- Full SLAM: scan/visual-inertial odometry, loop closure, relocalization, pose graph, map persistence and drift/uncertainty evaluation. Current occupancy mapper requires externally supplied pose and is not SLAM.
- Robot-footprint-aware dynamic costmaps, inflation, speed/turning constraints, door/threshold/rug handling and safe recovery.
- Sensor-world-coordinate object tracking, uncertainty-aware prediction, privacy retention controls and event fusion.
- Mission execution state machine, zone-watch, patrol dwell/revisit, interruption/resume, no-go zones, per-floor identity and mission logs.
- Real telemetry collectors for CPU/GPU/RAM/storage/network/bus/frame rate/latency/thermal/battery.
- Dock hardware beacon, alignment sensing, contact detection, charge handshake, BMS/charger interlocks and failed-dock recovery.
- Independent safety hardware: E-stop, motor power removal, cliff/bumper, brake/drive inhibit, battery protections and verified response times.
- Cybersecurity product implementation: secure boot, signed updates, key/credential handling, authenticated local interfaces, encrypted communications/storage, SBOM, vulnerability response and CRA technical file.
- Mechanical product assembly CAD, optical/mechanical mounting, wiring harness, connector retention, IP/environmental protection, acoustic/EMC, cleanability and maintainability.
- Market-specific compliance applicability, technical file, risk assessment, instructions/labels, radio/battery/charger tests, declarations and post-market process.

These gaps are tracked as explicit implementation and evidence requirements, not assumed capabilities. Factory production release and EU/CE remain HOLD; physical 360° and 150 m² remain NOT TESTED; non-China BOM remains NOT VERIFIED.


## 12. Follow-on implementation addendum — 29 December 2026

The following source-level scaffolds were added after the 28 December audit. These updates refine the static findings but do not close any product-level PASS gate.

| Capability | New source | Updated static status | Not delivered / evidence still required |
|---|---|---|---|
| Sensor intake metadata | `src/pui89_home/sensor_gateway.py` | PARTIAL / NOT EXECUTED | Physical drivers, authentication, measured clock sync, calibration and disconnect detection |
| Time alignment | `src/pui89_home/time_alignment.py` | PARTIAL / NOT EXECUTED | Actual clock-offset/drift estimator, calibrated uncertainty and hardware timestamp tests |
| Multimodal evidence assessment | `src/pui89_home/time_alignment.py` | PARTIAL / NOT EXECUTED | Probabilistic fusion, semantic ontology, modality uncertainty, learned association and ground-truth metrics |
| Safety review boundary | `src/pui89_home/fusion_safety_bridge.py` | PARTIAL / NOT EXECUTED | Independent sensor proof, human interface, authenticated sources and full safety case |
| Resource diagnostics | `src/pui89_home/diagnostics.py` | PARTIAL / NOT EXECUTED | Live OS/GPU/battery/motor/radio telemetry, independent hardware watchdog and thermal qualification |

### New authored tests

- Sensor gateway: 17 methods.
- Time alignment/evidence assessment: 20 methods.
- Resource diagnostics: 13 methods.
- Fusion-to-safety review bridge: 10 methods.
- Total new methods: 60. Previous README source inventory: 116 methods across 12 files. Updated documented inventory: 176 methods across 16 files. **All counts are source inspection only; no test execution or pass result is claimed.**

### Release interpretation

The time-alignment module consumes external clock records; it does not synchronize clocks. The fusion module preserves conflicts and abstains; it does not infer semantic equivalence or provide probabilistic sensor fusion. The review bridge can only return a human-review requirement, never execution authority. Resource diagnostics consume supplied samples; they do not collect telemetry or replace an independent watchdog. No GitHub Actions, model inference, simulation, HIL or physical test was run in this wave. Factory, EVT hardware and manufacturing release remain HOLD.


## 13. Follow-on implementation addendum — model provenance, synthetic GT and coverage (29 December 2026)

| Capability | New source | Static status | Still required |
|---|---|---|---|
| Model artifact integrity and sourcing | `src/pui89_home/model_provenance.py` | IMPLEMENTED_UNTESTED | Verify actual model bytes, licence, origin, developer, beneficial control and hosting evidence |
| Synthetic GT schema and geometry | `src/pui89_home/synthetic_ground_truth.py` | IMPLEMENTED_UNTESTED | Deterministic simulator run, asset-rights evidence, geometry-to-label comparison and dataset audit |
| Floor coverage accounting | `src/pui89_home/coverage.py` | IMPLEMENTED_UNTESTED | Surveyed cell map, qualified pose source, mission integration and 100/150 m² simulation/physical tests |

Fifteen model-provenance methods, sixteen coverage methods and fifteen synthetic-GT methods were authored (46 total). Together with the previous 60-method wave and the previous README inventory of 116, the documented source inventory is 222 methods across 19 test files. This remains static source inventory only; tests were not executed.

The model gate does not establish the truth of supplier/legal declarations. The synthetic GT contract does not generate images or validate simulator realism. Coverage accounting does not localize or navigate the robot. No Actions, model download, simulation, HIL or physical test was performed. Product-level PASS, factory release and EU release remain HOLD.


## 14. Sensor calibration/frame transform implementation addendum — 29 December 2026

`src/pui89_home/calibration.py` adds a direct rigid-transform contract and forward/inverse point transform. Static validation covers frame IDs, translation, rotation orthonormality and handedness, residual threshold, approval, evidence reference and validity interval. Fifteen test methods are authored but not executed.

This does not implement camera intrinsic/extrinsic estimation, lens distortion correction, clock sync, multi-hop transform graph, ROS TF integration or physical metrology. Updated documented source inventory: 237 methods across 20 test files (116 previous baseline + 121 authored methods across eight new files). No tests executed; no product-level PASS.
