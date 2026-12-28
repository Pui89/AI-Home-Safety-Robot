# AI HOME Mission Orchestration V1.0

Status: SOFTWARE REFERENCE IMPLEMENTATION — NOT HARDWARE QUALIFIED

## Implemented
- Deterministic mission modes: IDLE, PATROL, ZONE_WATCH, RETURN_TO_DOCK, SAFE_HOLD, COMPLETE.
- Explicit events for start, interrupt, resume, cancel, waypoint completion, docking and safety-fault recovery.
- Per-zone waypoint plans and ordered waypoint acceptance.
- Unknown zones and out-of-order waypoint events are rejected.
- Safety faults latch SAFE_HOLD. Clearing requires healthy diagnostics and an explicit clear event; a new mission must then be started.
- Snapshots expose the next waypoint, completed waypoints and reason codes.
- Every snapshot hard-codes actuator_authority=false.

## Deliberate limitations
- This is an orchestration state machine, not navigation, localization, SLAM, obstacle avoidance, route execution, docking control or a safety-certified controller.
- Waypoint-reached and docked events are assumed inputs; they are not verified against sensors.
- No ROS 2 nodes, persistence, clock synchronization, multi-floor map registration, remote command authentication or hardware drivers are included.
- No physical movement or charging command is emitted. A separately engineered and validated safety controller must own actuator authorization.

## Qualification still required
Integrate with a real mission planner and sensor-backed event sources; test stale/replayed events, power loss/restart, corrupted mission state, communications loss, map/zone mismatch, watchdog expiry and emergency-stop chain. Verify all safety functions on the physical prototype before any motion testing.
