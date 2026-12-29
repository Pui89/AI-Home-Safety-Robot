# AI HOME — Drive Load Distribution & Duty Screen V0.1
**29 Dec 2026 | GPT calculation aid | PASS-LIMITED arithmetic only**

## Correction to Run 06
Run 06 stated 38mm wheel radius but reported 0.2021 N·m per motor for a 2-drive layout. Recalculation using 6kg, 38mm, 5% grade, Crr 0.02, 0.20m/s² acceleration and factor 1.5 gives **0.1516 N·m** per driven wheel for 2-drive. The 0.2021 N·m figure corresponds to a 50mm wheel radius. Run 06 radius and torque were inconsistent; do not reuse that value with 38mm.

## Assumptions
maxon DCX16S 6V family only: 5.36mN·m nominal torque, 0.65A nominal, 1.48A stall, 3,760rpm nominal. Gearbox efficiency assumed 75%; ratios are sensitivity inputs, not proof of orderable combinations. 6kg, 5% grade, Crr 0.02, acceleration 0.20m/s², factor 1.5, wheel radius 38mm.
Calculated tractive force = 5.3188N; total design wheel torque = 0.3032N·m. Per driven wheel = 0.1516N·m (2-drive) or 0.0758N·m (4-drive).

| Driven wheels | Ratio | Motor torque estimate mN·m | Current estimate A/motor | Nominal torque margin | Nominal speed m/s |
|---:|---:|---:|---:|---:|---:|
| 2 | 75 | 2.695 | 0.327 | 1.989 | 0.199 |
| 2 | 100 | 2.021 | 0.245 | 2.652 | 0.150 |
| 2 | 125 | 1.617 | 0.196 | 3.315 | 0.120 |
| 2 | 150 | 1.347 | 0.163 | 3.978 | 0.100 |
| 2 | 186 | 1.087 | 0.132 | 4.933 | 0.080 |
| 4 | 75 | 1.347 | 0.163 | 3.978 | 0.199 |
| 4 | 100 | 1.011 | 0.123 | 5.304 | 0.150 |
| 4 | 125 | 0.808 | 0.098 | 6.630 | 0.120 |
| 4 | 150 | 0.674 | 0.082 | 7.956 | 0.100 |
| 4 | 186 | 0.543 | 0.066 | 9.865 | 0.080 |

These are nominal-family arithmetic estimates, not usable design margins: exact motor configuration, gearbox continuous rating/loss map, wheel traction, turning scrub, actual load distribution, motor thermal curve, battery sag, braking and lifetime are missing.

## Static load example
For an illustrative 6kg robot, wheelbase 320mm, track 280mm and centred CG at 160mm longitudinally, the rigid four-corner estimate is 14.71N per wheel. Lateral CG offset shifts left/right load. No as-built CG, geometry or wheel scales exist; acceleration, grade, compliance, turning and obstacles are excluded.

## Thermal / duty boundary
RMS current for rectangular pulse trains is calculated. No thermal pass can be derived without exact winding resistance, temperature coefficient, motor/gearbox thermal resistance and time constants, airflow, mounting, ambient profile and validated duty cycle. Tool deliberately emits NOT_ESTABLISHED_NO_RTHETA_OR_THERMAL_TIME_CONSTANT.

## Test result
Seven local standard-library tests PASS: topology scaling, ratio-speed scaling, static load conservation, lateral CG shift, invalid CG rejection, explicit no-thermal-pass status, RMS-current arithmetic. Software only.
Decision: 2-drive not selected; 4-drive remains a candidate only; ratio and motor not selected; thermal adequacy HOLD; physical CG/load/traction/braking NOT MEASURED/NOT TESTED.
