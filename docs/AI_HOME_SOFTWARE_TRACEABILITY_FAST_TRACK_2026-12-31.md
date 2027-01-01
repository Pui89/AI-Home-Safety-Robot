# AI HOME Software Traceability and Fast-Track Increment — 31 December 2026

**Branch:** `feature/ai-home-functional-core-20261231`  
**Implemented commit:** `61e83a6d4a13e5369e7944443a7e4fb863c62456`  
**Product gate:** PRE-EVT / NOT READY FOR EVT / NOT FOR MANUFACTURE

## New software-only implementation

| Area | Module | Tests | Coverage | Boundary |
|---|---|---|---|---|
| Event history integrity | `src/pui89_home/event_history.py` | `tests/test_fast_track_integrity_network_privacy.py` | Verify every JSONL record from GENESIS; existing functional_core.append_event_record now invokes the verifier before append; chain/hash/schema checks, duplicate JSON key rejection, partial-line detection, recursive media/identity rejection, refuse append after corruption | Hash chain is not tamper-proof against full rewrite by privileged attacker; single writer; no fsync/encryption |
| Household network admission | `src/pui89_home/network_contracts.py` | same | TLS 1.3/authenticated peer evidence, trusted-device fingerprint match, TTL/clock skew, replay sequence, duplicate/conflict handling, allowlist, human review/no actuation | No sockets, TLS stack, cryptographic validation, device enrollment, key rotation or E2E multi-robot |
| Privacy contracts | `src/pui89_home/privacy_contracts.py` | same | Strict bool physical camera/mic gates, independent microphone mute, nested sensitive-field rejection, metadata-only persistence | No inspection of live buffers, caches, crash dumps, OS permissions, backups, encryption, retention or deletion |
| Fault recovery | event history + existing SQLite outbox | same + `test_delivery_outbox.py` | Corrupt history blocks append; corrupt SQLite database fails closed by raising | No actual power-loss, disk-full, filesystem permission, multiprocess or power-cut test |

## Requirement-to-test traceability

| Requirement | Software evidence | Test evidence | Gate |
|---|---|---|---|
| HOME-REQ-001 | `functional_core.py` | `test_functional_core.py` | Partial; live provenance/calibration HOLD |
| HOME-REQ-002 | `functional_core.py`, `event_rules.py` | `test_functional_core.py`, `test_event_rules.py` | Partial; live fault injection HOLD |
| HOME-REQ-003 | `functional_core.py`, `event_rules.py` | corresponding tests | Partial; UI evidence-link audit open |
| HOME-REQ-004 | `runtime_contracts.py`, `network_contracts.py` | `test_runtime_contracts.py`, new fast-track tests | Partial; interface/hardware separation audit open |
| HOME-REQ-005 | `runtime_contracts.py` | `test_runtime_contracts.py` | HOLD; motor/E-stop hardware absent |
| HOME-REQ-006 | product boundary documentation | documentation review | HOLD; independent wiring/architecture inspection absent |
| HOME-REQ-007 | `privacy_contracts.py`, `event_history.py`, `delivery_outbox.py` | new fast-track tests, `test_delivery_outbox.py` | Partial; real device data-flow/security review absent |
| HOME-REQ-008 | pinned workflow actions | full CI workflow | HOLD; model/asset/licence/COO inventory absent |
| HOME-REQ-009 | `functional_core.py`, `event_rules.py` | corresponding tests | HOLD; ground-truth datasets and model metrics absent |
| HOME-REQ-010 | outbox, event history, network contracts | outbox + new fast-track tests | Partial; physical storage/network fault injection absent |
| HOME-REQ-011 | `privacy_contracts.py` | new fast-track tests | HOLD; physical shutter and independent circuit untested |
| HOME-REQ-012 | privacy, history and outbox allowlists | privacy/history/outbox tests | Partial; buffers, caches, dumps and backups not inspected |
| HOME-REQ-013 | independent camera/mic gates | new fast-track tests | Partial; physical controls and UI integration absent |

## Full fast-track policy

