# AI HOME Software Reference Layers v1.0

**Status:** SOFTWARE-ONLY REFERENCE IMPLEMENTATION; NOT HARDWARE-INTEGRATED; NOT A PRODUCT VERIFICATION RECORD.

This increment adds dependency-free, deterministic reference logic for three software domains:

1. **Observation quality and provenance contract** — source/sensor identity, units, timezone-aware observation/receipt timestamps, freshness, finite values, uncertainty, declared sensor health and calibration/provenance flags. Invalid, stale, future-dated, or unsupported observations HOLD.
2. **Per-camera privacy policy evaluator** — CLOSED, UNKNOWN, FAULT, active/unknown/faulted inhibit, missing independent inhibit, or missing owner physical-open confirmation all BLOCK. Even a complete software precheck does not authorize capture; separate physical/electrical verification is mandatory.
3. **Evidence-linked human-review event records** — severity, evidence references, rationale, acknowledgement/dismissal and reviewer note. Events are in-memory only; no persistent storage, notification delivery, alarm certification, diagnosis or execution authority is provided.

## Function traceability

- MFR-023–MFR-025, MFR-027–MFR-028: privacy decision policy only; no shutter, microphone or storage hardware control.
- MFR-029–MFR-033, MFR-045, MFR-071, MFR-089–MFR-090: observation schema, provenance, freshness, calibration declaration and uncertainty/disagreement inputs only; no sensor or calibration validation.
- MFR-034–MFR-036, MFR-041, MFR-094: event review/acknowledgement data model only; no persistent event history, local UI, notification queue or delivery transport.
- All other MFR functions remain subject to their existing function-specific verification methods and subsystem evidence requirements.

## Explicit non-claims

Passing unit tests establishes only deterministic behavior of these Python functions against synthetic test cases. It does not establish physical shutter operation, independent capture inhibition, sensor calibration, true data provenance, persistence, offline product operation, alert delivery, robot motion, safe stopping, battery/electrical protection, EMC, certification or any MFR implementation/verification PASS. No MFR status is promoted by this software-only increment.


## Supervision increment — 1 January 2027

Added `src/pui89_home/supervision.py` with configurable same-unit sensor disagreement checks, calibration due-date supervision, timestamped heartbeat freshness, threshold-based informational environmental-change review, and software startup self-check contracts.

Related function areas: MFR-016–MFR-018, MFR-029, MFR-031, MFR-045, MFR-048, MFR-068, MFR-071, MFR-089 and MFR-090. These are reference algorithms only. They do not calibrate sensors, validate sensor truth, implement a hardware watchdog, control startup/power, detect actual environmental hazards, or authorise motion. No function status is promoted.


## Additional fail-closed edge cases — 1 January 2027

- Observation receipt timestamps later than the assessment clock are rejected, even when the sensor observation timestamp itself is current.
- Sensor-agreement review requires distinct, non-empty sensor IDs; repeated samples from one sensor cannot be presented as independent agreement.
- Startup software self-check requires all declared software-interface checks (`configuration`, `clock`, `software_integrity`, `storage`, `sensor_inventory`, `privacy_interface`, `safety_interlock_interface`, `power_interface`). These are software interface/status checks only; they do not prove the physical state of any safety interlock, privacy circuit, power path, sensor or hardware watchdog.
- Signed environmental values and finite-difference overflow are handled explicitly by the supervision reference logic. None of these tests grants product, hardware or motion authority.
