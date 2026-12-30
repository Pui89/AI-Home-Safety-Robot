# AI HOME R04 Suspension Fast Track — Closure Matrix

**Development only / HOLD.** Run independent tasks in parallel only where inputs are available. Unknowns remain blocked.

| Workstream | Deliverable | Required inputs | Closure evidence |
|---|---|---|---|
| A Geometry | Discrete B-rep, continuous exact B-rep revolution, interval AABB | Generated STEP geometry | CI logs, JSON, zero findings, geometry review |
| B Joints | Bearing/axle/fastener CAD and calculations | Loads, duty life, actual MPN/datasheets | Toleranced joint drawings, ratings, preload, COO |
| C Spring/damper | Sizing and mounting CAD | Sprung mass, ride frequency, travel, motion ratio, damping target | Reproducible sizing, supplier curves, durability |
| D Loads/FEA/fatigue | Free-body, strength, mesh convergence, fatigue | Load cases, material cards, boundary conditions | Reviewed calculations, solver logs, margins |
| E Mass/CG | Part-level mass ledger and CG | Materials, density, supplier masses, payload | CAD-linked ledger and physical measurement |
| F BOM/COO | Traceable MPN and origin-control matrix | Supplier/manufacturer evidence | Verified BOM, datasheets, COO, ownership/control |
| G EVT/DVT | Prototype validation | Built prototype, calibrated equipment, protocols | Raw data, photos, deviations, signed retest PASS |

## Spring/damper calculation contract
Use measured sprung mass per corner. Do not divide total robot mass by four unless equal corner loading is demonstrated. For target ride frequency f_n, wheel rate k_w=(2*pi*f_n)^2*m_s. For local motion ratio MR = spring travel / wheel travel, spring rate k_s=k_w/MR^2. Critical wheel damping c_crit=2*sqrt(k_w*m_s), target damping=zeta*c_crit. Account for nonlinear MR, damper angle, friction, temperature and stroke. No numerical spring/damper selection is valid until inputs are measured.

## Continuous exact B-rep scope
The OpenCascade workflow revolves each imported generated STEP wheel through the full angular interval. For swing arms, it first removes an 0.5 mm coaxial numerical zone around the pivot axis because the unresolved pivot-end solid intersects the revolution axis and causes a singular MakeRevol operation; it then revolves the remaining arm body. Full untrimmed arms are checked separately only at discrete 1-degree poses. The continuous check covers swept volumes against static reference STEP parts, static pivot brackets (excluding only the same-corner arm/pivot joint region), bracket-to-bracket pairs and cross-corner moving solids. The 0.5 mm pivot-axis exclusion and arm-to-axle joint regions remain explicit unvalidated interfaces pending joint design. A geometry PASS applies only to idealized concept solids and does not prove the excluded joint region.

## Stop conditions
Any collision, sub-3-mm clearance, invalid swept solid, missing STEP, missing datasheet, unknown origin/control, unbounded load case or failed physical test keeps the affected gate on HOLD. Manufacturing release remains prohibited until all gates close.
