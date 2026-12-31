# AI HOME Environmental Snapshot Aggregation v0.1

## Purpose

`src/pui89_home/environmental_snapshot.py` combines already validated scalar environmental observations into one time-aligned, zone-scoped software snapshot. It covers the software integration boundary for temperature, relative humidity, water presence, ambient light, sound level, and a generic air-quality proxy.

## Input and validation

- The caller supplies one or more readings, each wrapped with an exact `zone_id` and an observation accepted by `environmental_sensor_contracts.validate_environmental_observation`.
- The caller supplies the current timezone-aware clock, maximum observation age, maximum inter-channel time skew, and a non-empty unique list of required channel kinds.
- Every observation is independently validated for schema, kind, units, declared numeric range, timestamp, quality, calibration-state label, sensor identity and evidence reference.
- A channel must be fresh and not future-dated. Every reading must belong to the requested zone.
- Duplicate channel kinds are rejected; the aggregator never silently selects one sensor over another.
- Required missing channels, bad timestamps, invalid values, stale readings, excessive time skew, or invalid configuration return `HOLD`.

## Derived condensation assessment

When both temperature and relative humidity are present, the caller may supply an explicit condensation-margin limit. The existing Magnus dew-point approximation is then reported as a calculation candidate with references to both inputs. If no limit is supplied, condensation is explicitly `NOT_EVALUATED`. Neither result establishes enclosure ingress protection, condensation immunity, or physical sensor accuracy.

## Output boundary

`ENVIRONMENTAL_SNAPSHOT_READY_FOR_SOFTWARE_ANALYSIS` means only that the supplied records passed the software contracts and configured time/zone checks. It does not mean the sensors are physically installed, calibrated, authentic, correctly placed, or sufficiently numerous. The module does not infer missing values, learn thresholds, diagnose leaks/mould/fire/gas, create a certified alarm, or authorize any actuation. Sound-level observations do not imply audio recording or speech recognition; an air-quality proxy is not toxic-gas detection.

## Traceability

The module and its tests are linked to MFR-013 through MFR-021 in:
- `engineering/one-person-build/AI_HOME_SOFTWARE_FUNCTION_IMPLEMENTATION_TRACEABILITY.csv`
- `docs/AI_HOME_SHARED_CORE_95_FUNCTION_INTEGRATION_MATRIX_V0.1.csv`

The existing software statuses and product verification fields are not promoted by this mapping. Those MFR rows remain `NOT_VERIFIED` at product level until physical sensor, calibration, placement, coverage, controlled-environment and field evidence exists.

## Regression coverage

`tests/test_ai_home_environmental_snapshot.py` covers successful temperature/RH aggregation, required and optional channel handling, duplicate kinds, zone mismatch, stale/future/naive timestamps, time skew, invalid sensor contracts, required-channel configuration, condensation opt-out, unexpected envelope fields, and numeric overflow.
