# AI HOME Engineering Calculation Kernel v0.1

**Document ID:** PUI89-AIH-CALC-001  
**Date:** 1 January 2027  
**Applies to:** AI HOME Prototype 1 / engineering development  
**Status:** SOFTWARE CALCULATION REFERENCE — NOT DESIGN APPROVAL / NOT FOR MANUFACTURE

## Purpose

Provide deterministic, unit-explicit, dependency-free calculation functions for work that can be advanced before exact production components are selected. Inputs are never inferred from a product concept, vendor nationality, placeholder BOM line or synthetic fixture.

Implementation:
- `tools/ai_home_engineering_calculations.py`
- `tools/audit_ai_home_mass_properties.py`
- `engineering/one-person-build/AI_HOME_MASS_PROPERTIES_INPUT.csv`
- `tests/test_ai_home_engineering_calculations.py`

## Implemented calculation contracts

### 1. Mass properties and centre of gravity

For component \(i\), with mass \(m_i\) and centre coordinates \((x_i,y_i,z_i)\) in one common controlled datum:

\[
M=\sum_i m_i,\quad
x_{CoG}=\frac{\sum_i m_i x_i}{M},\quad
y_{CoG}=\frac{\sum_i m_i y_i}{M},\quad
z_{CoG}=\frac{\sum_i m_i z_i}{M}
\]

Accepted rows require a unique component ID, the same coordinate-frame ID, positive finite mass, finite coordinates, an allowed evidence-source class, evidence reference plus SHA-256 syntax, `APPROVED` review status, reviewer, ISO review date and approval reference. The code does not authenticate the referenced evidence or prove that the row matches the physical assembly.

The nominal product target is 4–6 kg and the stated hard ceiling is 10 kg. A result outside 4–6 kg is review-required; a result above 10 kg is a hard-ceiling failure. A result inside the band is only a calculation result, never product verification or release approval.

The controlled input CSV is intentionally header-only. The present audit therefore returns HOLD and does not invent mass or CoG values.

### 2. Longitudinal drive-demand estimate

The idealised straight-line model calculates:

\[
F_g=mg\sin(\theta),\quad
F_{rr}=mgC_{rr}\cos(\theta),\quad
F_a=ma
\]

\[
F_{total}=F_g+F_{rr}+F_a,\quad
T_{wheel}=\frac{F_{total}r}{N\eta},\quad
P_{mech}=\max(0,F_{total}v)
\]

Inputs are explicit SI units: kg, m, m/s², m/s, m and degrees. It does not model turning, transient loads, wheel slip, tyre deformation, uneven floors, drivetrain temperature, motor curves, gearhead limits, braking, traction limits, or safety factors. It cannot select a motor or prove mobility.

### 3. Stopping-distance estimate

\[
d_{reaction}=v t_r,\quad
d_{brake}=\frac{v^2}{2a_b},\quad
d_{total}=d_{reaction}+d_{brake}
\]

The deceleration must come from a separately reviewed design input or controlled physical measurement. The formula is not a braking-system design, stopping-distance guarantee, E-stop validation or safety acceptance result.

### 4. Battery runtime estimate

\[
t_{hours}=\frac{E_{nominal}\,f_{usable}\,\eta_{conversion}}{P_{average}}
\]

This energy-balance estimate excludes cell ageing, temperature, discharge-rate effects, BMS reserve, peak loads, motor duty cycle, converter curves, charging limits and battery safety. It does not select chemistry, pack topology, BMS or charger.

### 5. One-dimensional tolerance stack

Supports worst-case sum and root-sum-square (RSS) magnitude calculations for explicitly supplied non-negative linear tolerances. It does not perform GD&T, datum simulation, directional vector stacks, geometric variation, statistical distribution validation, assembly fit or dynamic swept-volume analysis.

### 6. Single-node steady-state thermal estimate

\[
\Delta T=P\theta,\quad T_{estimated}=T_{ambient}+\Delta T
\]

The thermal resistance and dissipation must come from reviewed evidence. This is not a transient thermal model, enclosure CFD, battery thermal-runaway analysis, component derating assessment or thermal qualification.

## Fail-closed behaviour and tests

The functions reject missing, non-finite, boolean-as-number, out-of-range, duplicate-ID, mixed-datum, unreviewed and malformed evidence inputs. Tests use clearly synthetic fixtures and do not populate the production mass register.

The current unit test file covers formula results, bounds, invalid data, evidence completeness, datum consistency and the empty production register. The repository's full test suite must be run on the exact commit before claiming CI PASS.

## Status and limitations

- Calculation kernel: implemented; local isolated test execution: 26/26 PASS on a temporary test repository with a header-only register.
- Production mass/CoG inputs: 0 approved rows; HOLD.
- Drive, stopping, battery and thermal inputs: no approved production component/design values supplied; no product result claimed.
- No FEA, tolerance stack against released drawings, measured mass, calibrated instrument evidence, physical braking test, battery test, thermal chamber test, physical EVT or Manufacturing Release is claimed.
- No supplier contact, RFQ, purchase, sample, paid service, energising, charging, powered movement or fabrication is authorized.

**Disposition:** SOFTWARE CALCULATION KERNEL IMPLEMENTED / PRODUCT ENGINEERING HOLD / NOT FOR MANUFACTURE.
