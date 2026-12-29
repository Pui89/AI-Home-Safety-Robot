# AI HOME Rev X1 — Verification & Test Master Plan V1.0

**Document ID:** P89-AIH-VTP-001  
**Owner:** GPT/PUI89 Verification Engineering  
**Status:** CONTROLLED TEST DESIGN BASELINE — NO PHYSICAL TEST AUTHORISED  
**Date:** 29 December 2026

## 1. Purpose and test authority
GPT/PUI89 defines requirements, test methods, fixtures, instruments, calibration, numeric limits, data forms and acceptance decisions. Factory may execute only approved physical procedures after written authorisation and shall return raw records. No physical prototype currently exists; no physical result is claimed.

## 2. Verification methods
- **I — Inspection:** document, source, configuration or physical feature review.
- **A — Analysis:** reproducible engineering calculation with traceable inputs.
- **S — Simulation:** documented model, assumptions and solver configuration.
- **T — Test:** controlled software, bench or physical test.
Each requirement shall have one or more methods and an evidence ID.

## 3. Master verification matrix
| Req / topic | Method | Procedure outline | Acceptance basis | Current state |
|---|---|---|---|---|
| SYS-001 configuration | I | Compare revision manifest, serial and files | Exact approved Rev X1 configuration | Procedure baseline |
| MEC-001 envelope | I/T | Measure width/depth/height at defined datums with calibrated instrument | 270×320×304 mm owner target; tolerance TBD before test | Limit incomplete |
| MEC-002 mass | T | Weigh complete robot and separately record modules | 4–6 kg target; 10 kg ceiling | Limit known; measurement pending |
| MEC-003 mobility | A/S/T | Review topology, simulate then controlled floor trials | Four-wheel indoor operation within frozen ODD | ODD/limits TBD |
| MEC-004 payload | A/T | Structural, wheel-load, stability and brake analysis before staged load test | No payload claim until approved calculation and test | HOLD |
| SAF-001 no face ID | I/T | Source/model/config scan; attempt prohibited function path | No face-identification capability or enabled dependency | Test design |
| PRI-001 shutter/inhibit | I/T | Inspect opaque barrier and independently interrupt capture path; verify no data stream | Capture physically impossible in privacy-disabled state | Camera decision pending |
| SAF-002 safe state | T | Inject watchdog timeout, stale command, controller loss and sensor fault | Motion request rejected; safe state achieved within derived limit | Limit TBD |
| H-02 braking/E-stop | A/T | Single-fault analysis; controlled stop test with measured speed/load/surface | Stopping envelope derived and approved before test | HOLD |
| ELE-001 power protection | I/A/T | Inspect schematic/ratings; inject defined electrical faults on protected bench | No component rating exceeded; protective device clears fault safely | Parts/limits TBD |
| Battery/charging | I/A/T | Validate pack/BMS/charger compatibility; staged charge/fault/thermal tests | Manufacturer limits and risk-derived margins | Parts/limits TBD |
| Thermal | A/S/T | Worst-case duty and ambient analysis; instrumented soak test | All parts within official limits with justified margin | Parts/ambient TBD |
| CYB-001 provenance | I | Audit hardware/software/model/cloud dependency register | No prohibited origin/control dependency; evidence for each line | HOLD |
| T-01 control security | T | Authentication, replay, authorisation and fuzz tests | Unauthorised/replayed command rejected | Protocol TBD |
| T-03 update recovery | T | Invalid signature, interrupted update, rollback and recovery tests | No untrusted image execution; recoverable safe boot | Mechanism TBD |
| Runtime/service | T | Controlled duty cycle, charge cycles, cleaning and replacement tasks | Target TBD after use-case and power budget freeze | HOLD |

## 4. Test execution controls
Before any physical test:
1. Approved procedure revision and test-specific risk assessment.
2. Identified DUT serial/configuration, firmware/model hashes and BOM revision.
3. Defined setup, environment, load, surface and test sequence.
4. Instrument make/model/serial, calibration status and measurement uncertainty.
5. Operator competence, exclusion zone, emergency stop and abort conditions.
6. Numeric acceptance limits justified before execution.
7. Raw data template, photos/video where appropriate, time stamps and witness.
8. Stop conditions, anomaly recording, retest rules and change control.

No test begins with missing calibration, unknown DUT configuration, open critical hazard or absent acceptance limit.

## 5. Required test families
### 5.1 Software and integration
Unit tests; interface/schema validation; deterministic state-machine tests; invalid/stale message tests; watchdog tests; dependency/licence/SBOM checks; offline boot; no-face-ID audit; privacy-state logic; logging and recovery. Preserve exact commit, environment and test output.

### 5.2 Electrical and battery bench tests
Continuity/polarity; insulation/short checks as applicable to design; current draw by mode; fuse/protection coordination; undervoltage/overcurrent response; connector temperature; BMS fault handling; charger interlock; charge termination; thermal monitoring. Test limits must derive from selected part ratings and applicable safety requirements.

### 5.3 Mechanical and mobility tests
Dimensional inspection; mass and CoG measurement; fastener/joint inspection; wheel load; static stability; controlled slope/threshold trials; turning; stopping distance; obstacle/contact; wheel entrapment; guard access; manual recovery; repeated start/stop. ODD and numeric limits must be frozen first.

### 5.4 Sensor, privacy and AI tests
Calibration and repeatability; detection performance across defined scenarios; false positive/negative analysis; degraded/occluded sensor behaviour; timestamp and data integrity; camera shutter/inhibit; no capture in privacy-disabled state; offline behavior; no face identification. AI metrics and acceptance thresholds must be defined against the actual intended use case and dataset before testing.

### 5.5 Cybersecurity tests
Authentication and authorisation; replay/spoofing; malformed input; network loss; debug-port audit; secure update/signature; rollback and interrupted update; secret scan; dependency vulnerability review; data egress and retention audit.

## 6. Data and reporting templates
For each test record: Test ID; requirement IDs; procedure revision; date/time; DUT serial; BOM/firmware/model hashes; operator; environment; equipment and calibration; setup; raw readings/files; deviations; pass/fail/inconclusive; uncertainty; reviewer; NCR/ECN links. Never overwrite failed or inconclusive results.

## 7. Acceptance logic
A requirement passes only when its defined method is completed on the correct configuration and evidence meets the pre-approved criterion. Simulation/software success cannot replace physical verification. A failed critical safety/provenance item blocks G2/G3/G4/G5 as applicable. Final acceptance requires all mandatory requirements passed, all deviations dispositioned, open residual risks explicitly accepted by Founder, and complete as-built traceability.

## 8. Current evidence and limitation
Previously recorded software/CAD tests are limited to their stated scopes in the Automated Test Report. They do not establish component fit, physical safety, battery safety, mobility, AI performance, cybersecurity penetration resistance, certification or production readiness. No physical tests have been performed.

## 9. Release
This plan is a test-design baseline only. It does not authorise factory testing or manufacture. All physical tests remain pending prototype, approved procedures, calibrated equipment and separate written approval.
