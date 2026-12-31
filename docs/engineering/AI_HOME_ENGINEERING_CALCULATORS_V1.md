# AI HOME — Engineering calculator module v1
Status: preliminary software calculations; not product validation or a manufacturing release.

Included: 150 m²/floor robot allocation, grade + rolling-resistance traction estimate, per-driven-wheel torque estimate, idealized braking distance, and battery runtime estimate.

All inputs must be replaced with measured/approved values: complete mass, wheel radius, number of driven wheels, measured rolling resistance, maximum operating slope, drivetrain efficiency, battery usable energy, system efficiency, average power and measured deceleration. Braking formula excludes control delay, wheel slip, surface variation and actuator limits. Runtime is an energy-budget estimate, not a measured runtime.

The 150 m² rule is a planning allocation only. It does not prove complete coverage, navigation reliability, detection performance or absence of blind spots. Do not use these functions to authorize physical motion or certify safety.
