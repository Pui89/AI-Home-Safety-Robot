# PUI89 Six-Product GPT Test & Validation Audit — 29 Dec 2026

**Status:** PARTIAL EXECUTION / FULL SUITE NOT RUN  
**Audit method:** GitHub recursive tree inspection at pinned refs, source/test inventory, focused GPT-side Python execution.  
**No GitHub Actions were invoked.**

## 1. Scope and pinned source refs

| Product | Repository ref | Commit | Python test-named files | Browser test files |
|---|---|---|---:|---:|
| AI HOME | `feat/master-completeness-control-20261228` | `d15325fd770da64d061214b25e61b592806f2d0b` | 22 | 2 |
| AI NOMAD | `main` | `8f7a1892665fc48097c0ae9b21d283fcc2ea3204` | 8 | 0 |
| Sentinel | `main` | `7d2b4f5f74870f8d13fc13f766d836aed8cbfdf7` | 55 | 0 |
| AI Global SUV | `main` | `787a8494176ac90f39b33ada9a9441d38282e93f` | 8 | 0 |
| Step-Through Scooter | `main` | `69805c65485312631421c953c4083265ccae0df3` | 3 | 0 |
| Coconut Harvest AI | `main` | `b79bd33af2703b0bff1f0133dc50c303de972545` | 97 | 0 |
| **Total** | 6 repositories | pinned above | **193** | **2** |

The companion CSV records every matched path, exact repository ref, commit and execution status. It includes test-named smoke scripts (e.g. optional SAM/SmoLVLM probes) as inventory items; these are not necessarily pytest-discoverable tests and may require optional model/runtime assets.

## 2. Actual GPT-side execution evidence

| Test group | Executed | Passed | Failed | Errors | Evidence interpretation |
|---|---:|---:|---:|---:|---|
| AI HOME evidence-pipeline focused suite (prior GPT run) | 16 | 16 | 0 | 0 | Isolated harness reconstructed from GitHub-readback implementation/test source; not full repo checkout |
| Six-product portfolio policy smoke (this audit) | 9 | 9 | 0 | 0 | Authored bounded-authority/evidence-HOLD contract only; not six product implementations |
| Earlier AI HOME evidence pipeline pre-hardening | 13 | 13 | 0 | 0 | Superseded by focused 16-test run; do not add to 16 |
| **Full six-repository suites** | **NOT RUN** | — | — | — | Exact full checkouts and dependency trees were not available to the GPT execution container; GitHub Actions intentionally not used |

The 9-test portfolio smoke was re-executed in GPT's Python runtime during this audit: 9 tests, 9 passed, 0 failures, 0 errors. It verifies only six policy entries and fail-closed evidence-record handling.

The AI HOME focused 16-test result is carried forward from the preceding GPT execution record. It is not a new execution against the current full branch checkout. No test count from source inventory is represented as a pass count.

## 3. Repository-by-repository coverage map

### AI HOME
22 Python test-named files and 2 browser test assets were found on the selected feature branch. Coverage families include autonomy, calibration, floor coverage, diagnostics, end-to-end evidence pipeline, fusion safety bridge, input hardening, interface registers, mission/checkpoint, model provenance, power/thermal, sensor contracts/gateway, synthetic ground truth, time alignment, invalid action boundaries, vision adapter, indoor perception, safety gate and Shared Core.  
**Executed:** focused evidence pipeline only (16/16 carried forward), portfolio smoke (9/9 current).  
**Not executed:** all 22-file repository suite, browser tests, model inference, ROS 2, simulation, HIL, physical tests.

### AI NOMAD
8 Python test files: core, finite-contract boundaries, side-by-side simulation, shared workflow, shield policy, self-model v1/v2, Shared Core.  
**Executed in this audit:** none.  
**Required next:** run all eight with the repository's exact declared dependencies; inspect simulation fixture coverage and validate mobility, luggage stability, user-supervision and recovery boundaries. Simulation is not physical validation.

### Sentinel
55 Python test-named files across app, evaluation and tests. Coverage includes agentic workflow/stress/fail-closed, autonomy supervisor, benchmark validators, dataset tools, E2E, embodied evaluation, evidence graph, fault monitor, fusion, navigation boundaries, Gazebo world contract, motion policy, open-set, ROS proposal gate, sensor quality, simulation boundary, uncertainty and Shared Core conformance.  
**Executed in this audit:** none.  
**Required next:** run all discoverable tests; separately gate optional SAM/SmoLVLM probes, ROS/Gazebo and external resources. A green unit suite would not establish terrain capability or field safety.

### AI Global SUV
8 Python test files: contracts, energy intelligence, HEV energy simulation, safety, shared contract adapter, Shared Core, SUV workstreams and vehicle intelligence.  
**Executed in this audit:** none.  
**Required next:** run all eight; retain the code's synthetic/simulated labels. No result is vehicle fuel economy, battery qualification, crash, braking, flood-wading or road validation.

### Step-Through Scooter
3 Python test files: unknown-surface G1 boundary, motorcycle risk scenarios and Shared Core.  
**Executed in this audit:** none.  
**Required next:** run all three, then add missing engineering tests for mild-hybrid energy path, braking/stopping, steering stability, water-ingress, thermal, electrical and rider protection. Existing software scenarios are not roadworthiness evidence.

### Coconut Harvest AI
97 Python test-named files spanning app, dataset/provenance, leakage, annotation/GT, maturity model, orchard intelligence, harvest assessment/planning/safety, detector comparison, autonomy, embodied evaluation, ROS proposal gate, simulation, fault monitor and Shared Core.  
**Executed in this audit:** none.  
**Required next:** run all discoverable tests; keep optional model downloads/inference disabled unless model licence, SHA-256, origin, compute and rights gates pass. Synthetic orchard cases do not validate physical cutting, 15–20 m reach, stability, yield or worker safety.

## 4. Cross-product gaps and actions

1. **No full six-repository runtime pass is claimed.** The GPT container could not obtain the complete repository archives; individual GitHub source readback is not a substitute for exact checkout.
2. **No hardware/HIL/ROS2/Gazebo claim.** Those need their respective runtime and test rigs.
3. **No model inference/benchmark claim.** Optional models and weights must pass origin/licence/hash/compute gates before execution.
4. **Shared AI Core:** test conformance, evidence provenance, authority boundaries, timestamps, fault handling and cross-repository compatibility. The 9-test smoke is only a thin portfolio policy guard.
5. **Research:** the canonical 12-topic research register requires a separate per-topic evidence/test manifest for synthetic GT, data rights, leakage, reproducibility and benchmark validity. The 193 product test-named files are not the 12-topic research suite.
6. **Missing coverage must be implemented:** Scooter physical engineering coverage, NOMAD mission/recovery, HOME navigation/tracking/docking and all product-specific hardware/safety acceptance tests.

## 5. Exact next execution procedure

For each repository, obtain a clean checkout of the pinned SHA, record OS/Python/toolchain, install only declared free dependencies, enumerate test collection, run the repository's own suite without Actions, preserve raw stdout/stderr and JUnit/JSON output, rerun failures after fixes, and record commit SHA. Run optional tests in separately labelled groups so missing models/devices do not silently skip. Never convert SKIP/BLOCKED/NOT RUN into PASS.

## 6. Release disposition

**All six product qualification states remain HOLD.** The test inventory is comprehensive against the GitHub trees at the pinned refs, but execution is incomplete. Software focused passes do not authorise physical motion, procurement, manufacturing, road use, harvesting or customer safety claims.
