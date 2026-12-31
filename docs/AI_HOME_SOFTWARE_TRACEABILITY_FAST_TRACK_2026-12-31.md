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
