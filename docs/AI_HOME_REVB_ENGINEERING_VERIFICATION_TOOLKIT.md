# AI HOME Rev B — Engineering Verification Toolkit (Input-Driven)

**Status:** IMPLEMENTED as calculation scaffolding; NOT a validated design, safety case, or component selection.  
**Scope:** Preliminary static support-polygon screening, first-order drive torque estimation, and duty-cycle power/runtime arithmetic.  
**Inputs:** No product dimensions, mass distribution, wheel geometry, battery capacity, motor ratings or operating limits are assumed by the functions. The example tests use synthetic values only.

## 1. Mechanical screening

`src/pui89_home/mechanical_sizing.py` provides:

- `estimate_static_stability(...)`: computes CG projection margins inside a rectangular support polygon and simple geometric tip-angle estimates.
- `estimate_wheel_torque_nm(...)`: estimates per-driven-wheel tractive torque from total mass, wheel radius, driven-wheel count, grade, rolling resistance, acceleration and drivetrain efficiency.

**Limitations:** static level-floor geometry only; no dynamic tipping, suspension, wheel compliance, floor irregularity, payload movement, structural deformation, braking, motor thermal limits, gearbox peak ratings or safety factors. The computed values are screening estimates, not approved design values. Never use them alone to select a motor or authorise movement.

## 2. Power and runtime arithmetic

`src/pui89_home/power_budget.py` computes duty-cycle weighted average load, nominal pack energy, estimated usable energy and arithmetic runtime from explicit user-supplied inputs.

Runtime is only a planning estimate. It does not model battery discharge curves, BMS cutoffs, temperature, ageing, transient loads, motor stall, conversion variation or workload variation. A physical runtime claim requires representative measurements and retained raw data.

## 3. Input discipline

- Populate inputs only from controlled CAD, exact manufacturer datasheets, measured loads, and documented operating requirements.
- Record units, source URL/document, revision, date, uncertainty and reviewer beside every engineering input.
- Unknown inputs remain TBD; do not replace unknowns with plausible-looking defaults.
- Do not infer component suitability from a torque or runtime calculation alone.
- Keep the physical E-stop and safety-related stop path independent of this software.
- No AI model output may directly energise an actuator.
- No China-origin materials/components/equipment or prohibited ownership/partnership supply chain; no BOM candidate is approved by this toolkit.

## 4. Local test command

`pytest -q tests/test_mechanical_sizing.py tests/test_power_budget.py`

Tests are unit tests for arithmetic and input validation only. They do not establish physical performance or product safety. They must be run in the project environment before claiming PASS.
