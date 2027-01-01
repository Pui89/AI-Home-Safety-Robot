# AI HOME — Functional Completion Matrix

**Date:** 31 December 2026  
**Branch:** `feature/ai-home-functional-core-20261231`  
**Scope:** Software-side functional foundations and requirements traceability.  
**Gate:** PRE-EVT / NOT READY FOR EVT / NOT FOR MANUFACTURE.

## Status definitions

- **Requirement Confirmed:** the product requirement is documented; not proof of implementation.
- **Software Implemented:** a code path exists. This may be a deterministic reference implementation using synthetic inputs, not a live model or sensor driver.
- **Hardware Integrated:** exact approved hardware is physically installed and connected.
- **Verified:** repeatable tests have passed for the stated scope. Software tests do not constitute physical verification.

## This implementation increment

The new dependency-free `src/pui89_home/functional_core.py` provides:
1. Typed observation records with timestamp, unit, source, provenance, calibration, health and freshness checks.
2. Fail-closed rejection of malformed, stale, future-dated, unhealthy, uncalibrated physical-sensor and out-of-range readings.
3. Configured-threshold advisory evaluation; no unreviewed default hazard thresholds.
4. Sensor corroboration only for distinct sensor IDs in the same zone and time window.
5. Fail-closed camera permission model requiring owner permission, confirmed manual shutter-open state, healthy state sensing and independent hardware capture-inhibit release.
6. Separate microphone state; no software/remote shutter actuation; no persistent camera recording permission.
7. Thai/English human-review alert payload generation. It does not send phone notifications.
8. Metadata-only JSONL event append with SHA-256 previous-record chaining. This is not encrypted storage and is not tamper-proof against an attacker able to rewrite the file.

## Completion matrix

| Function / subsystem | Requirement Confirmed | Software Implemented | Hardware Integrated | Verified |
|---|---|---|---|---|
| Observation schema, timestamp, unit and provenance validation | Yes | Yes — functional core | No | Software unit tests only |
| Sensor health, stale/future data and calibration rejection | Yes | Yes — functional core | No | Software unit tests only |
| Water-leak event advisory | Yes | Yes — simulated boolean input only | No | Synthetic tests only |
| Temperature / humidity threshold advisory | Yes | Yes — configured thresholds only | No | Synthetic tests only |
| Smoke / CO / gas sensor alert forwarding | Yes | Yes — advisory input only | No | Synthetic tests only |
| Vibration anomaly threshold | Yes | Yes — configured threshold only | No | Synthetic tests only |
| Multi-sensor corroboration | Yes | Yes — timestamp/zone/sensor-ID logic | No | Synthetic tests only |
| Live camera person/object detection | Yes | Partial — existing frame decision layer only; no live camera | No | Synthetic frame tests only |
| Crack / moisture-mark visual screening | Research requirement | No validated implementation | No | Not verified |
| Door/window entry sensors | Yes | No live adapter | No | Not verified |
| Audio event classification | Yes | No validated audio model/adapter | No | Not verified |
| Fall-like event / prolonged inactivity | Yes | No validated implementation | No | Not verified |
| Child/pet risk-zone awareness | Yes | Partial — object labels in existing frame decision layer; no validated risk-zone system | No | Synthetic frame tests only |
| Human-reviewed bilingual alert content | Yes | Yes — payload generation | No | Software unit tests only |
| Phone push/SMS delivery | Yes | No transport configured | No | Not verified |
| Metadata event history | Yes | Yes — local JSONL helper | No | Software unit tests only |
| Camera privacy policy gate | Yes | Yes — software gate only | No | Software unit tests only |
| Physical shutter and independent hardware capture inhibit | Yes | Interface logic only | No | Physical verification not run |
| Indoor mapping/localization and obstacle decision | Yes | Partial — existing perception decision layer | No | Synthetic frame tests only |
| Motor drive, E-stop and independent motor disable | Yes | Safety requirements only | No | Not implemented / not tested |
| Docking and automatic charging | Yes | No | No | Not verified |
| Battery/BMS health and charging protection | Yes | Interface requirements only | No | Not verified |
| Local console and household network | Yes | Architecture/specification only | No | Not verified |
| Offline operation and fault recovery | Yes | Partial policy/reference logic only | No | Hardware/network-loss verification not run |

## Test evidence for this increment

