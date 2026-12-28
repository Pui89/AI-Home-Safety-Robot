# AI HOME Autonomy Software Stack — Implementation & Verification Boundary

**ID:** AIH-AUTONOMY-STACK-001  
**Revision:** 1.0  
**Status:** SOFTWARE REFERENCE IMPLEMENTED / PRODUCT INTEGRATION HOLD

## Implemented software components

| Capability | Module | Implemented behavior | Not yet established |
|---|---|---|---|
| Anonymous tracking | `AnonymousTracker` | Ephemeral IoU association, expiry, no identity fields | Camera inference, occlusion/re-ID robustness, privacy validation |
| Mapping | `OccupancyGrid` | 2-D log-odds map updates from range rays and externally supplied pose | SLAM pose estimation, loop closure, scan matching, drift correction |
| Path planning | `AStarPlanner` | 8-connected A* over known-free cells; unknown blocked by default; diagonal corner cutting blocked | Dynamic costmaps, footprint inflation, kinodynamic constraints, motor execution |
| Dynamic prediction | `ConstantVelocityPredictor` | Bounded constant-velocity short-horizon estimate | Multi-object benchmark, uncertainty model, learned prediction |
| Patrol scheduling | `PatrolScheduler` | Priority/revisit scheduling of named waypoints | Zone coverage, dwell execution, floor maps, mission interruption/resume |
| Self-diagnostics | `SelfDiagnostics` | Sensor, battery, thermal, motor-fault and watchdog health summary | Real device telemetry, fault injection at hardware, safety-rated response |
| Docking | `DockingController` | Beacon/alignment/contact/charge-current state machine | Dock sensor driver, charger handshake, motion control, physical docking |
| Performance monitoring | `PerformanceMonitor` | Bounded rolling metrics | CPU/GPU/RAM/latency telemetry collectors and long-run profiling |
| Camera azimuth coverage | `camera_azimuth_coverage` | Idealized horizontal-angle union and blind-gap calculation | Vertical FOV, lens distortion, body occlusion, calibration, physical sweep |
| 150 m² route scenario | `simulate_floor_coverage` | Idealized boustrophedon waypoint lattice and route length; coverage_fraction intentionally null | Robot footprint, obstacle map, missed coverage, localization, real-world test |

## Safety architecture boundary

Every planner, tracking, docking and runtime output is informational/proposal-only. No motor, brake, E-stop, charger relay or other actuator API is exposed. Independent hardware safety functions must remain outside AI control. Any invalid/unknown health input must produce degraded safe hold.

## Mapping versus SLAM

The occupancy mapper consumes an externally supplied `Pose2D`. It is not SLAM. A true SLAM implementation still requires selected and provenance-approved range/IMU/odometry sensors, timestamp synchronization, extrinsic calibration, scan matching or visual-inertial estimation, loop closure, map/pose uncertainty, and recorded datasets. No SLAM PASS is claimed.

## Verification

Run the software unit tests:
```bash
python -m unittest discover -s tests -p 'test_ai_home_autonomy.py' -v
```

24 autonomy unit-test methods have been authored. These are deterministic software tests only and have not yet been executed in the repository runtime. The 360° and 150 m² functions are idealized analysis tools; the 150 m² scenario deliberately reports no coverage fraction. Passing them would not verify camera coverage or robot patrol coverage. Product gates require, at minimum:
1. sensor-specific bench characterization and calibration;
2. complete component CAD and optical FOV/occlusion ray tracing;
3. independent physical 360° target sweep;
4. mapped 150 m² floor with obstacles/no-go zones and independently measured coverage;
5. SLAM ground-truth trajectory and map-drift benchmark;
6. dynamic obstacle and prediction dataset with conservative-yield tests;
7. docking cycles under varied battery/contact/alignment/fault conditions;
8. fault injection and watchdog/interlock tests;
9. sustained resource, thermal and battery profiling;
10. safety and cybersecurity evidence reviewed against target market requirements.

**Factory production release, CE/EU placement, physical 360° verification, 150 m² per-floor verification and non-China BOM remain HOLD / NOT TESTED / NOT VERIFIED.**
