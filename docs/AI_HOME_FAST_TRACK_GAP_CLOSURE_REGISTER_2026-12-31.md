# AI HOME Fast-Track Gap Closure Register — 31 December 2026

**Canonical branch:** `feature/ai-home-functional-core-20261231`  
**Product gate:** PRE-EVT / NOT READY FOR EVT / NOT FOR MANUFACTURE  
**Authority:** Product requirements remain proposed until implementation and evidence are reviewed. This register does not convert physical requirements into software PASS.

## Scope audit

The register is based on the current `docs/PRODUCT_REQUIREMENTS.md`, `docs/SYSTEM_ARCHITECTURE.md`, sensor integration, privacy, safety/cybersecurity, indoor perception, offline-independence and verification plans. It supersedes the older 24-row matrix as a complete product requirement count: the 24 entries are only a tracking snapshot, not an exhaustive feature registry.

| Requirement | Software evidence in branch | Remaining evidence / closure condition | Gate |
|---|---|---|---|
| HOME-REQ-001 observation provenance | Functional core schema and validation tests | Approved physical sensor MPNs, calibration certificates and driver integration | HOLD |
| HOME-REQ-002 uncertainty and bad inputs | Fail-closed validators, event rules, safety gate | Live sensor fault injection and conflicting-source trials | Partial |
| HOME-REQ-003 observed vs inference vs recommendation | Finding/alert payload distinguishes possible event and human review | Full UI/report evidence-link and uncertainty tests | HOLD |
| HOME-REQ-004 human authority / no direct actuation | Safety gate and navigation gate never authorize commands | API/interface architecture audit and hardware separation inspection | Partial |
| HOME-REQ-005 safe stop/hold | Navigation gate forces SAFE_HOLD on missing evidence | Localization/controller integration, independent E-stop, motor disable and stopping-distance tests | HOLD |
| HOME-REQ-006 certified life-safety independence | Documentation boundary; no control API | Architecture and physical wiring inspection; independent certified devices | HOLD |
| HOME-REQ-007 privacy/data minimization | Camera permission contract; media-key rejection in event log/outbox | Data-flow, retention, access/deletion, cache/crash/log and filesystem tests | HOLD |
| HOME-REQ-008 traceability/licensing | Pinned GitHub Actions actions; dependency-free unit workflow | Full model/asset/dependency inventory, licences and COO/control evidence | HOLD |
| HOME-REQ-009 sensing validation | Thresholds require explicit configuration; audio/fall evidence gates | Per-sensor calibration, ground truth, validation metrics and limitations | HOLD |
| HOME-REQ-010 failure and recovery | Offline queue state, bounded retry, SAFE_HOLD, fail-closed data gates | Process/power-loss, storage-full, filesystem-corruption, live network recovery tests | Partial |
| HOME-REQ-011 physical shutter/inhibit | Software gate requires manual shutter and independent inhibit confirmation | Physical opaque shutter, mechanical indicator, independent electrical inhibit, fault/power-cycle/override tests | HOLD |
| HOME-REQ-012 no persistent raw media | Event log/outbox accept metadata only | Inspect camera buffers, caches, crash dumps, backups and retention/deletion | HOLD |
| HOME-REQ-013 separate camera/mic controls | Separate camera/microphone state in software contract | Independent physical input/mute and UI tests | Partial |

## Newly added software closure in this increment

- `src/pui89_home/delivery_outbox.py`: SQLite standard-library local notification outbox with idempotency, due-time listing, offline queue preservation, retry scheduling, delivery-receipt state and dead-letter handling.
- `tests/test_delivery_outbox.py`: storage persistence, idempotency, retry timing, delivery state, privacy allowlist and fail-closed tests.

The outbox stores only a restricted alert metadata allowlist. It rejects raw media and identity/credential fields. It is **not encrypted**, has no OS-level permission management, no push/SMS provider, no device registration, and no actual transport. The outbox cannot claim a notification was delivered without an explicit provider receipt supplied by a future adapter. No provider adapter is implemented or authorized.

## Full repository test gate

The dependency-free full-suite workflow runs:
`PYTHONPATH=src:pui89_models python -m unittest discover -s tests -v`
followed by:
`python -m compileall -q src pui89_models tools tests`.