- New functional-core tests: 33 tests; executed locally with Python standard library.
- Result after correcting a timestamp comparison defect found by the first test run: **33/33 PASS**.
- The first run was 21/33 PASS with 12 errors; the defect was corrected and the entire new test module was rerun successfully.
- No GitHub Actions run was started in this increment. Do not infer a GitHub CI PASS from the local result.
- Existing repository baseline recorded in the 29 December Pre-EVT Gate Review: 44/44 prior unit tests PASS. That historical result is not a rerun of the current branch.

## Remaining holds / release boundaries

- No exact MPN, manufacturer datasheet, manufacturing site, country of origin or ownership evidence has been approved for any sensor, motor, battery, BMS, charger, compute or controller.
- No live sensor drivers, camera feed, microphone feed, phone-notification transport, motor control, docking control or physical event capture is integrated.
- No camera shutter, hardware capture inhibit, E-stop, motor-disable, BMS or charging system has passed a physical test.
- No physical prototype, EVT, DVT, PVT, regulatory certification or manufacturing release is claimed.
- AI HOME must not autonomously operate locks, breakers, valves, appliances, certified alarms or emergency systems.
- Certified smoke, fire, CO, gas and electrical protections remain independent and primary.

**Decision:** Software functional foundations are expanded and locally unit-tested. Hardware integration and physical verification remain HOLD. The matrix does not claim that all AI HOME product functions are complete or that Prototype 1 is ready to build.


## Fast-track gap audit — 31 December 2026 (branch inspection)

This audit supersedes any interpretation that the six remaining subsystems below are complete merely because a software contract or synthetic unit test exists.

| Remaining subsystem | Verified software evidence in this branch | Missing implementation / evidence | Current gate |
|---|---|---|---|
| Live camera / microphone | Existing perception decision logic and opt-in vision adapter contracts; camera privacy gate in functional core | No live camera capture driver, microphone capture driver, device permissions, stream lifecycle, physical shutter feedback or end-to-end privacy test | HOLD — no live I/O |
| Fall / audio event models | Existing OWLv2/DPT adapter is an optional visual proposal adapter; proposals remain human-review-only | No validated fall model, no audio classifier/model, no representative validated dataset, no sensitivity/specificity or false-alarm evaluation, no live audio pipeline | HOLD — model not validated |
| Phone notification delivery | Bilingual alert payload generation with explicit NOT_SENT status | No configured push/SMS provider, credentials, device registration, delivery receipts, retry/backoff, offline queue or end-to-end delivery test | HOLD — payload only |
| Navigation / motor / E-stop | Existing indoor perception can request SAFE_HOLD; safety gate blocks motor/actuator execution | No localization/mapping integration, planner/controller, motor driver, independent hardware E-stop, power-cut path, encoder feedback or physical stopping-distance test | HOLD — no actuator hardware |
| Docking / battery / BMS | Battery voltage/temperature observation names exist in the data contract | No exact approved cell/pack/BMS/charger MPN, datasheets, supplier COO/control evidence, charging protocol, dock alignment/control, thermal/current protection integration or abuse/charging tests | HOLD — no approved parts or hardware |
| Physical shutter / hardware capture inhibit | Software privacy gate fails closed unless owner permission, manual shutter-open state, healthy state sensing and inhibit-release state are all true | No physical shutter, independent electrical capture-inhibit circuit, tamper/fault response or test evidence proving the camera cannot capture while inhibited | HOLD — physical test required |

### Additional gaps found in the existing completion matrix

- Door/window sensors have no live adapter.
- Crack/moisture-mark visual screening has no validated implementation.
- Child/pet risk-zone awareness is only a partial label-level proposal, not a validated zone-risk system.
- Prolonged-inactivity logic is not implemented or validated.
- Local console / household network and offline recovery remain architecture or partial-policy work, not integrated functions.
- No exact approved MPN, manufacturer datasheet, COO and ownership/control evidence exists for the listed sensors, compute, motors, battery, BMS or charger. Apply ZCOR-6: unknown origin/control remains HOLD; do not substitute an unverified source.

### Test execution evidence boundary