1. Continue only on the canonical feature branch after checking its current head.
2. Implement deterministic software contracts where no hardware is required.
3. Run the full repository test suite and compileall on the exact resulting commit.
4. Fix every regression and rerun the full suite on the corrected exact head.
5. Do not promote software contracts to integration, physical, model-validation, supplier, CAD, regulatory or manufacturing PASS.

## Product gate

Camera/microphone live drivers, validated fall/audio models, real provider notifications, door/window adapters, validated crack/moisture vision, child/pet risk-zone system, authenticated multi-robot E2E, navigation/motor/E-stop, docking/BMS/charging, physical privacy shutter, native CAD/BOM/FEA, ZCOR-6 and regulatory review remain HOLD. No Prototype 1 build, EVT, DVT, PVT or Manufacturing Release is authorized.


## Exact verification

The complete repository command `python -m unittest discover -s tests -v` ran **171 tests — PASS** on commit `08cbab0074376d3f37534a80a331a3b36e88ecbe` in GitHub Actions [run #260](https://github.com/Pui89/AI-Home-Safety-Robot/actions/runs/52997663083). The subsequent full `compileall` command also passed. This is not a hardware or live-network validation.


## Follow-on fault-recovery increment

The SQLite outbox now closes every operation-scoped connection, exposes explicit keeper cleanup for in-memory tests, checks database integrity and validates the expected schema at startup. Invalid storage fails closed without auto-repair or deletion. New tests cover malformed schema and connection lifecycle. These are software-level checks only; power interruption, disk-full, permission, concurrency and real-device storage tests remain HOLD.


## Exact-head verification — 31 December 2026

- Commit: `601e462f0778682f9acd7962fe7921ded2ee132f`
- GitHub Actions workflow run #294: [AI HOME Full Unit Test Suite](https://github.com/Pui89/AI-Home-Safety-Robot/actions/runs/53002723030)
- Complete test suite: **175 tests — PASS** (`Ran 175 tests`, `OK`).
- `python -m compileall -q src pui89_models tools tests`: **PASS** (workflow step completed successfully).
- This verifies software behavior on this exact commit only. No hardware, live network, model, physical safety, regulatory, supplier or manufacturing gate is promoted.


## Machine-checkable traceability structure

Added `tests/test_requirement_traceability.py` to audit the register's structural integrity: all HOME-REQ-001 through HOME-REQ-013 appear exactly once, explicit source/test paths exist, referenced test files contain test methods, and requirement rows retain their expected columns. This is a structural/document consistency audit, not semantic proof that every test fully verifies its requirement; independent engineering review and physical validation remain required.


## Latest exact-head verification — 31 December 2026

- Commit: `0cc08ec7d3952c776c3b8d0823eab4fc1c6d0b62`
- GitHub Actions #297: [AI HOME Full Unit Test Suite](https://github.com/Pui89/AI-Home-Safety-Robot/actions/runs/53002979652)
- Complete suite: **178 tests — PASS**; compileall step: **PASS**.
- New structural traceability audit checks the 13 requirement IDs, explicit Python path existence, test-file test methods and row structure. It does not establish semantic coverage or replace independent verification.
- All physical/live/model/supplier/CAD/regulatory gates remain HOLD as documented above.


## Exact-head verification — 1 January 2027

- Commit: `61e83a6d4a13e5369e7944443a7e4fb863c62456`.
- GitHub Actions [run #348](https://github.com/Pui89/AI-Home-Safety-Robot/actions/runs/53012373975): full repository suite **187 tests — PASS**; `python -m compileall -q src pui89_models tools tests` — **PASS**.
- The exact-head run checked out the commit above. The added recursive event-history privacy gate, expanded privacy denylist and regression tests are covered by this run.
- This is software-only evidence. No physical device, cryptographic transport, model, supplier, CAD, regulatory or manufacturing gate is promoted.


## Latest exact-head regression evidence — 1 January 2027

- Verified commit: `4f2976d506b3eca7ab4005b6188faf42eea325f3`.
- Actions [#408](https://github.com/Pui89/AI-Home-Safety-Robot/actions/runs/53016517531): **198 tests — PASS**; compileall — **PASS**.
- Actions #407 failed on 8 NameErrors because the functional-core test module did not import the contact-event contract it tested. The import was added and the full suite rerun successfully; see the Gap Closure Register for the failure/fix record.
- The structural traceability test remains structural only; it does not prove semantic adequacy of every test. Independent engineering review and physical validation remain required.


## Machine-checkable requirement test mapping

The mapping below names executable test functions rather than relying on generic phrases such as “corresponding tests”. The automated audit resolves every path and function name. A mapped software test proves only the stated software contract; it does not promote live, model, physical or regulatory gates.

| Requirement | Explicit executable test references / non-automated evidence |
|---|---|
| HOME-REQ-001 | `tests/test_functional_core.py::test_valid_simulated_observation, tests/test_functional_core.py::test_valid_physical_requires_provenance_and_calibration, tests/test_functional_core.py::test_stale_rejected, tests/test_functional_core.py::test_unhealthy_rejected` |
| HOME-REQ-002 | `tests/test_functional_core.py::test_numeric_threshold_only_when_configured, tests/test_functional_core.py::test_two_independent_sensors_corroborate, tests/test_event_rules.py::test_fall_like_multi_cue_candidate, tests/test_event_rules.py::test_inactivity_requires_occupancy, tests/test_event_rules.py::test_contact_open_state, tests/test_indoor_perception.py::test_invalid_frame_object_fails_closed, tests/test_indoor_perception.py::test_non_boolean_camera_state_fails_closed, tests/test_indoor_perception.py::test_detection_collection_size_is_bounded` |
| HOME-REQ-003 | `tests/test_functional_core.py::test_water_event_requires_human_review, tests/test_functional_core.py::test_bilingual_alert_is_not_sent` |
| HOME-REQ-004 | `tests/test_runtime_contracts.py::test_all_preconditions_only_ready_for_human_enable, tests/test_runtime_contracts.py::test_each_failed_precondition_forces_safe_hold, tests/test_fast_track_integrity_network_privacy.py::test_valid_message_review_only, tests/test_fast_track_integrity_network_privacy.py::test_replay_rejected, tests/test_fast_track_integrity_network_privacy.py::test_payload_text_fields_require_bounded_strings, tests/test_fast_track_integrity_network_privacy.py::test_evidence_ids_must_be_bounded_identifiers`, tests/test_safety_gate.py::test_action_flags_must_be_literal_booleans, tests/test_safety_gate.py::test_evidence_flags_must_be_literal_booleans |
| HOME-REQ-005 | `tests/test_runtime_contracts.py::test_each_failed_precondition_forces_safe_hold, tests/test_runtime_contracts.py::test_non_boolean_evidence_fails_closed` — software fail-safe contract only; motor-disable and E-stop physical tests remain HOLD. |
| HOME-REQ-006 | NO_AUTOMATED_TEST — independent physical wiring, architecture, hazard and safety review required; software tests cannot prove this requirement. |
| HOME-REQ-007 | `tests/test_fast_track_integrity_network_privacy.py::test_nested_sensitive_data_rejected, tests/test_fast_track_integrity_network_privacy.py::test_normalized_sensitive_key_alias_rejected, tests/test_fast_track_integrity_network_privacy.py::test_event_history_mapping_fanout_and_key_size_are_bounded, tests/test_fast_track_integrity_network_privacy.py::test_event_history_total_metadata_node_budget_is_bounded, tests/test_delivery_outbox.py::test_raw_media_and_identity_fields_rejected, tests/test_delivery_outbox.py::test_email_in_alert_text_is_rejected, tests/test_delivery_outbox.py::test_evidence_ids_must_be_plain_bounded_identifiers` |
| HOME-REQ-008 | `tests/test_requirement_traceability.py::test_ci_workflow_is_pinned_and_dependency_free, tests/test_hf_vision_adapter.py::test_download_flag_requires_literal_boolean, tests/test_hf_vision_adapter.py::test_labels_are_bounded_strings_and_image_shape_is_checked, tests/test_hf_vision_adapter.py::test_label_generator_consumption_is_bounded` — workflow and adapter guardrails only; model/asset/license/COO inventory remains HOLD. |
| HOME-REQ-009 | `tests/test_event_rules.py::test_fall_like_physical_source_fails_closed, tests/test_event_rules.py::test_audio_not_validated, tests/test_event_rules.py::test_audio_invalid_hash, tests/test_event_rules.py::test_audio_class_score_mapping_is_bounded, tests/test_hf_vision_adapter.py::test_threshold_requires_finite_non_boolean_number` — verifies refusal to overclaim model evidence and bounded adapter inputs; no validated fall/audio AI model is present. |
| HOME-REQ-010 | `tests/test_delivery_outbox.py::test_enqueue_is_idempotent_for_same_payload, tests/test_delivery_outbox.py::test_retry_is_not_due_before_backoff, tests/test_delivery_outbox.py::test_retention_purge_uses_explicit_cutoff_and_all_states, tests/test_delivery_outbox.py::test_retention_purge_failure_rolls_back, tests/test_fast_track_integrity_network_privacy.py::test_corrupt_sqlite_outbox_fails_closed` |
| HOME-REQ-011 | `tests/test_functional_core.py::test_camera_closed_fails_closed, tests/test_functional_core.py::test_camera_unknown_fails_closed, tests/test_functional_core.py::test_camera_requires_hardware_inhibit_release, tests/test_functional_core.py::test_software_cannot_actuate_shutter` — physical shutter circuit remains HOLD. |
| HOME-REQ-012 | `tests/test_fast_track_integrity_network_privacy.py::test_nested_private_fields_rejected, tests/test_fast_track_integrity_network_privacy.py::test_email_shaped_metadata_value_rejected, tests/test_fast_track_integrity_network_privacy.py::test_evidence_ids_must_be_flat_identifiers, tests/test_fast_track_integrity_network_privacy.py::test_event_history_total_metadata_node_budget_is_bounded` — live buffers, caches, dumps, OS permissions and backups remain uninspected. |
| HOME-REQ-013 | `tests/test_functional_core.py::test_camera_and_microphone_are_separate, tests/test_functional_core.py::test_microphone_control_requires_actual_boolean, tests/test_functional_core.py::test_microphone_control_requires_actual_boolean` — microphone physical mute and live UI integration remain HOLD. |



## Exact-head software verification — 1 January 2027 (privacy, retention and semantic traceability increment)

- Exact source commit: `5251d553b61610e494c8ab06a20113f986ab1afa`.
- GitHub Actions [#455](https://github.com/Pui89/AI-Home-Safety-Robot/actions/runs/53018018408): **209/209 repository tests PASS**; `python -m compileall -q src pui89_models tools tests` — **PASS**.
- Privacy metadata validation now normalizes sensitive keys with Unicode NFKC/casefold and separator removal; rejects aliases such as phone-number variants; only accepts flat bounded evidence identifiers; rejects email-shaped metadata values; and preserves strict Boolean capture controls.
- Event-history append validation applies the normalized denylist recursively and rejects email-shaped values. This remains metadata-level validation; it cannot inspect live device buffers, caches, crash dumps, OS permissions, backups or external telemetry.
- SQLite outbox now exposes explicit `delete()` and caller-cutoff `purge_created_before()` contracts. Tests cover deletion, cutoff boundaries, failure rollback, email-in-text rejection and strict Boolean authorization flags. Deletion is logical database deletion, not proof of secure erasure from filesystem blocks, WAL files, snapshots or backups. No retention duration is silently imposed; deployment policy must set and invoke the cutoff.
- Requirement traceability now resolves each named test function for HOME-REQ-001 through HOME-REQ-013 and audits pinned Actions, read-only permissions, standard-library-only test execution and compileall. HOME-REQ-006 is explicitly marked as requiring independent physical architecture review rather than a fabricated software PASS.
- Earlier failing runs #434, #439, #443, #448 and #450 are retained as correction evidence. Root causes were corrected in later commits; #455 is the successful exact-head rerun.
- This verifies software contracts only. Real privacy data-flow, physical storage fault injection, live camera/microphone/sensors, provider notifications, validated AI models, navigation/motor/E-stop, BMS/charging, CAD/BOM/FEA, ZCOR-6 and regulatory review remain HOLD.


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
