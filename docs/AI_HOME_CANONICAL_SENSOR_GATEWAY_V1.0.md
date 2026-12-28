# AI HOME Canonical Sensor Gateway V1.0

**Status:** SOFTWARE SCAFFOLD IMPLEMENTED IN SOURCE / RUNTIME TEST NOT YET EXECUTED  
**Scope:** Canonical sensor event intake, metadata contract, freshness checks and explicit driver-health reporting.

## Added software boundary

`src/pui89_home/sensor_gateway.py` adds:
- commissioned source, coordinate-frame and clock-domain checks;
- source and receive timestamps with a bounded receive-latency check;
- explicit synchronization and calibration status;
- required firmware-version and provenance-reference fields;
- delegation of sequence, timestamp, numeric-range and confidence checks to the existing sensor event validator;
- per-source health states: UNKNOWN, HEALTHY, DEGRADED, DISCONNECTED and FAULT;
- fail-closed HOLD results for invalid, stale, unsynchronized or uncommissioned input;
- defensive health snapshots and no actuator authority.

## Event contract

Each gateway event carries source ID, sequence, source/receive timestamps, frame, clock domain, calibration ID/status, firmware version, provenance reference, bounded coordinates, confidence, validity and synchronization status.

The configured source/frame/clock-domain values and timing limits are integration parameters, not approved hardware values. A source must not be commissioned until its exact device identity, frame transform, clock behaviour, calibration procedure, firmware and provenance are independently verified.

## Explicit limitations

This is not a physical device driver, cryptographic device authentication, clock synchronization service, calibration tool, sensor fusion engine, ROS 2 node, safety-rated controller or hardware interlock. The gateway's HEALTHY state means only that the supplied software contract passed; it does not prove physical sensor health. The receive-latency check assumes source and receive timestamps are already comparable; synchronized clock evidence is a precondition, not something this module creates. No motor, charger or other actuator authority is exposed.

## Verification status

Seventeen deterministic unit-test methods have been authored in `tests/test_ai_home_sensor_gateway.py`. They have **not** been executed against the repository in this change. No GitHub Actions workflow, paid compute, physical device or HIL test was run. Product sensor integration and release remain HOLD.