- The branch contains 10 test modules under `tests/`; the full workflow command is `PYTHONPATH=src:pui89_models python -m unittest discover -s tests -v`, followed by compileall.
- The existing workflow is configured for push to `main`, pull requests targeting `main`, and manual dispatch. It is not configured to run on pushes to this feature branch.
- Branch Actions history inspected for this audit returned zero workflow runs. No GitHub Actions PASS is claimed.
- A local full-suite rerun could not be performed in this execution environment because the repository could not be cloned (network name resolution to github.com failed). The earlier 33/33 functional-core result is the prior local test evidence only; it is not a fresh run of the complete branch test suite.
- Do not spend Actions quota or change workflow triggers merely to manufacture a green badge. Prefer a local full-suite run against the exact branch snapshot when a local repository checkout is available; use GitHub Actions only when quota and explicit execution constraints permit.

### Fast-track release decision

**Software foundations: PARTIAL. Six requested subsystems: 0/6 integration-verified. Physical verification: 0/6.** This is not a claim that all six have no software logic; it means none has the required live integration and/or physical evidence to be marked PASS. Prototype 1, EVT, DVT, PVT and Manufacturing Release remain HOLD. No factory build, purchase, supplier commitment or powered hardware test is authorized by this audit.


## Fast-track increment 2 — deterministic event-rule contracts (31 December 2026)

Added:
- `src/pui89_home/event_rules.py`: deterministic multi-cue fall-like motion candidate rule (simulation input only), prolonged-inactivity candidate rule (requires confirmed occupancy), door/window contact-state interpretation, and a fail-closed audio-model evidence gate.
- `tests/test_event_rules.py`: 13 targeted tests.
- `docs/AI_HOME_EVENT_RULES_FAST_TRACK_2026-12-31.md`: scope, evidence boundaries and remaining holds.

**Targeted local verification:** 13/13 tests passed with Python standard-library `unittest` against the exact authored module/test contents staged in an isolated temporary test package. This is targeted test evidence, not a complete repository suite run and not GitHub Actions CI. No repository clone or exact full-branch checkout was available for a full-suite run.

**Important interpretation:** the fall-like rule is not a validated fall-detection AI model. The audio code is only an evidence/permission contract; it does not capture audio or run a classifier. Door/window logic has no live sensor driver. The new rules reject physical fall-window input because physical sensor provenance/calibration is not integrated into this contract.

| Function | Updated software status | Integration / physical status |
|---|---|---|
| Fall-like motion | Deterministic simulation rule implemented; 4 targeted tests pass | NOT a validated model; no IMU driver or physical test |
| Prolonged inactivity | Configurable candidate rule implemented; 3 targeted tests pass | Occupancy source and field threshold not validated |
| Door/window contact | Contact-state contract implemented; 2 targeted tests pass | No live contact-sensor adapter or physical test |
| Audio event | Permission/model-evidence gate implemented; 4 targeted tests pass | No audio capture, model, dataset validation or classifier |
| Live camera / microphone | No change | HOLD — no live I/O |
| Phone notification delivery | No change; alert payload only | HOLD — no transport or delivery receipts |
| Navigation / motor / E-stop | No change | HOLD — no actuator hardware / physical safety tests |
| Docking / battery / BMS | No change | HOLD — no approved parts / integration / physical tests |
| Physical shutter / hardware capture inhibit | No change; software gate only | HOLD — no physical verification |

**Gate remains:** PRE-EVT / NOT READY FOR EVT / NOT FOR MANUFACTURE. No hardware PASS, model validation, full-suite PASS, CI PASS, EVT, DVT, PVT or manufacturing release is claimed. The six subsystems remain 0/6 integration-verified and 0/6 physically verified.


## Fast-track increment 3 — delivery, navigation and battery contracts (31 December 2026)

Added on this feature branch:
- `src/pui89_home/runtime_contracts.py`: notification delivery state/retry contract (including offline queue state and bounded exponential backoff), navigation fail-safe readiness gate, and battery/BMS/charging precondition gate.
- `tests/test_runtime_contracts.py`: deterministic standard-library tests for success, failure, invalid evidence and fail-closed paths.

Important scope boundary:
- Delivery logic does not persist a queue, contact a provider, send SMS/push, or receive real delivery receipts. It defines the state/retry contract only; provider integration remains HOLD.
- Navigation logic never authorizes a motor command. Any missing/stale sensor, localization, obstacle, E-stop, independent motor-disable, battery, communications or operator-enable evidence forces SAFE_HOLD. A positive software result is only READY_FOR_HUMAN_ENABLE.
- Battery logic requires explicit engineering limits and checks telemetry freshness, BMS state/fault, voltage, temperature, current, SOC, dock and charger interlock. It never enables charging. Exact pack/BMS/charger MPN, manufacturer limits, provenance and physical validation remain required.

