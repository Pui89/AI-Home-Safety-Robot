# AI HOME Environmental Snapshot → Local Runtime Bridge v0.1

## Purpose

`src/pui89_home/environmental_runtime_bridge.py` connects a successfully validated, time-aligned environmental snapshot to the existing offline `Observation` / `assess_observation` contract in `local_observation_runtime.py`.

This is an explicit software integration boundary. It is not a sensor driver, hardware validation, environmental diagnosis, certified alarm, or actuator interface.

## Data flow

1. `build_environmental_snapshot(...)` validates caller-supplied observations, required channels, evidence references, calibration state, freshness, zone and time alignment.
2. `assess_snapshot_for_local_runtime(...)` rejects any snapshot that is not in the ready state.
3. The caller must supply a numeric `quality_scores` entry and an explicit `sensor_states` entry for every observed kind. The categorical sensor-contract value `GOOD` is deliberately not converted to a numeric confidence score, and sensor health is never assumed from calibration metadata.
4. Every supplied sensor state must be exactly `HEALTHY`; any missing, unknown or fault state produces `HOLD`.
5. Each channel becomes a local runtime `Observation` and is passed to `assess_observation` for age, quality and metadata checks.
6. The aggregate result is `LOCAL_RUNTIME_OBSERVATIONS_VALID` only when every channel is valid; otherwise the aggregate is `HOLD`.

## Explicit boundaries

- Quality scores, sensor-health states and independence-group labels are caller-supplied assertions, not independently established facts.
- The bridge maps accepted calibration metadata to the runtime contract; it does not prove that a calibration certificate exists or remains valid.
- Water-presence booleans are represented as numeric 1.0/0.0 in the generic runtime observation value. The source kind and unit remain attached, so downstream logic must retain the metric semantics.
- No microphone/audio content, camera frames, faces, raw sensor payloads, or actuation commands are created by this bridge.
- A successful software assessment does not verify sensor accuracy, installation, coverage, cybersecurity, enclosure ingress protection, safety performance, or physical EVT.
- No AI or runtime result may bypass independent E-stop, motor-disable, privacy shutter, or hardware capture-inhibit controls.

## Verification

`tests/test_ai_home_environmental_runtime_bridge.py` covers successful conversion, explicit quality-score requirements, score scope and bounds, stale readings, unready/tampered boundary states, and invalid independence metadata.

The test suite is software-contract evidence only. Keep MFR-013–MFR-021 at `PARTIAL_SOFTWARE_CONTRACT_TESTED` and product status `NOT_VERIFIED` until exact sensors, calibration evidence, installation/coverage and physical tests are independently completed.
