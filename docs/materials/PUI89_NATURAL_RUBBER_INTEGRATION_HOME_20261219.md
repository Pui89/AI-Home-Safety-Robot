# PUI89 AI HOME — Natural Rubber Integration
**Status:** DOCUMENTED / PROPOSED. No rubber part or home sensor integration is validated.

## Existing research-topic alignment
- **H01 — Identity-free occupancy:** low-noise wheel tread and isolated mounts may reduce nuisance signals; they are not occupancy labels.
- **H02 — Sensor-fault-aware home hazard evidence:** mount loosening, rubber ageing and vibration transmission are possible sensor-fault mechanisms.

## Candidate applications
- Low-noise natural-rubber wheel tread or replaceable contact rings.
- Vibration-isolating mounts for camera, depth and inertial sensors.
- Protective feet and sensor-enclosure interfaces, subject to heat/fire/material qualification.

## Required experiments
- Compare rigid, elastomer-isolated and NR candidate mounts using controlled vibration fixtures.
- Measure sensor bias/drift, timestamp integrity, mount resonance, vibration transmissibility, loosening and ageing.
- Simulate occupancy and hazard evidence separately from material-state/fault labels.
- Use deterministic sensor injection and calibrated geometry; no identity recognition, human annotation or pseudo-labels.
- Test sensor fault detection under vibration, mount shift, dropout and stale timestamps.

## AI and privacy boundaries
H01 remains identity-free: no face recognition, identity embeddings or cross-session tracking. H02 must show UNKNOWN for insufficient, stale or faulty evidence. AI HOME remains an awareness layer and does not replace certified alarms.

## Metrics
Occupancy IoU/recall, sensor-fault precision/recall, false-safe/false-alarm rate, drift, timestamp jitter, calibration, abstention and local CPU latency.

## Gates
Material screening → fixture characterization → privacy audit → sensor fault injection → AI baseline → controlled indoor validation. No resident recording is required for initial studies.
