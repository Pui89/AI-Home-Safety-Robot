# AI HOME Mission Checkpoint & Restart Recovery V1.0

**Status:** SOFTWARE IMPLEMENTED / RESTART AND HARDWARE QUALIFICATION HOLD

## Implemented
- Versioned JSON checkpoint with canonical serialization and SHA-256 integrity digest.
- Checkpoint binds to the exact allowed-zone and waypoint-plan fingerprint; changed plans reject old state.
- Duplicate JSON keys, oversized payloads, malformed schema, invalid modes, unknown zones, invalid progress, stale/future timestamps and integrity failures are rejected.
- Recovered state is ALWAYS placed in latched SAFE_HOLD. It is never automatically resumed after process restart.
- Explicit fault clear is required and the existing mission state machine then requires a new mission.
- Restore results have actuator_authority=false.

## Important security and safety limits
- SHA-256 digest detects accidental corruption; it is not a keyed MAC or digital signature and does not authenticate a checkpoint against a malicious editor.
- Checkpoint storage, access control, atomic writes, filesystem durability, encryption, secure boot and rollback protection are not implemented.
- The checkpoint contains mission metadata and waypoint progress, not raw sensor data or personal identity.
- No ROS 2 lifecycle integration, power-loss test, filesystem fault injection, clock-trust mechanism, HIL or physical test is claimed.
- The current state machine clears mission progress after explicit safety-fault clearing; no automatic continuation is allowed.

## Qualification
The 14 checkpoint test methods are authored but not run in the repository. Validate crash consistency, truncation, replay, tampering, plan migration, clock anomalies and restart recovery on the target computer before enabling persistence in a product build. Product release remains HOLD.
