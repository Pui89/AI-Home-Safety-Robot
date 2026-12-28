# AI HOME End-to-End Evidence Pipeline V1.0

**Status:** software integration scaffold; authored tests are NOT RUN until executed locally.

## Purpose

Compose the existing software contracts into one explicit fail-closed path:

1. Canonical sensor events pass the commissioned-source gateway.
2. Each event source must be represented in the timed evidence set (exact source-set match).
3. Timed evidence is aligned using externally measured clock records.
4. Conflicts, stale/invalid evidence, missing provenance or clock uncertainty remain HOLD/UNKNOWN.
5. Only exact, multi-source agreement can reach `REVIEW_REQUIRED` for a human. The pipeline never authorizes execution or actuators.

## Interface

- Implementation: `src/pui89_home/evidence_pipeline.py`
- Tests: `tests/test_ai_home_evidence_pipeline.py` (11 methods authored; NOT RUN)
- Main API: `AIHomeEvidencePipeline(gateway, aligner=None).process(events, timed_evidence, clock_records, now_s=..., action_category="notify")`

A batch containing any gateway rejection stops before alignment. Accepted source IDs must exactly match the timed-evidence source IDs. Missing/extra sources fail closed. Gateway sequence state is not rolled back after a rejected batch; accepted sequence numbers remain consumed to prevent replay.

## Decision semantics

- `HOLD`: input, gateway, alignment or evidence gate incomplete/invalid.
- `REVIEW_REQUIRED`: a qualified software evidence path requests a human decision only.
- Restricted categories (including motor/actuator and certified safety-system control) remain blocked.
- `actuator_authority` is always false.

## Explicit non-claims

This does not provide device authentication, physical clock synchronization, sensor calibration estimation, perception, feature-level sensor fusion, ROS 2 integration, SLAM, navigation, motor control, certified alarms, emergency response, safety-rated interlocks, HIL, simulation, physical qualification, or regulatory conformity. It composes supplied records and existing validators only. Passing software tests would not establish physical safety or product readiness.
