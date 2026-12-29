# PUI89 AI HOME — Home/Away Privacy Modes & Multi-Sensor Home Awareness
**Document ID:** PUI89-AIHOME-PRIVACY-SENSOR-ARCH-V1.0  
**Status:** SPECIFIED / PROPOSED — NOT IMPLEMENTED OR VALIDATED  
**Scope:** Product requirements and software/hardware architecture proposal.

## 1. Product intent
PUI89 AI HOME is intended to help residents understand selected conditions inside an authorised home environment. It combines privacy-controlled visual perception (when explicitly enabled) with non-imaging environmental and condition sensors. It reports observations and uncertainty so a resident can decide what to do. It is not a certified alarm, emergency-response service, building inspector, or substitute for certified household protection devices.

## 2. Operating modes and privacy control
The system shall provide clearly visible, resident-controlled modes:

| Mode | Camera and visual AI | Non-imaging sensors | Alerts |
|---|---|---|---|
| HOME / PRIVACY | Camera disabled; physical lens shutter closed; visual capture and visual inference stopped | May remain active only if the resident has enabled the relevant sensor groups | Local condition alerts remain available for enabled sensors |
| AWAY / MONITOR | Camera may operate only when explicitly armed by the resident or a resident-approved schedule, and only in authorised areas | Enabled sensor groups continue monitoring | Evidence-based alerts may be sent to resident-approved destinations |
| FULL PAUSE / OFF | Camera disabled and monitoring paused | Monitoring paused except independent certified safety devices | Clearly report that AI HOME monitoring is paused |

Requirements:
- Provide a direct, easy-to-reach physical camera privacy shutter. Software must not be able to reopen or override the shutter.
- Show an unmistakable camera-active indicator whenever the camera is powered for capture. The indicator must be tied to camera power/enable state, not merely an application setting.
- Provide a physical master pause/off control and a clear on-device status display.
- No remote user, cloud service, AI agent or automation may activate the camera or change HOME to AWAY without an explicit resident-authorised policy.
- Do not use face recognition, biometric identification, emotion inference, identity matching or resident profiling to decide whether the home is occupied.
- Prefer a resident-operated HOME/AWAY control or a resident-approved schedule. Optional non-imaging occupancy cues may be evaluated only with explicit consent and must not silently override the privacy mode.
- When the camera shutter is closed, visual capture and visual inference must remain unavailable. Do not imply that the camera is active simply because other sensors remain active.
- Raw indoor video must not be uploaded or shared by default. Local-first processing and data minimisation are the design goals.

## 3. Sensor groups
All items below are candidate design elements. Exact models, quantities, placements, interfaces, costs, origins, licences and safety approvals remain TBD until screened and approved.

### 3.1 Visual and proximity perception — AWAY mode only
- RGB camera, optionally paired with a depth sensor, for authorised-area scene understanding.
- Proximity / ranging sensors for near-field obstacle and object-presence cues.
- AI may detect broad person/object presence, movement and scene changes. It must not identify a person or infer intent or threat.
- Camera coverage should be limited to resident-authorised areas and avoid private spaces where possible.

### 3.2 Vibration and impact
- Candidate fixed vibration sensors / accelerometers on selected doors, windows, cabinets or equipment, plus an onboard IMU for robot condition and movement.
- Signal processing may identify changes from a commissioned baseline, such as repeated impacts, unusual vibration patterns or possible tampering indicators.
- Vibration is contextual evidence only. The system must not label an event as a break-in or structural defect without corroboration and human review.
- The robot's own IMU cannot, by itself, guarantee detection of vibration throughout the entire house; room-level coverage requires appropriately placed sensor nodes.

### 3.3 Moisture, water and humidity
- Point water-leak probes near selected risk locations (for example, under sinks or near a washing machine).
- Relative-humidity and temperature sensors for room-condition trends.
- AI may flag a leak-probe activation, unusual humidity trend or sensor disagreement. It must distinguish measured readings from inferred causes.

### 3.4 Electrical and equipment condition
- Use only approved, non-invasive monitoring interfaces or certified third-party sensor products selected after electrical-safety review.
- Do not connect the robot directly to mains wiring, open electrical panels, switch breakers, operate valves or control appliances.
- AI HOME is not an electrical fault diagnosis or fire-detection replacement.

### 3.5 Other optional environmental inputs
- Light-level, ambient-temperature and supported certified alarm-interface signals may be considered after compatibility, privacy and safety review.
- Microphone/audio monitoring is not part of the default design. Any future audio feature requires separate explicit consent, a visible status indication, a defined purpose and retention limits.

