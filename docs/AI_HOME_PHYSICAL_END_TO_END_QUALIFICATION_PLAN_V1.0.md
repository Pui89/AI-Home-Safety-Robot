# AI HOME Physical & End-to-End Qualification Plan

**Document ID:** AIH-PHYS-QUAL-001  
**Revision:** 1.0  
**Status:** TEST PROCEDURE / NO PHYSICAL RESULTS

This plan is the AI HOME-specific qualification campaign. It is not a generic AI benchmark. Every test requires a serialised physical robot, released sensor/firmware configuration, calibrated instruments, approved test environment, risk controls, raw logs and signed review.

## A. Preconditions common to all physical tests

- Prototype must pass design review and mechanical/electrical inspection.
- Exact BOM, firmware/model hashes, wiring and calibration files are frozen and traceable.
- All components and production inputs must pass PUI89 Zero-China-Origin / Zero-China-Control evidence review. Unresolved origin/control = HOLD.
- Independent E-stop, motor-disable, cliff protection, bumper and battery protection must be verified before autonomous movement.
- Use a supervised, controlled test area with a human safety operator and recovery procedure.
- Record robot serial, configuration hash, test date, ambient conditions, floor surface, instrument calibration, operator, raw data and deviations.
- No person or pet is used as a moving target in early tests; use safe target surrogates.

## B. Physical 360° environment coverage

**Objective:** establish actual horizontal and vertical detection coverage, blind zones and occlusion for every approved camera/ranging sensor.

1. Freeze exact camera/lens/sensor part numbers, mounting coordinates, optical intrinsics, extrinsics and time-sync calibration.
2. Place robot stationary at a marked centre point. Define safe target surrogates at at least three heights (low obstacle, seated/person torso, standing-person height) and multiple ranges (near, mid, maximum claimed).
3. Sweep targets around a full azimuth circle at a controlled angular increment; record every target angle/range/height and whether each sensor detects it.
4. Repeat with robot shell, bumper, wheels, harness and all covers installed; repeat with representative lighting and reflective/low-texture surfaces.
5. Compute per-height/per-range detection coverage, blind-gap start/end angles, miss rate, false detections, latency and uncertainty.
6. Repeat after power cycle and calibration reload. Compare simulated FOV and measured results.

**Acceptance:** approved requirement thresholds must be set before test. No blanket “360° coverage” claim is allowed if any required height/range has an uncovered blind sector or a failed critical sensor. A four-camera azimuth union calculation is not physical coverage evidence.

## C. 150 m² per-floor mission verification

**Test area:** surveyed 15 m × 10 m floor (150 m²), with independently measured geometry. Record floor plan and coordinate reference.

1. Create an obstacle-free baseline map, then separate scenarios with representative furniture, narrow passages, chair legs, cables, reflective surfaces, glass, rugs, thresholds, people surrogates, no-go zones and closed/open doors.
2. Establish independent ground-truth robot pose/coverage using surveyed markers or an external measurement system; do not use the robot's own map as the sole truth.
3. Run full hybrid mission: commissioning, map creation, zone-watch, autonomous patrol, event interruption, safe yielding, resume, alert, return-to-dock and recovery.
4. Log planned route, executed trajectory, sensor coverage swath, visited cells, missed cells, obstacle clearance, localization error, stop events, mission completion, runtime and battery reserve.
5. Repeat at least 20 runs per approved scenario with varied start poses and controlled obstacle changes.
6. Calculate actual area coverage using the validated robot/sensor footprint and ground-truth map; report unvisited area, repeat coverage, route efficiency, collisions/contact, false stops and intervention count.

**Acceptance:** 150 m² is a target scenario, not an assumption. The robot must meet pre-approved coverage and safety thresholds on the physical floor. A waypoint lattice, planned route length or simulated empty rectangle is not proof of per-floor coverage.

## D. SLAM and navigation qualification

- Benchmark pose and map against independent ground truth over loops, long corridors, feature-poor areas, glass, repeated textures, lighting changes and dynamic obstacles.
- Report translational/rotational drift, map alignment error, loop-closure success/failure, relocalization time and uncertainty.
- Test odometry degradation, IMU bias, range dropout, timestamp skew, sensor occlusion and wheel slip.
- Validate unknown-space blocking, footprint inflation, diagonal corner constraints, emergency stop, replanning and dead-end recovery.

## E. Anonymous tracking and dynamic prediction

- Use consent-free inert target surrogates and privacy-safe test data.
- Measure track continuity, ID switches, fragmentation, false tracks, missed tracks, latency and track expiry after occlusion.
- Verify no face recognition, identity inference, biometric template, persistent cross-session ID or unnecessary image retention.
- Measure prediction error by horizon and object motion class; test conservative yielding when confidence is low.

## F. Diagnostics, docking and performance

- Inject sensor unplug/stale/frozen values, invalid timestamps, bus loss, battery telemetry faults, over-temperature, motor fault and watchdog loss.
- Verify independent hardware safety response and fail-closed system state.
- Perform docking approach/contact/charge verification across alignment offsets, floor friction, battery states and interrupted charging; test no-charge, overcurrent, thermal and contact bounce faults.
- Profile CPU, GPU, RAM, storage, bus bandwidth, camera frame rate, end-to-end latency, thermal steady state, battery runtime and degraded-mode operation during long endurance runs.

## G. Required evidence package

For every test: Test ID, requirement ID, revision, serial number, setup drawing, risk assessment, calibration certificates, raw CSV/rosbag/video where permitted, logs, calculation script/hash, pass/fail decision, deviations/NCR, reviewer and approval.

## H. Current status

No physical prototype evidence is attached to this plan. Physical 360° verification = NOT TESTED. 150 m² per-floor verification = NOT TESTED. SLAM accuracy, navigation, docking, runtime, thermal, endurance and hardware fault-injection = NOT TESTED. Factory production release and EU market placement/CE = HOLD.
