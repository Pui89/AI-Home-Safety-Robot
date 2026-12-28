# AI HOME Sensor Event Contracts V1.0

**Status:** SOFTWARE CONTRACT IMPLEMENTED / SENSOR INTEGRATION HOLD  
**Scope:** Input validation before perception, mapping, mission or diagnostic consumers.

## Implemented
- Explicit commissioned-source allow-list and coordinate-frame allow-list.
- Schema/type checks for source ID, integer sequence, timestamp, frame, finite coordinates, bounded coordinates, confidence and source validity.
- Maximum observation age and bounded future-clock tolerance.
- Per-source strictly increasing sequence and non-regressing timestamp checks.
- Replayed, duplicate, stale, future-dated, malformed, uncommissioned and out-of-bounds observations return HOLD.
- Rejected observations do not advance accepted sequence state.
- Only minimal per-source ordering state is retained in memory; raw observations are not stored.
- Reset is limited to known sources and must be called only during controlled re-commissioning.
- Every result has actuator_authority=false.

## Integration contract
Consumers must treat HOLD as unavailable/unknown evidence and must not substitute a previous observation as if it were current. A real adapter must preserve device timestamps, sequence counters, source identity, calibration revision and coordinate-frame provenance. Clock synchronisation and calibration must be independently qualified.

## Limits and qualification
This module does not authenticate a sensor, verify cryptographic provenance, establish clock synchronisation, validate calibration, detect spoofing, fuse sensors, estimate pose, or implement a hardware safety function. Allow-lists and numeric bounds are configuration inputs, not qualified product values. Defaults are software test values only. The 17 sensor-contract test cases were mirrored into an isolated local harness and all 17 passed. This does not execute the committed repository test file or the repository-wide suite. Hardware-in-loop, fault injection, latency, restart/replay, sensor disconnection and physical tests remain NOT TESTED. Product integration and release remain HOLD.