The new outbox was tested on exact source commit `c1c2b74b55a70da942bc417fea93a0a5a368eefc`: GitHub Actions run [#254](https://github.com/Pui89/AI-Home-Safety-Robot/actions/runs/52996709675) passed **142/142 full repository tests**, followed by successful compileall. An initial run exposed a retry-delay off-by-one defect; it was fixed and the corrected exact-head run passed.

## Remaining release blockers — no software-only substitution

1. Live camera/microphone drivers and physical capture/mute controls.
2. Validated fall and audio models, representative consented datasets, ground truth, sensitivity/specificity, false-positive/false-negative analysis and model provenance/licensing.
3. Door/window sensor adapter and physical fault tests.
4. Validated crack/moisture visual screening and child/pet risk-zone system; do not advertise as available before validation.
5. Local console, authenticated household network, multi-unit registration, event deduplication/conflict/clock-drift handling and network-partition recovery.
6. Navigation/localization/planning integration, motor drivers, encoder feedback, independent E-stop/motor power cut and supervised stopping-distance tests.
7. Approved battery/pack/BMS/charger/dock MPNs, datasheets, COO, manufacturer ownership/control and electrical/thermal/charging tests.
8. Physical shutter and independent hardware capture-inhibit circuit, including power-rail and sensor-fault injection.
9. Native CAD master assembly, released drawings, controlled BOM and resolved geometry/clearance/structural evidence.
10. Full ZCOR-6 supplier and component provenance. Unknown origin/control remains HOLD.
11. Regulatory and product-safety applicability review for target markets.
12. Data retention, encryption at rest, access control, export/deletion, backup and incident-response decisions before any resident data collection.

## Release decision

Software-only items may be closed only with exact-commit tests and review. Hardware integration, model validation, privacy hardware, sourcing, CAD, regulatory and physical verification remain separate gates. Do not report Prototype 1, EVT, DVT, PVT, Manufacturing Release or Mass Production as ready. No purchase, factory commitment, merge, deploy, or powered hardware test is authorized by this register.


## Latest verification record — 31 December 2026

- Commit: `c1c2b74b55a70da942bc417fea93a0a5a368eefc`
- Historical full suite: **142/142 PASS** (GitHub Actions #240 on its own exact commit).
- Compileall: **PASS**.
- No provider delivery, sensor, camera, microphone, navigation, motor, charger, BMS or physical shutter integration is implied by this result.


## Fast-track increment 5 — integrity, network and privacy software contracts

Added full event-history verification before append, household-network admission/replay/idempotency contracts, strict independent camera/microphone permission contracts and adversarial tests. The exact resulting branch commit and CI run will be recorded after Actions completes. These are software-only checks; the limitations in `docs/AI_HOME_SOFTWARE_TRACEABILITY_FAST_TRACK_2026-12-31.md` remain binding.


## Latest exact-head verification — 31 December 2026

- Commit: `08cbab0074376d3f37534a80a331a3b36e88ecbe`.
- GitHub Actions [run #260](https://github.com/Pui89/AI-Home-Safety-Robot/actions/runs/52997663083): **171 tests — PASS**; compileall — **PASS**.
- The run checked out the exact commit above. The full repository suite and compilation both completed successfully.
- This is software-only evidence. All live integration, physical verification, model validation, ZCOR-6, CAD/BOM/FEA and regulatory gates remain HOLD.


### Integration correction — existing event append path

The existing `functional_core.append_event_record` now calls `verify_event_history` before appending, rather than trusting only the last line's stored hash. A regression test mutates an earlier record and confirms the existing append API refuses to extend the corrupted history. This is still software-only integrity checking; a privileged attacker can rewrite and recompute the complete chain.


## 31 December 2026 — SQLite outbox fault-recovery hardening

- Fixed connection lifecycle: every short-lived SQLite connection is now closed in a finally block; the shared in-memory keeper has an explicit close() and context-manager lifecycle.
- Startup now runs SQLite PRAGMA quick_check and validates the required outbox schema before accepting work. Database errors, malformed schema and failed integrity checks fail closed; no automatic destructive repair or data reset is attempted.
- Added regression coverage for malformed existing schema, connection closure and in-memory keeper cleanup.
- Boundary: this does not prove power-loss durability, filesystem permission recovery, disk-full behavior, multiprocess locking, encrypted storage, backups or physical-device recovery. These remain HOLD pending platform-level fault injection and privacy/security review.


## Exact-head software verification — 31 December 2026

Commit `601e462f0778682f9acd7962fe7921ded2ee132f` passed GitHub Actions #294: 175/175 repository unit tests and source/tools/models/tests compileall. This closes the latest software regression gate only. All live-integration, physical, AI-model validation, CAD/BOM/FEA, ZCOR-6, privacy data-flow and regulatory gates remain HOLD.


Latest exact-head software verification: commit `0cc08ec7d3952c776c3b8d0823eab4fc1c6d0b62` passed GitHub Actions #297 with 178/178 tests and compileall. Structural traceability audit is included; semantic and physical verification remain separate HOLD gates.


## Exact-head verification — 1 January 2027

- Commit `61e83a6d4a13e5369e7944443a7e4fb863c62456`, GitHub Actions [#348](https://github.com/Pui89/AI-Home-Safety-Robot/actions/runs/53012373975): **187 tests — PASS** and compileall — **PASS**.
- Added recursive nested privacy checks to the event-history append path and expanded sensitive metadata deny-lists across event history, household-network and privacy contracts.
- Follow-on review continues; this exact-head verification does not imply physical or live-system validation.


## Fast Track verification — exact-head correction, 1 January 2027

- Commit `79e6219526fda707b75554d4a282ede1484e2ecc`, Actions [#407](https://github.com/Pui89/AI-Home-Safety-Robot/actions/runs/53015892460): **FAILED**. The full suite ran 198 tests and reported 8 errors because two newly added contact-event tests in `tests/test_functional_core.py` called `evaluate_contact_event` without importing it. This was a test-module import defect, not evidence of a production function failure. The compileall step was skipped because unittest failed.
- Corrected by importing `evaluate_contact_event` from `pui89_home.event_rules` in `tests/test_functional_core.py`.
- Corrected exact-head commit: `4f2976d506b3eca7ab4005b6188faf42eea325f3`, Actions [#408](https://github.com/Pui89/AI-Home-Safety-Robot/actions/runs/53016517531): **198/198 tests PASS** and `python -m compileall -q src pui89_models tools tests` — **PASS**.
- Retry backoff implementation uses `math.ldexp` to avoid intermediate exponent overflow when the final delay remains representable; two regression tests cover large valid exponent and saturation.
- This closes the current exact-head software regression gate only. It does not close live data-flow, device storage fault-injection, hardware, model-validation, integration, CAD/BOM/FEA, supplier ZCOR-6 or regulatory gates. Preserve those as HOLD.


## Fast-track increment 6 — adversarial privacy, retention and semantic traceability (1 January 2027)

Implemented on canonical branch `feature/ai-home-functional-core-20261231`:
- Normalized sensitive metadata key checks using Unicode NFKC, casefolding and separator removal. Expanded aliases to cover phone-number/email-address variants.
- Event-history metadata rejects nested sensitive aliases and email-shaped values; privacy persistence contracts now require flat bounded evidence-ID strings instead of arbitrary nested objects.
- SQLite outbox payload validation rejects email-shaped text and non-Boolean authorization/review flags. Added explicit item deletion and caller-defined retention purge by creation cutoff; deletion/purge failures roll back rather than silently succeeding.
- Requirement traceability now maps every requirement to exact executable test function names and verifies that those functions exist. HOME-REQ-006 is transparently marked as a physical/independent-review-only requirement. The same test audits pinned GitHub Actions, read-only permissions, no pip installation and full compile command.

### Exact-head verification and correction history

- Exact passing commit: `5251d553b61610e494c8ab06a20113f986ab1afa`.
- GitHub Actions [#455](https://github.com/Pui89/AI-Home-Safety-Robot/actions/runs/53018018408): **209/209 tests PASS**; full `compileall` — **PASS**.
- Earlier exact-head failures are retained: #434 exposed Boolean-validation ordering; #439/#443 exposed incomplete or premature traceability mapping and the phone-number alias gap; #448 exposed the old table-structure check accidentally applying to the new two-column mapping table; #450 exposed the uniqueness check counting both the original registry and the new mapping table. Each root cause was corrected and the final full suite rerun successfully on #455.
- This closes only the current software regression gate. Device-level privacy inspection, disk-full/power-loss/filesystem permission fault injection, secure erasure, live transport, model validation, hardware safety, CAD/BOM/FEA, ZCOR-6 and regulatory gates remain HOLD.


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
