# AI HOME R04 Suspension Fast Track — Closure Matrix

**Development only / HOLD.** Run independent tasks in parallel only where inputs are available. Unknowns remain blocked.

| Workstream | Deliverable | Required inputs | Closure evidence |
|---|---|---|---|
| A Geometry | Discrete exact B-rep + full continuous-angle interval AABB; experimental exact continuous B-rep where supported | Generated STEP geometry | CI logs, JSON, zero AABB candidates, geometry review; exact continuous B-rep status disclosed separately |
| B Joints | Bearing/axle/fastener CAD and calculations | Loads, duty life, actual MPN/datasheets | Toleranced joint drawings, ratings, preload, COO |
| C Spring/damper | Sizing and mounting CAD | Sprung mass, ride frequency, travel, motion ratio, damping target | Reproducible sizing, supplier curves, durability |
| D Loads/FEA/fatigue | Free-body, strength, mesh convergence, fatigue | Load cases, material cards, boundary conditions | Reviewed calculations, solver logs, margins |
| E Mass/CG | Part-level mass ledger and CG | Materials, density, supplier masses, payload | CAD-linked ledger and physical measurement |
| F BOM/COO | Traceable MPN and origin-control matrix | Supplier/manufacturer evidence | Verified BOM, datasheets, COO, ownership/control |
| G EVT/DVT | Prototype validation | Built prototype, calibrated equipment, protocols | Raw data, photos, deviations, signed retest PASS |

## Spring/damper calculation contract
Use measured sprung mass per corner. Do not divide total robot mass by four unless equal corner loading is demonstrated. For target ride frequency f_n, wheel rate k_w=(2*pi*f_n)^2*m_s. For local motion ratio MR = spring travel / wheel travel, spring rate k_s=k_w/MR^2. Critical wheel damping c_crit=2*sqrt(k_w*m_s), target damping=zeta*c_crit. Account for nonlinear MR, damper angle, friction, temperature and stroke. No numerical spring/damper selection is valid until inputs are measured.

## Continuous exact B-rep scope
The primary continuous-angle screen analytically encloses the full idealized capsule arm from fixed pivot to moving axle and the wheel envelope over every 1-degree interval. It checks moving/static parts, moving solids against pivot-bracket cheeks, bracket pairs and cross-corner moving pairs. The full arm segment is included in the AABB (not just the axle endpoint). This is a conservative broad-phase lower-bound screen, not exact swept B-rep; AABB overlap or clearance below 3 mm is a review candidate. The experimental OpenCascade solid-revolution attempt is non-blocking and has not yet produced a valid continuous B-rep result; never report it as PASS unless the run completes and the report is inspected. Same-corner pivot/axle joint regions remain unvalidated pending detailed joint design.

## Stop conditions
Any collision, sub-3-mm clearance, invalid swept solid, missing STEP, missing datasheet, unknown origin/control, unbounded load case or failed physical test keeps the affected gate on HOLD. Manufacturing release remains prohibited until all gates close.
