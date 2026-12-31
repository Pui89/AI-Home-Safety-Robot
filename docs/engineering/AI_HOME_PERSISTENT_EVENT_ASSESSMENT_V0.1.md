# AI HOME Persistent Environmental Event Assessment v0.1

## Purpose

`src/pui89_home/persistent_event_assessment.py` implements a deterministic, dependency-free temporal persistence check for caller-supplied environmental observations. It supplements the existing instantaneous threshold and least-squares trend contracts; it does not replace them.

## Input contract

Each observation must contain exactly:
- `timestamp`: timezone-aware ISO-8601 timestamp.
- `metric`, `unit`, `zone_id`: exact configured scope.
- `value`: finite numeric measurement; booleans are rejected.
- `quality`: finite value in [0, 1] and not below configured minimum.
- `sensor_id`: non-empty source identifier.
- `sensor_state`: must be `HEALTHY`.
- `calibration_state`: must be `CURRENT`.
- `evidence_ref`: non-empty evidence reference; raw media and extra fields are rejected.

Observations must be strictly time ordered. The latest observation must be fresh and no observation may be from the future.

## Decision logic

The caller supplies the direction (`above` or `below`), threshold, minimum consecutive count, minimum duration, maximum inter-sample gap, maximum observation age, and minimum quality. The implementation does not learn a baseline or invent safety thresholds.

- `HOLD`: invalid, stale, future, uncalibrated, unhealthy, low-quality, out-of-scope, or excessive-gap input.
- `WITHIN_CONFIGURED_THRESHOLD_NOT_SAFETY`: latest valid value does not exceed the configured threshold.
- `PENDING_CONFIRMATION`: latest consecutive deviation run has not met both count and duration requirements.
- `PERSISTENT_DEVIATION_CANDIDATE`: latest consecutive deviation run meets both requirements; this is an informational candidate only.

A later in-range sample ends the prior deviation run; old excursions do not remain active merely because they occurred earlier in the supplied window.

## Safety and product boundary

This module:
- does not acquire or authenticate physical sensor readings;
- does not prove calibration certificates, sensor accuracy, placement, or environmental coverage;
- does not infer normal baselines or diagnose leaks, fire, smoke, gas, electrical faults, or health hazards;
- does not create a certified alarm, notify emergency services, or authorize motion, charging, switching, valves, locks, or other actuation;
- must remain advisory and evidence-linked.

Physical sensing, controlled environmental tests, sensor calibration, field trials, and any applicable product certification remain separate gates. MFR-018 remains `PARTIAL_SOFTWARE_CONTRACT_TESTED` and `NOT_VERIFIED` at product level until those gates are independently evidenced.

## Regression tests

`tests/test_ai_home_persistent_event_assessment.py` covers persistence confirmation, below/above thresholds, return-to-range behaviour, stale/future timestamps, ordering, gaps, quality, sensor/calibration state, evidence scope, schema strictness, invalid configuration, booleans, and extreme integer inputs.
