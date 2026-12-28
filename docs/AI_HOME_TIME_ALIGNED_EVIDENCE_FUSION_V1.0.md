# AI HOME Time-Aligned Evidence Fusion V1.0

**Status:** SOFTWARE SCAFFOLD IMPLEMENTED / TEST EXECUTION NOT VERIFIED  
**Purpose:** Deterministic alignment of independently timestamped sensor evidence using externally measured clock synchronization records with explicit clock-domain and clock-sync IDs.

## Implemented contract

- Requires a per-source clock record with offset to a reference clock, uncertainty, measurement time, expiry, synchronization flag and sensor-calibration ID and distinct clock-sync ID.
- Rejects missing, unsynchronized, expired, high-uncertainty, stale, future, degraded, uncalibrated or provenance-free evidence.
- Applies the supplied clock offset to each source timestamp and enforces a cross-modal skew limit.
- Groups evidence by an explicit semantic key; it never compares unrelated labels or units.
- Preserves source observations and conflicts. Categorical disagreement becomes CONFLICT; numeric disagreement beyond the configured tolerance becomes CONFLICT.
- Numeric values within tolerance are marked CONSISTENT_WITHIN_TOLERANCE; they are not averaged and no representative value is fabricated.
- Unit mismatch, type mismatch, excessive skew and unsupported values produce UNKNOWN.
- Reports rejected evidence reasons and observed maximum skew; actuator authority is always false.

## Required integration inputs

Clock offset and uncertainty must come from a separately validated synchronization process. This module does not measure clock offset, discipline clocks, authenticate devices, calibrate sensor geometry, estimate modality-specific uncertainty, or infer semantic equivalence. Tolerances must be approved per semantic key and unit; a default zero tolerance is deliberately conservative.

## Limitations and release

This is not a ROS 2 node, probabilistic Bayesian fusion, tracking engine, safety controller or physical sensor integration. Twenty deterministic test methods are authored but not executed in this change. No model inference, HIL, physical test or GitHub Actions workflow was run. AI HOME integration and factory release remain HOLD.
