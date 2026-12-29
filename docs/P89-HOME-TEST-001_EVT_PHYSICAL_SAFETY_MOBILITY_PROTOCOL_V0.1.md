# AI HOME — EVT Physical Safety and Mobility Verification Protocol

**Document ID:** P89-HOME-TEST-001  
**Revision:** 0.1 — procedure draft; acceptance limits require design review  
**Status:** NOT AUTHORISED FOR UNSUPERVISED TEST

## 1. Preconditions

- Released test configuration and as-built BOM/serial/lot records.
- Verified material, fastener, wheel, motor, battery and enclosure assembly.
- Signed electrical and mechanical risk assessment.
- Calibrated instruments with calibration IDs and due dates.
- Secured test area, barriers, spotter, fire-safe battery test arrangements and emergency recovery method.
- No people or animals used as obstacles. No occupied-home, public-space or stair testing.
- Approved test speeds, loads, floor samples, fault injection and pass/fail limits before execution.

## 2. E-stop and motor-inhibit tests

| Test ID | Fault / action | Measurement / evidence | Acceptance basis |
|---|---|---|---|
| EST-01 | Press E-stop during stationary powered state | Circuit state, motor output, timestamped log | Drive-producing capability inhibited; no unintended restart |
| EST-02 | Press E-stop at approved low-speed motion | Independent speed/distance measurement | Within approved stop envelope; no uncontrolled motion |
| EST-03 | Release/reset E-stop | Observe motor state | Reset alone must not initiate motion |
| EST-04 | Main application crash | Watchdog and drive output trace | Hardware safe state within approved response time |
| EST-05 | Stale command / comms loss | Inject fault; capture timestamps | Hardware safe state; no stale-motion continuation |
| EST-06 | Safety sensor disconnect / stuck signal | Fault injection and output trace | Defined fail-safe response; fault annunciated |
| EST-07 | Main battery disconnect / brownout | Voltage and motion trace | Defined safe behaviour; no hazardous uncontrolled restart |
| EST-08 | Recovery after fault | Operator steps and logs | Deliberate inspection/reset; no automatic movement |

## 3. Shutter and capture-inhibit tests

| Test ID | Fault / action | Measurement / evidence | Acceptance basis |
|---|---|---|---|
| PRI-01 | Close shutter under backlight | Optical transmission measurement/photo setup | No usable scene capture through aperture; numeric limit approved before test |
| PRI-02 | Shutter position switch open/closed | Independent continuity and state measurement | State readback agrees with physical position |
| PRI-03 | Interlock wire open/short | Fault injection, camera rail voltage/current | Capture path disabled by default on fault |
| PRI-04 | Attempt capture through every API/driver | Application and hardware traces | No image frame available when inhibited |
| PRI-05 | Alternate camera / secondary data path audit | BOM, physical inspection, bus tracing | No unaccounted capture path |
| PRI-06 | Brownout/reboot/watchdog | Rail and capture traces | Capture remains inhibited until valid physical enable |
| PRI-07 | Indicator accuracy | Compare indicator to measured hardware state | Indicator reports actual state, not software command |

## 4. Stopping, stability and mobility tests

| Test ID | Test | Data to record | Acceptance basis |
|---|---|---|---|
| MOB-01 | As-built mass and CoG | Calibrated scales, fixture geometry, mass locations | Matches approved mass budget and calculated support polygon |
| MOB-02 | Wheel reaction / static tip margin | Load cells/scales and controlled tilt fixture | Meets approved margin for all allowed configurations |
| MOB-03 | Straight travel at 0.10/0.20/0.30 m/s | Independent speed/distance/time | No instability; speed limiter verified |
| MOB-04 | Stop from each approved speed | Trigger-to-zero time and distance; floor, load, battery state | Meets signed stop envelope including uncertainty |
| MOB-05 | Turning both directions | Path, wheel lift/unloading, current and stability | No wheel lift or uncontrolled yaw beyond approved limits |
| MOB-06 | Grade up/down | Slope angle, speed, slip, current, stop | Within approved grade ODD and safe-stop requirement |
| MOB-07 | Floor finish matrix | Surface ID, friction condition, repeat runs | Each surface separately accepted; wet/loose surfaces excluded unless qualified |
| MOB-08 | Bumper/cliff/edge response | Trigger coverage, latency and stopping trace | Hazard response meets signed limits |
| MOB-09 | Recovery / manual isolation | Time, force, operator steps, residual energy | Safe manual recovery without unexpected movement |

## 5. Test reporting

Every test record must include:
- test ID, requirement and procedure revision;
- robot serial, hardware revision, software hash, BOM revision;
- operator, witness, date/time and test location;
- instrument manufacturer/model/serial/calibration;
- setup photographs and floor/slope/load/battery condition;
- raw measurements and unedited logs;
- pre-approved acceptance criteria and measurement uncertainty;
- PASS/FAIL/NOT RUN with deviation and corrective-action ID;
- retest reference and independent reviewer sign-off.

Do not mark a test PASS if acceptance criteria were not approved before the test. A simulation, source-code unit test, visual inspection or verbal statement is not a physical test result.