### Test execution plan

The dependency-free full-suite workflow now also runs on pushes to this feature branch, in addition to main, pull requests to main and manual dispatch. This repository is public and the workflow uses GitHub-hosted standard Ubuntu runners. The workflow result for the resulting commit is the required full-suite evidence; GitHub Actions run #232 on exact source commit `d2c366199507f34171cc0904b0d3a64a988b74b5` completed successfully: **125/125 full repository unit tests PASS**, followed by successful `compileall` across `src`, `pui89_models`, `tools` and `tests`. This is software-suite evidence only; it does not establish live integration or physical verification.

### Updated status

| Area | Software contract | Live integration | Physical verification |
|---|---|---|---|
| Notification/offline delivery | Implemented state and retry contract | No transport, persistence or delivery receipt | Not applicable until hardware/app integration |
| Navigation safety | Implemented fail-closed readiness gate | No localization/controller/motor adapter | No E-stop, motor-disable or stopping-distance test |
| Battery/BMS/charging | Implemented explicit-limit validation gate | No approved pack/BMS/charger or live telemetry | No charging, thermal, current or abuse tests |

The overall gate remains **PRE-EVT / NOT READY FOR EVT / NOT FOR MANUFACTURE**. No hardware PASS or manufacturing authorization is claimed.


### Exact-head CI evidence — 31 December 2026

