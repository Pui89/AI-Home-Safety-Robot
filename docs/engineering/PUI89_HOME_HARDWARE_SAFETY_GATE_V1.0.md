# PUI89 AI HOME — Hardware Safety Gate Addendum V1.0

**Status:** SPECIFIED — NOT IMPLEMENTED IN HARDWARE; NOT TESTED; NOT VALIDATED  
**Parent standard:** PUI89 Robotics & Mobile Systems Hardware Safety Gate V1.0

## Product-specific scope
Compact four-wheel indoor assistant for common-area home-condition awareness, change/anomaly detection, and privacy-conscious alerts. It is not a medical device, caregiver substitute, certified fire/smoke/gas/CO/electrical protection system, or private surveillance/enforcement system.

## Required mobility and structure checks
- Verify tip stability with battery and sensor configurations, floor transitions, thresholds, turning, stopping, and foreseeable contact.
- Establish payload, centre of gravity, wheel traction, braking/stopping distance, caster behavior, wheel entrapment, pinch protection, bumper response, and maximum safe speed.
- Define indoor operating surfaces, doorway/threshold limits, stair/edge detection and physical prevention. A software-only edge detector is not an adequate fall-prevention barrier.
- Verify low-speed contact force limits and safe stop when a child, pet, object, or person enters the path.
- Ensure manual recovery and physical power isolation are accessible.

## Privacy and sensing requirements
- No face recognition or identity profiling by default. No private-room recording or continuous audio retention by default.
- Provide visible camera state, physical privacy shutter or equivalent hardware disable, local-first processing, access control, retention/deletion policy, and explicit user-controlled activation.
- RGB/depth/thermal/acoustic/environmental sensing must be specified by purpose and limitation. Do not claim gas, CO, smoke, fire, or electrical hazard detection without separate appropriately qualified sensors and verification.
- Separate observation from AI interpretation; uncertain or missing evidence must produce UNKNOWN/ABSTAIN rather than an alarm presented as fact.

## Controlled-test prerequisites
Use an unoccupied test area first, then a supervised indoor mock-up with representative thresholds, furniture, lighting, and benign obstacles. Do not test in an occupied home or rely on this robot as a safety alarm. Keep certified household safety devices independently operational.

## Product acceptance evidence
Stability and braking; edge/stair prevention; wheel/pinch guarding; contact response; manual isolation; sensor calibration/failure; privacy shutter and data lifecycle; offline Safe Hold; nuisance/missed-alert evaluation; signed controlled-test approval. All are currently NOT YET VERIFIED.
