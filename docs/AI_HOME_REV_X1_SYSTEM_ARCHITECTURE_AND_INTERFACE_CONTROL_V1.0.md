# AI HOME Rev X1 — System Architecture & Interface Control V1.0

**Document ID:** P89-AIH-SYS-001  
**Owner:** GPT/PUI89 Systems Engineering  
**Status:** CONTROLLED ARCHITECTURE BASELINE — COMPONENT INTERFACES HOLD  
**Date:** 29 December 2026

## 1. Architecture intent
Define functional boundaries and safety authority without inventing unselected hardware. GPT/PUI89 is system/design authority. Factory performs physical prototype build only after written G2 and purchase approval.

## 2. Functional decomposition
1. **Mechanical platform:** chassis, enclosure, wheel/drive modules, guards, service access and mounting datums. Exact structure and topology HOLD.
2. **Energy and power:** battery/pack, BMS, charger/dock interface, main isolation, branch protection, power distribution and monitoring. All exact parts and ratings HOLD.
3. **Motion control:** motor drivers, actuators, feedback, deterministic motion inhibit and emergency-stop path. Architecture concept only; exact circuitry HOLD.
4. **Compute and control:** application compute, real-time/deterministic controller (if required), boot and watchdog supervision. Compute partition and exact boards TBD.
5. **Perception/sensing:** only sensors justified by approved use cases; camera inclusion is undecided. No face identification.
6. **Communications:** local wired internal buses and optional wireless links. Radio/protocol/antenna and RF design TBD; offline safe behaviour required.
7. **AI/application software:** perception, event logic, user interaction and logging. AI is non-authoritative for safety.
8. **Privacy/security:** physical shutter and independent capture inhibit if camera used; access control, secure configuration, update/recovery and data minimisation.
9. **Human interface:** user controls, status, fault indication and service mode; exact HMI TBD.

## 3. Logical data/control flow
Sensor inputs → input validation/time stamping → perception and deterministic event logic → application decision → motion request → safety supervisor/interlocks → motor controller/driver → actuators. Feedback returns to the supervisor and application.

The safety supervisor is the authority for motion permission. AI/application software may request motion but cannot bypass a hardware inhibit, E-stop, watchdog or fault latch. Loss of application compute, communications or valid feedback must not cause uncontrolled motion; the final safe state and braking method remain design inputs to be resolved.

## 4. Power architecture (logical only)
Battery/charger interface → pack protection/BMS → main disconnect and primary protection → protected distribution → individually protected branches for compute, sensing, communications, motion and indicators. No voltage, current, wire gauge, fuse, connector or battery rating is assigned until exact components and fault cases are established.

## 5. Interface control requirements
| IF ID | Interface | Controlled fields required before release | Current state |
|---|---|---|---|
| IF-M01 | Wheel/floor | wheel OD/width/material, load, friction, hub, axle, bearing | HOLD |
| IF-M02 | Motor/gearbox | MPN, voltage, torque-speed curve, duty, current, shaft, mounting, mass | HOLD |
| IF-M03 | Frame/enclosure | datums, material/grade, thickness, joining, fasteners, tolerance | HOLD |
| IF-E01 | Battery/BMS | chemistry, cell/pack MPN, voltage, capacity, current, protections, dimensions | HOLD |
| IF-E02 | Power distribution | rail voltages, peak/continuous currents, protection coordination, wiring | HOLD |
| IF-E03 | Charging | charger, connector/contact, polarity, interlock, thermal/fault behaviour | HOLD |
| IF-C01 | Compute | exact board, supported OS/runtime, interfaces, power, thermal, lifecycle | HOLD |
| IF-S01 | Sensors | exact MPN, geometry, calibration, timing, power, privacy state | HOLD |
| IF-R01 | Radio/antenna | band, protocol, module, antenna, placement, cable loss, EMC, loss-of-link response | HOLD |
| IF-H01 | HMI | control semantics, indication, accessibility, fault acknowledgement | HOLD |
| IF-SAF01 | Safety chain | E-stop, inhibit, watchdog, fault latch, reset conditions, safe state | HOLD |

## 6. State model (functional)
- **POWER_OFF:** no commanded motion.
- **BOOT_CHECK:** self-test; motion inhibited.
- **READY_IDLE:** valid self-tests and no latched critical fault; motion remains user-commanded.
- **ACTIVE_SUPERVISED:** motion permitted only while safety supervisor conditions remain valid.
- **PRIVACY_DISABLED:** capture inhibited; camera shutter closed if fitted; motion capability is independent of capture state unless later hazard analysis requires otherwise.
- **FAULT_LATCHED:** motion request rejected; fault recorded; reset requires defined safe conditions.
- **SERVICE:** motion inhibited; service actions require explicit controlled procedure.
- **CHARGING:** motion inhibited; charge interlock active.
- **EMERGENCY_STOP:** motion inhibited by independent stop path; restart requires deliberate reset and self-check.

Transition timing, stop category, braking implementation, fault codes and reset semantics remain TBD pending component selection and hazard analysis.

## 7. Software boundary and deployment
Separate safety-related deterministic control from non-safety AI/application functions. Define versioned internal APIs, message schemas, timestamps, units, validity flags, watchdog heartbeat, command timeout and fault semantics before integration. ROS 2 or another middleware is not selected as a production dependency until platform compatibility, security, resource use and licence review are complete.

## 8. Interface evidence and release criteria
An interface can be promoted from HOLD only when exact MPN/revision, official datasheet and drawing, electrical/mechanical limits, connector/pinout, mounting, mass, thermal envelope, origin evidence and change status are reviewed. Every connection requires polarity/keying, pin numbering, signal levels, protection, cable type/length, grounding/shielding and service access. Unspecified values remain TBD.

## 9. Architecture risks and open decisions
Open: two-controller versus single-controller design; drive topology; braking and E-stop implementation; battery chemistry and charging; sensor set; camera decision; compute; local radio; dock; HMI; enclosure material and ingress protection. No final schematic, PCB, wiring harness or manufacturing drawing can truthfully be released until these interfaces close.

## 10. Release
Architecture and logical safety authority are documented. Physical interfaces and implementation remain HOLD. This document is not a wiring instruction or manufacturing release.