- Tested source commit: `d2c366199507f34171cc0904b0d3a64a988b74b5`
- Workflow run: [AI HOME Full Unit Test Suite #232](https://github.com/Pui89/AI-Home-Safety-Robot/actions/runs/52995555690)
- Result: **125 tests — PASS**; full source/model/tool/test compile step — **PASS**.
- Runner checked out the exact feature-branch commit listed above. No third-party Python packages were installed by this workflow.
- This does not change any hardware, model-validation, supplier-provenance or regulatory HOLD.


## Fast-track increment 4 — persistent local notification outbox and exact-head regression (31 December 2026)

Added:
- `src/pui89_home/delivery_outbox.py`: standard-library SQLite outbox with durable local storage, idempotency-key conflict protection, due-time listing, offline queue state, retry scheduling, delivery receipt state and dead-letter handling.
- `tests/test_delivery_outbox.py`: persistence/reopen, idempotency, retry timing, receipt, permanent failure, allowlist, sensitive-field rejection, bounds and in-memory test coverage.

The outbox is local storage only. It does not send push/SMS, has no provider adapter or credentials, and does not establish actual delivery. It is not encrypted; operating-system access controls, encryption-at-rest, retention/deletion and storage-failure recovery remain open security requirements. Payload validation uses a restricted allowlist and bounds nested evidence identifiers and text fields.

### Exact-head full regression evidence

- Source commit: `c1c2b74b55a70da942bc417fea93a0a5a368eefc`
- GitHub Actions run: [AI HOME Full Unit Test Suite #254](https://github.com/Pui89/AI-Home-Safety-Robot/actions/runs/52996709675)
- Full repository suite: **142/142 PASS**.
- Compile step: `python -m compileall -q src pui89_models tools tests` — **PASS**.
- The first run of the new outbox exposed one retry-backoff off-by-one defect (139/140 passed). The defect was corrected; the corrected exact-head run #240 passed all 142 tests. The earlier failing run is retained as evidence of the fix process, not hidden.

This is software regression evidence only. Live delivery, camera/microphone, model validation, network integration, motor/charging hardware, physical privacy controls, supplier provenance and product certification remain separate HOLD gates.


## Fast-track increment 5 — software-only integrity/privacy/network contracts

See `docs/AI_HOME_SOFTWARE_TRACEABILITY_FAST_TRACK_2026-12-31.md` for requirement-to-test mapping and limits. No live network, sensor, camera, microphone or physical privacy-control integration is claimed.


## Exact latest full regression — 31 December 2026

- Exact source commit: `08cbab0074376d3f37534a80a331a3b36e88ecbe`.
- GitHub Actions [run #260](https://github.com/Pui89/AI-Home-Safety-Robot/actions/runs/52997663083).
- Full repository suite: **171/171 PASS**.
- `python -m compileall -q src pui89_models tools tests`: **PASS**.
- The additional 29 tests cover event-history integrity, household-network admission/replay, privacy controls and corrupt SQLite fail-closed behavior.
- No live integration or physical verification is implied.


## Verification update — 1 January 2027

Latest exact-head CI at commit `61e83a6d4a13e5369e7944443a7e4fb863c62456`: GitHub Actions #348 passed 187 full repository tests and compileall. The result covers software contracts only. Live sensor/actuator integration, camera/microphone physical interlocks, model validation, notification transport, network cryptography/E2E, CAD/BOM/FEA, ZCOR-6 and regulatory gates remain HOLD.


## Exact-head software verification — 1 January 2027 (supersedes earlier CI count)

- Verified commit: `4f2976d506b3eca7ab4005b6188faf42eea325f3`.
- GitHub Actions [#408](https://github.com/Pui89/AI-Home-Safety-Robot/actions/runs/53016517531): **198/198 repository tests PASS**; `python -m compileall -q src pui89_models tools tests` — **PASS**.
- The immediately preceding exact-head run #407 at `79e6219526fda707b75554d4a282ede1484e2ecc` failed with 8 NameErrors caused by a missing test import. The import was corrected and the complete suite rerun; the failure and correction are retained in the Gap Closure Register.
- Software retry-backoff edge case now has regression coverage. This does not validate an actual provider, phone, physical storage medium or power-loss recovery.
- All hardware integration and physical verification rows remain **No / HOLD** until actual approved devices and test evidence exist. Model-validation, privacy data-flow, cryptographic E2E, CAD/BOM/FEA, supplier ZCOR-6 and regulatory review remain HOLD.


## Latest functional completion update — 1 January 2027

| Function area | Software status after Fast Track increment 6 | Integration / physical status |
|---|---|---|
| Privacy metadata contract | Hardened normalized sensitive-key rejection, flat evidence IDs, bounded values and email-value rejection; strict Boolean camera/microphone control contracts | HOLD — no inspection of live buffers, caches, crash dumps, OS permissions, backups, physical shutter circuit or microphone mute |
| Event-history persistence | Recursive normalized key checks, email-shaped value rejection, hash-chain verification before append | HOLD — no encryption, fsync guarantee, multi-process locking, physical storage or privileged-attacker tamper resistance |
| Notification outbox | SQLite queue, idempotency, retry/dead-letter state, explicit item deletion and caller-cutoff retention purge; rollback tests | HOLD — no provider/phone transport or delivery receipts; logical deletion is not secure erasure; real device disk-full/power-loss/permission tests absent |
| Requirement traceability | Exact test-function references for all 13 requirements; automated existence/resolution audit and pinned dependency-free CI workflow audit | Partial — software mapping verified; independent engineering review and physical evidence remain required |

### Exact-head verification

- Commit: `5251d553b61610e494c8ab06a20113f986ab1afa`.
- GitHub Actions [#455](https://github.com/Pui89/AI-Home-Safety-Robot/actions/runs/53018018408): **209/209 repository tests PASS**; `python -m compileall -q src pui89_models tools tests` — **PASS**.
- Failed intermediate runs #434, #439, #443, #448 and #450 remain part of the evidence trail; fixes were applied and the complete suite passed on #455.
- All other live/physical/model/CAD/supplier/regulatory gates remain HOLD. Overall product status remains **PRE-EVT / NOT READY FOR EVT / NOT FOR MANUFACTURE**.


## Exact-head robustness increment — 1 January 2027

- Baseline verified before this increment: commit `6cdb9c6a869d2bf20869bcf68034c555e123933c`, GitHub Actions [#460](https://github.com/Pui89/AI-Home-Safety-Robot/actions/runs/53018219709): **209/209 tests PASS** and full source/tools/models/tests `compileall` PASS.
- New review finding: converting arbitrarily large Python integers to float could raise `OverflowError` at numeric validation boundaries instead of returning a fail-closed invalid-evidence result.
- Implemented safe finite-number guards in functional core, event rules and runtime contracts; added regression tests for observation values, policy/threshold values, motion values/thresholds, retry delays and battery telemetry.
- This increment is implemented but **NOT YET CI-VERIFIED** until a full test and compile run succeeds on its resulting exact commit. Do not treat the new tests as PASS before that run.
- Physical, live-integration, model-validation, CAD/BOM/FEA, supplier ZCOR-6 and regulatory gates remain HOLD. Overall release remains PRE-EVT / NOT READY FOR EVT / NOT FOR MANUFACTURE.


## 2027-01-01 software hardening increment — delivery outbox scheduling

- Enforced the persisted `next_attempt_at` gate inside `record_attempt`; direct callers can no longer bypass `list_due` and trigger delivery attempts before the initial enqueue time or retry backoff expiry.
- Added regression tests for early initial attempts and early retries, including assertions that attempt count, state, and scheduled retry timestamp remain unchanged after rejection.
- Earlier same-branch increment also bounded persisted epoch timestamps and retry-state integer values to SQLite's signed 64-bit storage range, with overflow/transaction-safety tests.
- **Verification status: pending full CI on the current branch HEAD.** Do not treat this increment as PASS until the exact-head unit suite and compile check complete successfully.
- This is software-only contract hardening. Provider delivery, process-level concurrency/fault injection, encrypted storage, OS permissions, retention policy, physical interlocks, and hardware validation remain open gates.


## 2027-01-01 outbox state-integrity hardening

- `record_attempt` now rejects any persisted state outside the explicit QUEUED_OFFLINE / RETRY_WAIT / DELIVERED / DEAD_LETTER state machine; an unknown/corrupted state fails closed before transport-result evaluation or mutation.
- Delivery attempt API now applies the same 200-character idempotency-key bound as enqueue.
- Added regression tests proving corrupted states cannot be converted to DELIVERED even when a caller supplies a positive receipt, and oversized keys are rejected.
- Verification for this increment: pending exact-HEAD full unit suite and compileall. Earlier Actions #505 succeeded on the previous HEAD only; do not extend that PASS to these changes.
- This remains a local SQLite contract only; no provider delivery, encrypted storage, process-level concurrency/fault-injection proof, or physical device validation is claimed.


## 2027-01-01 household-network privacy normalization hardening

- Nested household-network metadata keys are now normalized with Unicode NFKC, case-folding and alphanumeric filtering before sensitive-key matching. This closes separator and full-width Unicode alias bypasses in nested keys.
- Nested string values that match the email-address pattern are rejected, complementing the existing length/type/depth bounds.
- Regression tests cover `e-mail`, full-width `Ｅｍａｉｌ`, full-width face-embedding aliases, and email-shaped nested values.
- Verification: this increment is included in the subsequent Actions #560 code/test run, which passed 222 unit tests and compileall on code/test commit `7a14db8605ed3ac9e8fef67eb1e713e35908a682`; see the following nested metadata bounds section for the exact verification boundary.
- This remains a pure admission contract; it does not implement TLS, certificate verification, cryptographic device identity, sockets, or cross-device replay-state persistence.


## 2027-01-01 household-network nested metadata bounds

- Extended nested household-network metadata validation to reject mappings with more than 100 entries and keys longer than 128 characters. This bounds object fan-out and key size before canonical JSON hashing.
- Added regression coverage for a 101-entry nested mapping and a 129-character nested key; both must be rejected as `payload_contains_sensitive_or_unbounded_nested_value`.
- Verification: Actions #560 completed successfully on code/test commit `7a14db8605ed3ac9e8fef67eb1e713e35908a682`: 222 unit tests passed and `python -m compileall -q src pui89_models tools tests` passed. The subsequent `c7e517a9b32d057e31f5db77325b21031ea274c1` commit changed documentation only; CI was not rerun on that documentation-only HEAD. The earlier #528 failure was caused by the malformed escaped-newline source line, which has since been corrected.
- Scope remains software-only. This does not implement transport/TLS, cryptographic peer validation, cross-process replay persistence, or physical hardware validation.


## 2027-01-01 GPT-first cross-module validation hardening

- Event history now limits each mapping and list to 100 entries, keys to 128 characters, text values to 1,024 characters, integer values to signed 64-bit range, and total recursive metadata nodes to 10,000; non-finite floats are rejected before canonical serialization.
- Household-network admission now applies a shared recursive node budget and validates field-specific types. Alert IDs and evidence IDs must be bounded identifiers; evidence IDs cannot be arbitrary mappings, whitespace-bearing strings, email addresses or overlong values. Optional text fields are bounded and type-checked. Sensitive-key coverage includes email/phone aliases, IP/MAC, latitude/longitude and serial identifiers.
- Local notification outbox evidence IDs now use the same strict bounded identifier shape rather than accepting arbitrary strings up to 200 characters.
- Sensor observations now reject receive timestamps beyond the configured future clock-skew allowance, independently of observed-time validation.
- Added regression tests for event-history fan-out/key/node budgets, malformed network payload field types and evidence identifiers, outbox evidence identifier injection, and future receive timestamps.
- Verification: implementation and tests are committed together for one exact-head full CI run; no PASS is claimed until that run completes.
- These are software contract improvements only. Single-writer event-history limitation, no fsync durability guarantee, no real TLS/cryptographic peer validation, no provider notification transport, and all physical sensor/privacy/safety gates remain open.


## 2027-01-01 strict safety-gate and model-score bounds

- The safety proposal gate now requires literal Boolean values for both action flags and all seven evidence flags. Truthy/falsy non-Boolean values cannot satisfy evidence or action controls; malformed action flags are BLOCKED and malformed evidence remains HOLD.
- Audio-model evidence now rejects score mappings with more than 100 classes and class names longer than 128 characters, in addition to existing finite [0,1] score checks and capture-authorization requirements.
- Added regression tests for integer/string substitutes in safety action/evidence flags and oversized audio class-score mappings/labels.
- Verification: included in the same consolidated exact-head CI run as the cross-module metadata/timestamp changes; no PASS is claimed before workflow completion.
- No validated audio model, live microphone, physical safety circuit, actuator, motor, or certified alarm is implemented by these software contracts.


## 2027-01-01 strict perception and local model-adapter input validation

- Indoor perception now rejects invalid frame objects into an explicit SAFE_HOLD result, requires literal Boolean camera availability, validates bounded frame identifiers, rejects Boolean/non-numeric timing and localization values, and bounds detections to 100 candidates.
- Candidate detections now require the expected data type, bounded non-empty label/source strings, four finite non-Boolean normalized box coordinates, finite non-Boolean confidence, and a valid optional distance. Invalid candidates fail closed to SAFE_HOLD.
- The opt-in local vision adapter now requires a literal Boolean download flag, finite non-Boolean threshold in [0,1], 1–100 bounded non-empty text labels, and a valid positive integer image size before importing the model runtime.
- Added regression tests for malformed frames, truthy non-Boolean camera state, Boolean numeric fields, invalid detections, oversized detection collections, malformed thresholds, label bounds, download flag type and image shape.
- Verification: these changes are included in the consolidated full CI run; no PASS is claimed until the exact-head workflow completes.
- The model adapter remains opt-in and local-cache-only by default. No model weights are downloaded, no hosted inference is used, and no model accuracy or safety capability is claimed. Physical perception, localization, calibration, and obstacle-distance validation remain HOLD.


## 2027-01-01 GPT-first correction after Actions #584

- Actions #584 on commit `4479595c7494104503bde8db580a5cf2272435d2` ran 240 tests and failed with 1 assertion failure plus 8 errors. Log review isolated two causes: the opt-in vision adapter referenced `math` and `itertools.islice` without importing them; the event-history fan-out fixture used the same literal dictionary key repeatedly, so its supposed 101-entry mapping actually contained one entry.
- Corrected the imports and the fixture to use 101 distinct keys. The event-history validator additionally rejects UTF-8 encoded keys exceeding 128 bytes, and tests both the validator directly and the append API for mapping fan-out and key limits.
- Added a generator-consumption test proving label validation stops after 101 yielded items rather than exhausting an unbounded iterable.
- GPT-side targeted checks passed for finite-number rejection (including huge integers), mapping fan-out, ASCII/UTF-8 key bounds and bounded generator consumption. The full repository suite was not runnable in the GPT local environment because GitHub source checkout/network access was unavailable; a new exact-head GitHub run is still required before any full-suite PASS claim.
- Expected suite size is 241 tests before that run; compileall and all other tests remain unverified on the corrected commit.


## 2027-01-01 corrected exact-head verification — Actions #596

- Corrected source/test commit: `a6478553b1940e6c41253550a3711b0e4fbfb2c2`.
- GitHub Actions #596 completed successfully on that exact commit: **241 unit tests passed** (`python -m unittest discover -s tests -v`) and **Python compileall passed** (`python -m compileall -q src pui89_models tools tests`). Job: `164455981229`.
- This supersedes the failed #584 run on its earlier commit. The final documentation-only follow-up does not alter source or tests; CI was not rerun for that documentation-only commit.
- Verification remains software-only and does not change physical EVT, manufacturing, safety certification, sensor calibration, model validation or ZCOR-6 supplier evidence status.