## 4. What the AI does
1. **Perception:** interprets authorised camera frames in AWAY mode and reads supported sensor measurements.
2. **Signal analysis:** filters noise, extracts vibration features and checks sensor health, timestamps and missing data.
3. **Sensor fusion:** compares independent evidence, such as a water probe plus a humidity change, without treating correlation as proof.
4. **Anomaly detection:** flags deviations from a resident-approved baseline and known safe operating ranges.
5. **Context and uncertainty:** explains what was measured, what the model suspects, confidence/quality limits and what remains unknown.
6. **Alert generation:** prepares concise Thai/English notifications with time, location/zone, source sensor and recommended human check.
7. **Safe operation:** applies deterministic privacy and safety gates. If the camera mode is HOME/PRIVACY, visual inference is blocked regardless of an AI request.

AI must not autonomously confront people, lock doors, unlock doors, operate breakers, shut off gas/water, control cooking appliances, contact emergency services as a substitute for the resident, or make consequential decisions about people.

## 5. Proposed data flow
**Sensors → timestamping and health checks → local preprocessing → modality-specific AI → evidence fusion and uncertainty → deterministic privacy/safety gates → local event log → resident-reviewed alert.**

- Process locally where the selected compute platform permits.
- Keep separate records for raw measurement, AI interpretation and human-confirmed outcome.
- Store only the minimum data needed for the user-selected purpose and retention period.
- Encrypt stored data and authenticated communications; define access control, update security and deletion procedures before implementation.
- If a sensor is offline, stale, noisy or contradictory, report the limitation rather than inventing a normal reading.

## 6. Example alert language
- **Water:** “Possible water detected by the leak sensor under the kitchen sink at 14:32. Please inspect the area.”  
- **Vibration:** “Unusual vibration pattern detected at the front window sensor at 02:14. Cause not confirmed; please review.”  
- **Humidity:** “Bedroom humidity has remained above the configured threshold. Check ventilation or possible moisture sources.”  
- **Visual (AWAY mode only):** “Movement/person-shaped object detected in the authorised entrance area at 21:08. Identity and intent are unknown.”  
These are examples of proposed alert wording, not demonstrated system outputs.

## 7. Failure and safety behaviour
- Camera privacy shutter closed or camera disabled: visual monitoring is unavailable and must be shown as unavailable, not as normal.
- Sensor fault, stale data, low battery, lost connection or uncertain inference: raise a health/uncertainty status and avoid false reassurance.
- Loss of network: preserve only supported local functions and state that remote alerts may not be delivered.
- Do not claim whole-home coverage unless sensor placement and coverage are measured and verified.
- Certified smoke, fire, carbon-monoxide, gas, electrical and water-protection devices remain the primary safeguards. Never delay evacuation or emergency procedures for AI analysis.

## 8. Verification plan — not yet executed
Required tests before capability claims:
- Verify physical shutter blocks the lens and cannot be reopened by software, remote commands or automation.
- Verify camera power/indicator behaviour and that visual data is not captured or processed in HOME/PRIVACY mode.
- Verify HOME/AWAY transitions, user permissions, schedule boundaries, restart behaviour and network-loss behaviour.
- Bench-test each vibration, leak, humidity, temperature and proximity sensor against known reference conditions.
- Measure detection performance, false alarms, missed events, latency, sensor-fault handling and coverage by room/zone.
- Test data minimisation, retention/deletion, access control, encryption and local-only operation.
- Run supervised household trials only after risk assessment and resident consent.

## 9. Current maturity and exclusions
**SPECIFIED / PROPOSED ONLY.** This document defines a target architecture and verification plan. It does not establish that cameras, sensors, AI models, privacy controls, alerts or hardware have been installed, integrated, trained, tested or validated. No physical prototype or certified safety performance is claimed.

## 10. Design principles
Privacy by design · local-first · non-identifying perception · sensor diversity · evidence provenance · uncertainty-aware alerts · human oversight · fail-safe behaviour · commercial-use rights and origin screening for all selected components and datasets.

---

## Document ownership and completion rule

**Document owner and authoring responsibility: GPT/PUI89.** GPT/PUI89 is responsible for preparing, maintaining, reconciling and technically reviewing this document and its linked engineering evidence. The factory is not the author or design owner; its role is limited to executing the released physical prototype build and returning factual as-built, inspection and physical-test records. GPT/PUI89 will incorporate and evaluate those records in the controlled documentation set.

A document is not considered technically closed merely because it has been drafted. Closure requires its stated inputs, evidence, calculations, reviews, traceability and acceptance criteria to be complete. Unknown values remain TBD/HOLD; no invented MPN, dimensions, origin, performance, test result or certification may be inserted to create an appearance of completion. This document does not authorise procurement, fabrication or physical testing.
