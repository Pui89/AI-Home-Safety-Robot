# AI HOME Environmental Intelligence Pipeline v0.1

## Purpose

The pipeline orchestrates the existing environmental snapshot, local runtime bridge, trend evaluator and persistence-qualified event assessor. It creates one deterministic software path from a current time-aligned snapshot to trend and persistent-deviation results.

## Execution order

1. Validate the current snapshot through the local observation runtime bridge.
2. Stop with HOLD if any current channel is invalid, stale, below caller quality, or not explicitly reported healthy.
3. For each configured metric, validate caller-supplied history schema, metric/unit/zone scope and timezone-aware timestamps.
4. Require every historical point to be strictly earlier than the current snapshot; append the current observation with its evidence reference.
5. Run the existing least-squares trend evaluator and persistence-qualified event assessor using explicit caller-supplied configuration.
6. Return evaluated results only when all configured analyses are non-HOLD; otherwise report partial analysis HOLD.

## Required inputs

The caller must provide explicit quality scores, sensor health states, historical trend/event observations, thresholds, duration/sample/gap limits and freshness limits. No baseline, threshold, confidence score or sensor-health state is learned or invented.

Trend history and event history are separately typed and validated against the underlying evaluator contracts. Combined history plus the appended current observation is bounded to 10,000 records per metric. Timestamp comparisons use timezone-aware instants, not lexicographic string ordering.

## Safety and product boundary

This pipeline is software-only and advisory. It does not acquire sensors, prove calibration, authenticate sensor identity, establish sensor placement or coverage, diagnose a hazard, issue a certified alarm, or authorize movement/charging/actuation. Air-quality proxy readings are not toxic-gas detection. Temperature trends are not smoke/fire detection. Physical E-stop, motor disable, privacy shutter and hardware capture inhibit remain independent safeguards.

## Verification

The accompanying tests exercise orchestration, append-current semantics, runtime HOLD propagation, scope mismatch, empty/mismatched configuration, and timezone-offset ordering. They mock the lower-level module boundaries and therefore do not replace full integration or hardware verification.

MFR-016 to MFR-018 remain PARTIAL_SOFTWARE_CONTRACT_TESTED; all related product functions remain NOT_VERIFIED pending exact sensors, calibration, installation/coverage and physical tests.
