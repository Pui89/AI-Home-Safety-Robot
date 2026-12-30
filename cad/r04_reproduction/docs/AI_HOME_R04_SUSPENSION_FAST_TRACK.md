# AI HOME R04 Suspension Fast Track — Engineering Closure Plan

**Status: DEVELOPMENT / HOLD. This is an execution specification, not release approval.**

## Fast-track rule
Run independent workstreams in parallel where inputs exist. Close a task only with reproducible calculations, source files, supplier evidence, reviewed drawings, or physical test records. Unknown inputs remain BLOCKED / NOT RUN; never replace them with guessed values.

## A — Geometry and kinematics (GPT + GitHub Actions)
1. Rebuild static STEP and four suspension modules.
2. STEP read-back and discrete exact B-rep pose checks.
3. Exact OpenCascade revolution of imported generated STEP wheel solids through the full angular interval; for arms, remove the singular 0.5 mm coaxial numerical pivot-axis joint zone before revolving the remaining body. Full untrimmed arms are checked separately only at discrete 1-degree poses.
4. Check swept solids against static reference parts, non-own pivot brackets, bracket pairs and cross-corner moving solids.
5. Keep the 0.5 mm pivot-axis exclusion, same-corner pivot and axle regions as explicit unvalidated joint interfaces.
6. Run the conservative interval AABB screen as the primary continuous-angle enclosure check; it must cover moving/static, moving/bracket, bracket/bracket and cross-corner moving pairs.
Closure: source commit, CI logs, generated JSON reports, zero unreviewed findings, geometry review.

## B — Pivot / bearing / axle / fasteners
Required before sizing: radial/axial loads, shock loads, wheel side loads, target service life, duty cycle, environment and package envelope. Define shaft diameter/material/heat treatment, bearing type/fit, housing thickness, retention, lubrication/sealing, fastener grade/preload/locking, corrosion protection and service access. Model manufacturer-sourced geometry; check edge distance, fit, shaft bending, bearing static/dynamic rating and fatigue.
Status: BLOCKED — loads, service life, selected MPNs and supplier datasheets absent.
Closure: reviewed joint drawings + calculations + exact manufacturer datasheets + COO/ownership evidence + tolerance analysis.

## C — Spring / damper sizing
Required inputs: sprung and unsprung mass per corner; target ride frequency; motion ratio over travel; wheel travel; static sag; bump/rebound reserve; damping ratio; damper angle/stroke; package envelope; temperature and duty cycle.
Calculation chain after inputs are verified:
- Corner sprung mass m_s = measured sprung mass / supported corners only if equal load distribution is evidenced.
- Wheel rate k_w = (2*pi*f_n)^2*m_s.
- Spring rate k_s = k_w/MR^2 for local MR = spring travel / wheel travel.
- Critical wheel damping c_crit = 2*sqrt(k_w*m_s); target c_w = zeta*c_crit.
- Convert to damper coefficient using measured motion ratio and geometry; account for nonlinear leverage and friction.
Status: NOT SIZED — do not select spring/damper from guessed mass, frequency or motion ratio.
Closure: reproducible sizing, verified inputs, supplier curves/datasheets, thermal and durability evidence.

## D — Load transfer / strength / FEA / fatigue
Cases: static payload, one-wheel bump, diagonal articulation, braking, acceleration, turning/lateral load, threshold impact, stall/obstruction and transport/drop as applicable. Establish load factors and boundary conditions from product requirements.
Hand calculations first: free-body diagrams, force paths, pivot shear/bending, bracket bearing stress, fastener tension/shear, chassis local stress and wheel contact reactions. Then mesh convergence, material cards, contact/friction, bolt preload and realistic constraints. Fatigue spectrum must come from duty-cycle requirements.
Status: NOT RUN — validated load cases/material allowables/constraints absent.
Closure: reviewed calculations, mesh-convergence report, solver logs, fatigue report and margins.

## E — Mass / centre of gravity
Create part-level mass ledger with material, CAD volume, verified density, supplier mass and source. Calculate total mass and CG from verified masses/coordinates; report uncertainty and worst-case battery/payload positions. Validate with calibrated scale and physical CG fixture.
Status: NOT VERIFIED — concept volume is not mass without material/density/component data.
Closure: BOM-linked ledger + CAD properties + measured prototype mass/CG.

## F — BOM / MPN / COO / origin control
Every purchased item requires manufacturer, exact MPN, official datasheet, lifecycle status, supplier, country of manufacture, company ownership/control evidence, traceable source and compliance documents. Apply ZCOR-6: unresolved origin/control = HOLD or exclude. Never infer COO from distributor location.
Status: NOT VERIFIED — no evidence-backed production BOM.
Closure: reviewed BOM with all safety-critical MPNs and origin/control evidence verified.

## G — Prototype / performance / safety validation
No test is claimed until hardware exists and test equipment, calibration, procedure, limits, raw data and signed results are archived. Sequence: dimensional inspection; fastener retention; static load; articulation; ground contact; obstacle/threshold; carpet; wet/slippery floor; braking/stop; tip/stability; thermal; ingress/environmental; endurance; fault injection and emergency stop.
Status: NOT TESTED — no physical prototype.
Closure: EVT/DVT protocol, traceable raw data, deviations/corrective actions and retest PASS.

## Current closure matrix
| Workstream | Current status | Can GPT/GitHub close now? |
|---|---|---|
| A Geometry | Discrete exact B-rep + expanded continuous interval AABB screen; experimental exact continuous B-rep is non-blocking and not yet proven | Geometry only; excluded pivot/axle interfaces remain HOLD |
| B Joints | BLOCKED — loads and MPNs missing | Framework only |
| C Spring/damper | NOT SIZED — mass and motion ratio missing | Calculation framework only |
| D Loads/FEA/fatigue | NOT RUN — loads/material inputs missing | Test plan only |
| E Mass/CG | NOT VERIFIED — material and mass data missing | Ledger template only |
| F BOM/COO | NOT VERIFIED — supplier evidence missing | Evidence schema only |
| G Physical validation | NOT TESTED — prototype absent | Protocol only |

## Release gates
1. Geometry: discrete exact B-rep + conservative continuous interval AABB coverage of the full arm/wheel envelopes; no AABB candidates. Experimental exact continuous B-rep is additional evidence only when validly completed. Intentional joint regions remain separately HOLD.
2. Mechanical design: joints, spring/damper, load paths, tolerances, FEA/fatigue and mass/CG reviewed.
3. Supply chain: verified BOM/MPN/COO/ownership and safety/compliance documents.
4. EVT/DVT: prototype and safety/performance evidence.
5. Manufacturing release: editable native CAD, STEP, 2D toleranced drawings, assembly/exploded views, BOM, work instructions, inspection plan, supplier evidence and final QA.

**Decision: HOLD. Fast-track means parallel execution and evidence closure, not bypassing missing physical inputs or manufacturing gates.**
