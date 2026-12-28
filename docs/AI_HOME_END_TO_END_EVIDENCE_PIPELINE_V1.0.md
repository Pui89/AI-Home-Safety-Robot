# AI HOME End-to-End Evidence Pipeline V1.0

**Status:** software integration scaffold; focused GPT-side source-readback tests pass 16/16. Full repository suite, hardware and system qualification remain NOT RUN.

## Purpose

Compose the existing software contracts into one explicit fail-closed path:

1. Canonical sensor events pass the commissioned-source gateway.
2. Each accepted source appears in the timed-evidence set (exact source-set match).
3. Each timed-evidence record is bound to its accepted gateway event by matching calibration ID and clock domain. Duplicate gateway events for one source in a batch are rejected as ambiguous.
4. Timed evidence is aligned using externally measured clock records.
5. Conflicts, stale/invalid evidence, missing provenance or clock uncertainty remain HOLD/UNKNOWN.
6. Only exact, multi-source agreement can reach `REVIEW_REQUIRED` for a human. The pipeline never authorizes execution or actuators.

## Interface

- Implementation: `src/pui89_home/evidence_pipeline.py`
- Tests: `tests/test_ai_home_evidence_pipeline.py` (16 methods authored; 16/16 pass in an isolated GPT-side harness reconstructed from GitHub-readback source files).
- Main API: `AIHomeEvidencePipeline(gateway, aligner=None).process(events, timed_evidence, clock_records, now_s=..., action_category="notify")`

A batch containing any gateway rejection stops before alignment. Accepted source IDs must exactly match the timed-evidence source IDs. Missing/extra sources fail closed. Calibration or clock-domain mismatch between an accepted event and its evidence fails before alignment. More than one gateway event for the same source in a batch is rejected because the current evidence schema has no event-sequence binding. Gateway sequence state is not rolled back after a rejected batch; accepted sequence numbers remain consumed to prevent replay.

## Verification record

- Focused evidence-pipeline tests: 16 run, 16 passed, 0 failures, 0 errors.
- Python syntax compilation: run against the isolated source-readback harness.
- Scope limitation: this was not a byte-for-byte repository checkout or full 21-file test-suite run. The source files and tests were fetched from the identified branch and reconstructed in a GPT-side scratch harness.
- No GitHub Actions, ROS 2, model inference, HIL, simulation, physical hardware or regulatory qualification was run.

## Decision semantics

- `HOLD`: input, gateway, alignment or evidence gate incomplete/invalid.
- `REVIEW_REQUIRED`: a qualified software evidence path requests a human decision only.
- Restricted categories (including motor/actuator and certified safety-system control) remain blocked.
- `actuator_authority` is always false.

## Explicit non-claims

This does not provide device authentication, physical clock synchronization, sensor calibration estimation, perception, feature-level sensor fusion, ROS 2 integration, SLAM, navigation, motor control, certified alarms, emergency response, safety-rated interlocks, HIL, simulation, physical qualification, or regulatory conformity. It composes supplied records and existing validators only. Passing software tests would not establish physical safety or product readiness.
