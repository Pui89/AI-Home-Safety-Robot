# AI HOME Vibration Record Contract v0.1

**Document ID:** PUI89-AIH-VIB-REC-001  
**Status:** SOFTWARE INPUT CONTRACT — NOT SENSOR APPROVAL / NOT PHYSICAL VERIFICATION

## Purpose

Bind each vibration sample window to an explicit sensor, mounting location, zone, axis, measurement mode, unit, timestamp, sample rate, health/calibration state and evidence reference before descriptive feature extraction.

## Required record

Schema: `pui89.ai-home.vibration-window.v1`

| Field | Requirement |
|---|---|
| sensor_id | Non-empty sensor identity supplied by caller |
| mounting_location | Non-empty declared installation point |
| zone_id | Non-empty robot or environmental zone |
| axis | Exactly x, y or z |
| measurement_mode | Exactly ROBOT_SELF or AMBIENT_FIXED_NODE |
| timestamp | ISO-8601 timestamp with explicit timezone offset |
| sample_rate_hz | Finite positive numeric value |
| unit | m/s^2 or g |
| sensor_state | Must be HEALTHY |
| calibration_state | Must be CURRENT |
| clipped | Boolean; true causes HOLD |
| evidence_ref | Non-empty reference to the supplied sample evidence |
| samples | Finite numeric sequence, power-of-two count, 8 to configured maximum |

The caller must provide `now`, `maximum_age_seconds` and `maximum_window_duration_seconds`. These are explicit policy inputs; this module does not infer sensor rates, freshness limits, operating thresholds or calibration.

## Measurement-mode separation

- ROBOT_SELF: robot/chassis/drive vibration under a declared operating mode.
- AMBIENT_FIXED_NODE: environmental vibration from a separately installed fixed node.

Do not merge these modes or share their baselines. One robot-mounted sensor does not establish whole-house environmental coverage.

## Output and authority boundary

The module calls the existing vibration feature extractor only after metadata, freshness, acquisition health and bounded-window checks pass. Output is descriptive software analysis only. A deviation is not a motor, gearbox, bearing, fastener, structural or seismic diagnosis. There is no certified alarm or actuation authority.

Synthetic waveforms validate software behaviour and signal-processing implementation only. They cannot establish real sensor bandwidth, noise floor, mounting transfer function, calibration accuracy, floor coupling, detection probability, false-alarm rate or product performance.

## Traceability

- MFR-051 — robot vibration measurement: timestamped ROBOT_SELF record metadata and descriptive features.
- MFR-052 — motor/gearbox condition monitoring: existing supplied-baseline feature comparison remains advisory and unvalidated on physical hardware.
- MFR-053 — wheel/bearing/fastener anomaly monitoring: existing supplied-baseline feature comparison remains advisory and unvalidated on physical hardware.
- MFR-054 — environmental vibration observation: separate AMBIENT_FIXED_NODE record mode; no coverage or field baseline claim.

**Disposition:** MFR-051–054 remain PARTIAL_SOFTWARE_CONTRACT_TESTED. Sensor MPN/COO, installation, calibration, controlled reference measurements and physical validation remain HOLD.
