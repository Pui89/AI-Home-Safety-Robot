# PUI89 AI HOME — 360° Engineering Implementation

**Date:** 26 December 2026 | **Status:** DOCUMENTED; physical implementation NOT YET VERIFIED  
**Priority:** first physical prototype among six PUI89 products.  
**Research lock:** H01 privacy-preserving identity-free occupancy; H02 sensor-fault-aware multimodal home hazard detection.

## Product envelope and privacy lock
Four-wheel indoor robot using Architecture A as the selected engineering-development candidate (two powered fixed wheels + two passive casters; not frozen for production); provisional owner target W 270 mm × D 320 mm × H 304 mm (not validated/frozen; not approved for manufacture); historical R05 W 260 × D 315 × H 334 mm is reference-only; complete mass target 4–6 kg including battery/hardware; maximum design ceiling 10 kg. Payload TBD until structural, traction, braking and stability calculations. No face recognition, identity inference, demographic inference or persistent cross-session identity. AI HOME is not a replacement for certified smoke/fire/CO/gas/electrical/water-protection devices; consequential alerts require human verification.

## Sensor baseline (candidates)
2D LiDAR for mapping/localization; RGB-D camera for geometry/context; 60 GHz mmWave presence radar (stationary presence capability must be verified per exact model); PIR as low-power motion trigger; ToF for near-field/edge coverage; ultrasonic as supplementary ranging; bumper switches; downward cliff sensors; wheel encoders; IMU; optional hazard-specific certified/rated smoke/gas/CO/water/temperature modules; hardware E-stop, motor disable and battery protection.

## Seven mandatory gates
1. **Component/datasheet:** exact models/datasheets for LiDAR, RGB-D, radar, PIR, ToF, ultrasonic, bumper/cliff, encoders, IMU, hazard modules, motors/drivers, battery/BMS and compute. Verify FOV, range, blind zones, update rate, stationary-presence limits, false alarms, material sensitivity, optical/acoustic/radar interference, power, dimensions, mounting, interfaces and lifecycle. Confirm fit within envelope and mass/power budgets.
2. **Origin/rights:** non-China sourcing applies to sensors, robotics, compute, PCB/electronics, components, models/weights, cloud, dependencies and platforms. Record manufacturer/factory/country and supplier evidence; unknown = HOLD. Verify commercial rights for firmware, models, datasets, CAD and UI. Home images/audio/video require lawful collection, appropriate consent/privacy controls, minimization and per-file provenance/rights. No identity data. SHA-256.
3. **Circuit/PCB:** separate battery/BMS, motor, compute, sensor and safety rails. Calculate startup/stall current, runtime, thermal, fusing, overcurrent/undervoltage, reverse polarity, ESD/EMI and brownout. Define sensor buses/timestamps, charging protection, E-stop and independent motor-disable. Schematic, PCB, BOM, ERC/DRC and power budget required.
4. **CAD:** use locked envelope/mass targets. Position LiDAR for broad scan, RGB-D for floor/obstacle coverage, radar with enclosure/motor interference review, and ToF/cliff sensors to cover near-field/edges; add bumper coverage. Check blind zones, wheel occlusion, privacy angle, cables, ventilation, battery service, centre of gravity, traction, braking and tip stability. Do not set payload before calculations.
5. **Firmware:** sensor drivers, calibration, timestamps, stale-data rejection, health monitoring, wheel odometry/IMU, cliff/bumper response, battery/thermal monitoring, watchdog, comms timeout, safe stop and event logs. H01 remains identity-free. H02 must support SUPPORTED_HAZARD, SUPPORTED_NO_HAZARD and INSUFFICIENT_EVIDENCE; contradictory/faulty inputs must not force confidence.
6. **Simulation/testing:** indoor maps with floors, furniture, reflective/transparent surfaces, edges/stairs, people/pet proxies and changing light. Test localization, depth, radar presence/micro-motion, PIR limits, ToF/ultrasonic failure surfaces, cliff/bumper, slip, battery and thermal. Inject dropout, stuck values, drift, skew, occlusion, contradictions and comms loss. Simulator occupancy/hazard geometry, sensor response and injected faults provide automatic GT; no face identity or pseudo-label GT.
7. **Physical validation:** bench calibration then low-speed indoor tests on controlled floors; supervised obstacle/edge tests with barriers and spotter. Measure stopping distance, cliff margin, bumper response, localization drift, occupancy false alarms including stationary cases, battery runtime, thermal/noise and fault recovery. Validate hazard modules against reference instruments without exposing occupants to hazards. No life-safety/certification claim absent applicable certification.

## Acceptance evidence
Envelope/mass CAD; traction/braking/stability; navigation accuracy; occupancy sensitivity/false alarms and stationary limits; hazard evidence/abstention; privacy audit; cliff/bumper/E-stop/watchdog/motor-disable tests.

## Initial status
G1–G7: **NOT YET VERIFIED**. First-prototype priority does not imply selected parts, PCB, integrated CAD, firmware, executed tests or validated home-safety performance.
