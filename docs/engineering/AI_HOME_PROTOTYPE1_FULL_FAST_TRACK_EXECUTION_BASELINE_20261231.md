# AI HOME Prototype 1 — Full Fast Track Execution Baseline

**Document ID:** PUI89-AIH-FT-001  
**Revision:** 3.2  
**Issued:** 1 January 2027  
**Applies to:** AI HOME / AIH-X1-001 / Prototype 1  
**Latest previously verified exact code/test head before the Rev 3.2 implementation delta (1 Jan 2027):** PR #206, commit `27ac88c60febcb3c84c8fe8a82de61f4fc9ede6d` — Full Fast Track **6/6 GitHub Actions workflows SUCCESS**, Full Unit Test Suite **654 tests PASS**, compileall PASS, 95-function software traceability structure audit PASS, Shared AI Core adapter PASS, Controlled Component Input PASS, Security Audit PASS, Repository Quality Gate PASS, and R04 Reference CAD PASS within its static/reference scope. Rev 3.2 adds a timestamped vibration-record contract and regression tests; its new exact-head CI evidence must be checked separately. This is not physical verification or Manufacturing Release.
**Status:** ACTIVE ENGINEERING EXECUTION PLAN — NOT EVT AUTHORIZATION / NOT FOR MANUFACTURE  
**Authority:** PUI89 product requirements and Founder-controlled safety, privacy, Non-China and Zero-Cost constraints

## 1. Mission and execution rule

Close every engineering gap that can be closed with verified source, deterministic design work, calculations, software, simulation and available free tools. Run independent work packages in parallel. Integrate only at defined interfaces and rerun the complete regression suite after every code, CAD, interface, requirement or BOM change that can affect it.

The objective is not to make every row look green. The objective is to produce a traceable, correct and testable design, expose every remaining blocker, and close only those gates supported by objective evidence.

**GPT work:** inspect the canonical repository and evidence; define architecture and interfaces; perform requirements and hazard analysis; research public manufacturer documentation; author specifications, CAD scripts, source code, simulations, test vectors and procedures; review outputs; correct defects; prepare consolidated engineering evidence.

**GitHub Actions work:** execute reproducible builds, unit/contract/security tests, static analysis, CAD regeneration and geometry checks, simulation suites, artifact hashing and regression on the exact commit. Actions results are evidence only for the steps actually run.

**Physical work boundary:** no AI or CI workflow can physically assemble, measure, calibrate, energise, test a battery, operate an E-stop, validate a shutter, perform vibration bench tests, or prove mobility. Such evidence requires a real device, calibrated equipment, controlled test conditions and competent review. Until available, record NOT RUN / NOT VERIFIED / HOLD.

## 2. Parallel work package map

All eight packages start in parallel. A dependency blocks only the affected output, not unrelated research or simulation.

| WP | Work package | Parallel GPT outputs | GitHub / executable outputs | Exit evidence |
|---|---|---|---|---|
| FT-01 | Vibration subsystem | Sensor requirements; bandwidth/range/noise and mounting trade study; onboard vs fixed-node architecture; sampling/anti-aliasing; signal pipeline; feature definitions; calibration and test protocols | Deterministic synthetic waveforms; filtering/FFT/features; unit/property tests; injected faults; repeatable benchmark and plots | Requirements and simulation PASS separately; exact sensor/MPN, calibration, reference comparison and physical bench test remain separate gates |
| FT-02 | Safety subsystem | Hazard analysis; safe-state and fault-state tables; E-stop and drive-isolation architecture; restart interlocks; tip-over, cliff, bumper, slip/jam and watchdog requirements; sensor coverage and acceptance matrix | State-machine and fault-injection tests; stale/invalid/conflicting sensor tests; watchdog timeout and restart simulations; traceability tests | Software simulation PASS does not equal hardware safety PASS; physical E-stop/brake/sensor tests required |
| FT-03 | Privacy subsystem | Camera inventory and data-flow map; per-camera Camera/Shutter/Inhibit IDs; opaque manual shutter architecture; independent hardware inhibit circuit requirements; fail-closed states | Privacy state-machine tests; no-frame data-path contracts; fault/reboot/override simulations; one-to-one traceability tests | Every installed camera needs its own physical shutter, independent hardware inhibit, schematic, physical occlusion and capture-path evidence |
| FT-04 | Power subsystem | Power tree; battery/cell/pack/BMS/charger requirements; fuse and protection coordination; wiring/connector schedule; thermal fault analysis; charge interlocks | Arithmetic/range/contract tests; simulated voltage/current/temperature faults; brownout and watchdog interaction tests; schematic/ERC checks where source exists | Exact qualified parts and provenance, electrical review, calibrated bench and battery/thermal lab evidence |
| FT-05 | Mechanical subsystem | Close design-input list; datum/interface-control documents; chassis/drive/guard/shutter interfaces; mass/CoG ledger; tolerance and dynamic-clearance method; assembly/service sequence | Native CAD build/recompute/export/read-back tests; static and swept-volume checks; tolerance scripts; geometry/manifest regression | Native FreeCAD master assembly, reconciled STEP/2D drawings, approved interfaces, dynamic clearance and physical fit evidence |
| FT-06 | BOM and provenance closure | 100% line-by-line manufacturer/MPN/grade review; datasheet and lifecycle review; COO, actual manufacturing site, ownership/control and sub-tier evidence | BOM schema validation; evidence completeness checks; duplicate/placeholder detection; release-gate tests | Every purchased line has authoritative evidence and passes ZCOR-6; unknown or conflicting evidence remains HOLD |
| FT-07 | Full regression and integration | Requirements-to-test map; risk-based regression selection; change-impact rules; evidence index and release checklist | Run all relevant workflows on each changed head; full unit/security/quality/CAD/simulation regression; retain logs, artifacts and SHA-256 | Exact-head CI results and test artifacts; no stale result is reused as current |
| FT-08 | EVT gate and independent review | Consolidated gate dossier; residual-risk register; test readiness; qualified lab/specialist capability gaps; final Founder decision pack | Fail-closed gate validator; mandatory evidence-link and status checks; report generator | EVT remains CLOSED until every required design, sourcing, safety, privacy, power, mechanical and test prerequisite is objectively evidenced and Founder authorizes it |

## 3. Detailed subsystem work and current blockers

### FT-01 — Vibration

**Required architecture**
- Separate robot self-condition monitoring from environmental vibration monitoring.
- Onboard IMU/accelerometer may observe chassis, motor/gearbox and wheel-related vibration only to the extent supported by mounting, bandwidth, dynamic range and validated signal paths.
- Room/door/window/equipment monitoring requires separately placed fixed sensor nodes; the robot's onboard sensor alone must not be described as whole-house coverage.
- Record sensor ID, axis, units, sample rate, anti-aliasing, timestamp quality, calibration state, clipping, missing samples, mounting and operating mode.
- Signal chain: acquisition and health checks → detrending/windowing → anti-alias/filtering → time/frequency features → baseline comparison → anomaly/uncertainty state → human-reviewed event.
- Candidate features include RMS, peak, crest factor, kurtosis, band-limited energy and spectral peaks. No threshold or diagnosis is accepted until supported by reference measurements and controlled validation.
- Synthetic signals are for software correctness and fault handling only; they cannot establish real sensor sensitivity or anomaly-detection performance.

**Current blockers:** no approved sensor MPN or Non-China provenance; no datasheet-based sampling/range/noise decision; no calibration; no commissioned baseline; no reference instrument comparison; no motor/gearbox/wheel/bearing bench test; no environmental vibration trial. All four vibration functions MFR-051–MFR-054 remain HOLD/PLANNED/FEASIBILITY as recorded in the function register. A public-source candidate comparison covers ADXL355BEZ, IIS3DWBTR and PCB Piezotronics 354C03; all are research candidates only and remain ZCOR-6 HOLD.

### FT-02 — Safety

Cover at minimum: physical E-stop, motor/drive energy inhibit, fail-safe brake/holding behaviour, deliberate restart, tip-over/tilt, cliff/drop-off, bumper/contact, wheel slip/jam/traction loss, unexpected motion, watchdog/heartbeat, localisation-confidence inhibit, independent safety arbitration, guards and safe manual recovery.

**Design rule:** AI, perception, application, voice, network and cloud cannot override a deterministic hardware safety path. Unknown, stale, invalid, contradictory or uncalibrated safety input must transition to the defined safe state, not be interpreted as SAFE.

**Current blockers:** no physical E-stop chain or measured stop performance; no selected brake/drive topology; no physical tip-over/cliff/bumper/slip/jam coverage tests; no hardware watchdog/drive-inhibit proof; no supervised safety bench. A software-only fail-closed state model and invalid reset/latch tests now exist; they never issue motor-enable authority. Simulated state machines and fault injection can close software defects only.

### FT-03 — Privacy

For every image-capable camera, enforce one-to-one identity:
`Camera ID ↔ dedicated opaque manual Shutter ID ↔ independent hardware Capture-Inhibit ID ↔ BOM/MPN ↔ CAD ↔ individual test record`.

CLOSED, UNKNOWN, FAULT, startup and disagreement must fail closed. Each shutter is opened only by deliberate local manual action. Software, AI, voice, application, automation, remote operator and network must not open it or bypass the hardware inhibit. Inhibited frames must not enter inference, buffers, recording, storage, transmission or remote viewing.

**Current blockers:** camera MPN inventory and count not frozen; no native per-camera shutter subassemblies; no hardware inhibit schematic or selected switch/relay/enable topology; no harness/interface geometry; no physical occlusion, capture-path measurement, fault injection, reboot or override tests. Existing privacy documents are mandatory requirements, not implementation evidence. A software-only per-camera evaluator and adversarial invalid-state tests now exist; they do not implement or verify physical shutters, hardware capture inhibit or frame-path isolation.

### FT-04 — Power, battery and thermal

Create a single controlled power tree and interface set for cells/pack, BMS, charger/dock, fuses, motor drivers, compute, sensors and indicators. Coordinate overcurrent/short-circuit, cell voltage/imbalance, overcharge/over-discharge, reverse polarity, charge contact faults, motor stall, brownout, thermal runaway isolation and safe shutdown. Ratings and thresholds must derive from exact datasheets and reviewed calculations; never invent a chemistry, cell count, current, fuse or thermal limit.

**Current blockers:** no approved cell/pack/BMS/charger MPN; no verified COO/site/ownership/sub-tier; no complete schematic/harness; no validated fuse/protection coordination; no measured load/runtime; no calibrated thermal data or battery safety test. No battery assembly, charging or abuse test is permitted in this zero-cost preparation phase.

### FT-05 — Mechanical

Close the 13-row CAD input register using actual component geometry and datasheets. Define coordinate frames, datums, interface-control documents, part/instance IDs, fasteners, harness routes, guards, camera mounts, shutter clearances, service access and mass properties. Reconcile native FreeCAD master assembly with STEP, STL and dimensioned 2D drawings.

Dynamic clearance must cover all allowed wheel/drive/suspension motion, runout, bearing play, deflection, tolerance stack, assembly variation, cable movement, wear and thermal expansion. Static pairwise checks alone are insufficient.

**Current blockers:** no approved native FreeCAD master assembly; no complete released STEP/2D package; CAD input closure remains 13/13 HOLD; unresolved 270 × 320 × 304 mm target versus 270 × 320 × 262 mm Rev X2 exported STL discrepancy remains open; no full dynamic swept-volume/tolerance validation; no verified mass/CoG, FEA or physical fit. Do not scale geometry to conceal the discrepancy.

### FT-06 — BOM and Non-China provenance

For each line, require actual manufacturer, exact MPN/revision, official datasheet, material/grade where relevant, actual COO, manufacturing site, manufacturer declaration or authoritative evidence, supplier legal identity, ownership/control, sub-tier traceability, lifecycle/compliance documents and source date. Screen raw materials, components, subassemblies, production equipment/inputs and software/firmware provenance.

**Current blockers:** current 28-line Premium Non-China BOM is 28/28 HOLD. No supplier, manufacturer or component is approved. Distributor location, brand nationality or assembly in Thailand is not proof of COO. Unknown/conflicting provenance = HOLD or reject; no silent substitution. Public research is allowed; purchasing, paid enquiry, deposit and commitment are not authorised.

### FT-07 — Regression

Every change to requirements, code, interfaces, CAD scripts, geometry, BOM schema or gate logic triggers impact analysis and the relevant regression. At integration milestones, run the complete available suite on the exact new head. Record commit SHA, workflow/run IDs, job and step conclusions, test counts, generated artifacts and hashes. A cancelled, stale, partial or different-head run cannot be called PASS for the current head.

Latest completed full regression before Rev 3.2: PR #206 commit `344664e41af3402d446f4f24e71681e059ec6788` had 6/6 GitHub Actions workflows successful. The Full Unit Test Suite passed 801 tests and compileall; Repository Quality Gate, Security Audit, Shared AI Core Adapter, Controlled Component Input and R04 Reference CAD Reproduction all completed successfully. This is software/repository and reference-CAD evidence only. It does not prove physical safety, privacy, battery, vibration or mechanical performance. Any later commit, including documentation-only changes, requires exact-head regression before being called current PASS.

### FT-08 — EVT gate

EVT is not opened by schedule, CI, a supplier promise, a CAD render or a document checklist alone. All applicable requirements must have:
- Approved requirements, hazard analysis, safe operating domain and acceptance criteria.
- Reconciled native CAD, released drawings, complete BOM and verified interfaces.
- Exact approved MPNs, datasheets, Non-China COO/site/ownership/sub-tier evidence.
- Reviewed electrical/power/battery/thermal design and qualified test plan.
- Per-camera physical shutter and independent hardware inhibit design and test plan.
- E-stop, brake, watchdog, tip-over, cliff, bumper, slip/jam and recovery design with measurable test procedures.
- Dynamic clearance, tolerance, structural, stability, mass/CoG and serviceability evidence.
- Qualified personnel, safe test area, calibrated instruments and any required independent laboratory scope.
- Complete software/CAD regression and resolved critical defects.
- Residual risks, deviations and any deferrals documented; no more than three approved deferrals, with Founder approval.
- Separate explicit Founder authorization for any paid work, procurement, fabrication, energising, movement testing or EVT.

Until all required evidence exists, decision remains **EVT CLOSED / ENGINEERING HOLD / NOT FOR MANUFACTURE**.

## 3A. Standards and conformity applicability screen\n\nA separate public-source applicability screen is maintained at `docs/engineering/AI_HOME_SAFETY_AND_BATTERY_STANDARDS_APPLICABILITY_SCREEN_20261231.md`. It identifies ISO 13482, ISO 12100, ISO 13850, ISO 13849-1, IEC 60204-1 and battery standards IEC 62133-2 / IEC 62619 as standards for applicability review, not as a declaration that every one applies or that the product complies. Final classification, required performance levels and target-market obligations require competent independent review.\n\n## 4. Execution sequence and integration checkpoints

All packages begin in parallel. Integration checkpoints occur when:
1. **Interface baseline:** safety state model, power tree, camera inventory, sensor inventory and mechanical coordinate/datum system are mutually consistent.
2. **Design-input closure:** actual part dimensions, ratings, mass, mounting and provenance evidence are available or explicitly held.
3. **Executable simulation:** vibration, safety, privacy and power software simulations pass their own stated acceptance criteria with synthetic data clearly labelled.
4. **CAD and BOM reconciliation:** every physical part instance maps to a BOM line, interface, drawing and source evidence.
5. **Full regression:** all available tests rerun against one exact commit after integration.
6. **Independent gate review:** residual HOLDs and unavailable physical tests are enumerated; EVT remains closed if any mandatory gate is open.

A missing supplier datasheet blocks the affected component interface, not independent algorithm development. A missing physical sensor blocks calibration/performance claims, not deterministic signal-processing unit tests. A missing camera blocks its physical privacy verification, not the implementation of fail-closed software contracts. A missing FreeCAD environment blocks native assembly verification, not CAD input schemas or script/static checks.

## 5. Status vocabulary and evidence discipline

- **PASS — SOFTWARE:** code/test behavior passed in a named reproducible software test.
- **PASS — STATIC CAD:** specified static geometry checks passed for the exact named reference or design revision.
- **PASS — SIMULATION:** a documented model passed a defined simulation; assumptions and synthetic inputs are explicit.
- **PASS — PHYSICAL:** the real hardware passed a controlled test with raw evidence, instrument identity/calibration and reviewer.
- **HOLD:** a required input, review or evidence is missing, uncertain or conflicting.
- **NOT RUN:** the test has not been executed.
- **NOT VERIFIED:** no sufficient objective evidence exists.
- **FAIL:** a defined acceptance criterion was not met. Preserve the failure record and corrective action; do not relabel it HOLD merely to hide a failed test.

Never merge these status classes into a single overall PASS. A subsystem can have software PASS and physical HOLD at the same time.

## 6. Zero-cost and supplier-contact controls

Permitted in this preparation phase: repository inspection, GPT-assisted engineering, public manufacturer datasheet research, open-source local tools, local CPU calculations, synthetic simulation, documentation, GitHub Actions within available quota and free public evidence review.

Not permitted without a separate explicit Founder decision: paid APIs/services, paid cloud/GPU, subscriptions, paid laboratory work, purchase, sample order, factory contract, paid enquiry, deposit, fabrication, battery assembly, energising or physical EVT. Do not initiate supplier outreach or imply engagement through this plan.

## 7. Current decision

| Area | Current evidence | Decision |
|---|---|---|
| Repository CI | Last completed exact-head regression: 5/5 workflows; 163 tests; compileall on commit 577ef4a979e0a8e646607df91ad2d71963d94653. Any later commit requires a new exact-head run. | PASS — LAST VERIFIED CODE HEAD 577ef4a |
| R04 reference CAD | 20 parts / 190 static pairs; reference-only reproduction | PASS — STATIC REFERENCE ONLY |
| Vibration | No selected sensor, calibration, baseline or physical test | HOLD |
| Safety | Requirements/register and software checks; no physical safety chain tests | HOLD |
| Privacy | Requirements defined; no verified per-camera hardware implementation/tests | HOLD |
| Power | No approved battery/BMS/charger MPN or physical/electrical evidence | HOLD |
| Mechanical | 13/13 CAD inputs HOLD; no approved native master assembly/dynamic validation | HOLD |
| BOM | 28/28 lines HOLD; no fully evidenced approved line | HOLD |
| EVT | Mandatory design and physical evidence incomplete | CLOSED |

**Final instruction:** continue parallel zero-cost engineering and simulation; correct every reproducible software/design defect; rerun full regression on every resulting head; search for missing authoritative evidence; preserve all unresolved physical and provenance gaps as HOLD. No EVT, purchase, fabrication, supplier award or manufacturing release is authorised by this plan.


## 8. Fast Track implementation increment — 31 December 2026

This increment adds executable zero-cost engineering outputs across all eight work packages. It does not close hardware or provenance gates.

### FT-01 Vibration — software filter pipeline implemented

- Added dependency-free Blackman-windowed FIR low-pass and band-pass design, causal FIR application, and anti-alias filtering before integer decimation.
- Added validation for finite sample data, sample-rate/cutoff bounds, odd FIR tap count, clipping flag and decimation factor.
- Added deterministic synthetic tests for passband/stopband behaviour, band-pass rejection, anti-alias decimation and invalid input.
- Software output is labelled synthetic/software-only; startup transient is explicit. No analogue anti-alias front-end, sensor MPN, calibration, measured baseline, fault diagnosis or physical sensitivity claim is established.

### FT-02 Safety — preliminary hazard analysis and fault matrix

- Added 20-hazard preliminary register and eight safety-function definitions in `AI_HOME_PRELIMINARY_SAFETY_HAZARD_ANALYSIS_20261231.md`.
- Expanded software fault tests to cover false/unknown states across E-stop-related interlocks, watchdog, brake, cliff, bumper, tilt, wheel motion, localization, sensor freshness and service cover.
- Severity, exposure, avoidability, PLr, safety circuit, physical response and acceptance limits remain for competent risk assessment and exact hardware design. No physical safety PASS.

### FT-03 Privacy — per-camera hardware interface contract

- Added per-camera interface-control specification with one-to-one Camera/Shutter/Inhibit identities, fail-closed state precedence, frame-path restrictions and individual test matrix.
- Added an executable inventory contract that rejects missing or duplicate camera/shutter/inhibit identifiers.
- Camera count and exact MPNs remain unfrozen. Native shutters, hardware inhibit channels, electrical schematics, camera bus isolation and physical tests remain HOLD.

### FT-04 Power — power/battery/thermal architecture

- Added six functional power domains, charge/dock interlock requirements, BMS/cell/protection coordination, wiring/EMC constraints and thermal design requirements.
- Existing software telemetry guard remains a simulation aid and never grants power or charge authority.
- Chemistry, topology, voltages, current limits, fuses, BMS/charger MPNs, exact provenance, schematic, calibrated thermal data and physical battery tests remain HOLD.

### FT-05 Mechanical — input and dynamic-clearance closure protocol

- Added six interface-control definitions and a dynamic swept-volume/tolerance method covering actual moving parts, runout, bearing play, deflection, harness movement, thermal expansion and wear.
- Expanded the 13-row CAD input register with evidence URI, SHA-256, reviewer, approval date and approved interface reference fields.
- Added a fail-closed CAD input evidence validator. The current register remains 13/13 HOLD. It does not generate or approve geometry.
- The 304 mm vs 262 mm envelope discrepancy remains unresolved. No native production assembly, dimensioned release drawings, FEA or physical fit is claimed.

### FT-06 BOM — provenance evidence gate

- Added a fail-closed CSV evidence-completeness screen for manufacturer, exact MPN, COO, actual manufacturing site, ownership/sub-tier evidence, official datasheet/certificate and CAD instance mapping.
- Complete rows become eligible for human ZCOR-6 review only; the tool cannot authenticate evidence or auto-approve a supplier.
- Current Premium Non-China BOM remains 28/28 HOLD. No component, supplier or manufacturing site is approved.

### FT-07 Full regression

The following changed files and all dependent tests must be checked on the exact new commit: vibration filters/tests, privacy inventory validator/tests, BOM provenance gate/tests, CAD input gate/tests, subsystem architecture documents, CAD input CSV schema and this baseline. The 163-test regression passed on exact PR head 577ef4a979e0a8e646607df91ad2d71963d94653. Any later commit requires a fresh exact-head run.

### FT-08 EVT gate

The eight work packages have executable software and controlled design outputs; 5/5 CI workflows and 163 unit tests passed on exact head 577ef4a979e0a8e646607df91ad2d71963d94653, but mandatory physical and supplier evidence remains missing. EVT stays CLOSED. No paid services, purchase, supplier outreach, fabrication, battery assembly, energising or physical test is authorized.

### Current evidence classification for this increment

| Work package | New output | Current classification | Remaining gate |
|---|---|---|---|
| Vibration | FIR low-pass/band-pass, anti-alias decimator and synthetic tests | SOFTWARE / SYNTHETIC — PASS — SOFTWARE / SYNTHETIC on commit 577ef4a979e0a8e646607df91ad2d71963d94653 | Analogue front-end, exact sensor/provenance, calibration and bench |
| Safety | 20 hazards, eight safety functions, expanded fault matrix | REQUIREMENTS + SOFTWARE CONTRACT — contract/document checks PASS on exact head 577ef4a979e0a8e646607df91ad2d71963d94653 | Competent risk assessment, PLr, circuit and physical tests |
| Privacy | Per-camera hardware interface and unique-ID inventory contract | INTERFACE + SOFTWARE CONTRACT — contract/document checks PASS on exact head 577ef4a979e0a8e646607df91ad2d71963d94653 | Camera count/MPNs, physical shutter/inhibit, frame-path proof |
| Power | Six-domain architecture and protection/thermal requirements | ARCHITECTURE — contract/document checks PASS on exact head 577ef4a979e0a8e646607df91ad2d71963d94653 | Exact pack/BMS/charger and physical electrical/thermal tests |
| Mechanical | 13-input evidence fields and dynamic-clearance method | PROCESS + GATE SOFTWARE — contract/document checks PASS on exact head 577ef4a979e0a8e646607df91ad2d71963d94653 | Real component inputs, native master CAD and dynamic analysis |
| BOM | Provenance evidence completeness gate | GATE SOFTWARE — contract/document checks PASS on exact head 577ef4a979e0a8e646607df91ad2d71963d94653 | Authoritative part/lot evidence and human ZCOR-6 review |
| Regression | Exact-head CI plan and added tests | PASS — 5/5 workflows, 163 tests and compileall on verified code head 577ef4a | Any later change requires exact-head revalidation |
| EVT | Consolidated gate boundary | CLOSED | All mandatory evidence and separate Founder authorization |

**Current decision remains: ENGINEERING HOLD / EVT CLOSED / NOT FOR MANUFACTURE.**


## 9. Latest exact-head evidence and physical verification plan — 31 December 2026

PR #206 advanced beyond the earlier 155-test checkpoint and the subsequent 162-test run. The latest verified head is 577ef4a979e0a8e646607df91ad2d71963d94653:
- 5/5 GitHub Actions workflows completed successfully: Repository Quality Gate (52987345035), Full Unit Test Suite (52987345021), Security Audit (52987345014), Shared AI Core Adapter (52987344990), and R04 Reference CAD Reproduction (52987345023).
- Full Unit Test Suite: 163 tests passed; compileall passed.
- R04 result is reference-only STEP/URDF reproduction and static geometry audit; it is not a production assembly or physical test.
- The 95-function register contains 95 unique requirement IDs. Requirements are not proof of implementation.
- The Physical Verification Master Plan registers 37 tests across vibration, mobility, safety, privacy, power, mechanical, environment, EMC and durability. Physical tests run on a real prototype: 0; physical PASS: 0. All remain NOT RUN or HOLD.
- Physical test-plan contract checks validate matrix structure and evidence rules only. They do not execute or pass any hardware test.

### Standards correction record
Official IEC catalogue evidence confirms the portable sealed secondary lithium-cell/battery safety publication intended here is IEC 62133-2:2017 + AMD1:2021, publication record https://webstore.iec.ch/en/publication/70017. IEC 62137 is a different series relating to electronics assembly and solder-joint test methods. The physical verification plan therefore uses IEC 62133-2, not IEC 62137-2. Battery-standard applicability remains conditional on final product and battery classification; this correction is not a compliance declaration.

**Current decision:** software/repository CI PASS on the exact head above; reference CAD PASS only within its stated scope; all physical engineering gates HOLD/NOT RUN; EVT CLOSED; NOT FOR MANUFACTURE.


## 10. Factory due-diligence correction and latest exact-head regression — 31 December 2026

**Latest verified PR head at this record:** `e47c2dd5d1efefa1e73d3fb9b0d084491d134900`.

- Corrected `AI_HOME_FACTORY_VERIFICATION_AND_GAP_CLOSURE_PLAN_20261231.md`: GPV is removed from the candidate shortlist. Synergy Technology is the first **no-cost, non-binding due-diligence lead only**. Its exact legal entity, Thai site, capability, ownership/control and supply-chain provenance remain unverified. It is not selected, approved, contacted or appointed.
- Added a regression contract test to keep the disqualified factory out of the shortlist and require explicit non-binding and ZCOR-6 language. The first test run exposed two wording mismatches in the new test assertions (not product code); corrected the assertions to match the controlled document wording and reran successfully.
- Factory package use is limited to a non-binding capability/source-intake/DFM feasibility review. It is not an RFQ award, paid engagement, purchase order, fabrication authorization, EVT authorization or Manufacturing Release. No confidential CAD has been disclosed.
- Exact-head regression on `e47c2dd5d1efefa1e73d3fb9b0d084491d134900`: **5/5 GitHub Actions workflows SUCCESS**. Full Unit Test Suite: **164 tests passed** and compileall passed; Repository Quality Gate, Security Audit, Shared AI Core Adapter and R04 Reference CAD Reproduction all succeeded.
- R04 static reference audit: 20 parts / 190 pairs / 0 collision pairs / 0 clearance-fail pairs / 3.22 mm minimum non-contact clearance. This is reference-only evidence. The separate Rev X1 envelope smoke test is a single valid envelope solid (270 × 320 × 304 mm); chassis, wheels, motors, battery, electronics, sensors, wiring and payload are not represented. Native FreeCAD master assembly, component fit, dynamic clearances, tolerance, mass/CoG, strength, thermal, electrical safety, mobility and physical safety remain unverified.
- Physical verification on a real AI HOME prototype: **0 tests run; 0 physical PASS**. All 37 physical test cases remain NOT RUN or HOLD.
- **Decision:** Software/repository CI PASS on the exact head above; reference CAD PASS only within its explicit static/reference scope; engineering HOLD; EVT CLOSED; Manufacturing Release NOT AUTHORIZED.

Any later commit requires a new exact-head regression. Do not transfer PASS from a prior SHA.


## 11. Exact-head revalidation and baseline correction — 31 December 2026

This section supersedes the older “latest verified” commit references in Sections 1, 7, 8, 9 and 10 wherever they conflict with the current exact-head result below. Historical entries are retained as history and must not be interpreted as the current head.

**Current PR:** #206 — OPEN / DRAFT / NOT MERGED  
**Branch:** `engineering/ai-home-prototype1-premium-nonchina-20261231`  
**Exact verified head:** `7858a9925df33bf1bfe6a59fc6d9733fbcce141b`

**Exact-head GitHub Actions results (all completed successfully):**
1. Full Unit Test Suite — SUCCESS; **164 tests passed**, compileall passed. [Run 52990375722](https://github.com/Pui89/AI-Home-Safety-Robot/actions/runs/52990375722)
2. Repository Quality Gate — SUCCESS. [Run 52990375748](https://github.com/Pui89/AI-Home-Safety-Robot/actions/runs/52990375748)
3. Security Audit — SUCCESS. [Run 52990375839](https://github.com/Pui89/AI-Home-Safety-Robot/actions/runs/52990375839)
4. Shared AI Core Adapter — SUCCESS. [Run 52990375704](https://github.com/Pui89/AI-Home-Safety-Robot/actions/runs/52990375704)
5. R04 Reference CAD Reproduction — SUCCESS. [Run 52990375721](https://github.com/Pui89/AI-Home-Safety-Robot/actions/runs/52990375721)

**R04 scope boundary:** 20 reference parts / 190 static pairs / 0 collision pairs / 0 clearance-fail pairs / 3.22 mm minimum non-contact clearance. Rev X1 envelope-only smoke test: one valid solid, 270 × 320 × 304 mm. This does not represent a complete AI HOME assembly and does not prove native FreeCAD assembly integrity, component fit, dynamic clearance, tolerance stack, mass/CoG, strength, thermal performance, electrical safety, mobility or physical safety.

**Additional implementation evidence:** the factory due-diligence contract test now guards against reintroducing GPV into the shortlist, requires Synergy Technology to remain a research-only no-cost/non-binding lead, and checks that ZCOR-6 language is preserved. The test suite passed on this exact head. This is a documentation-policy regression guard, not supplier qualification.

**Current physical evidence:** 37 physical test cases registered; real-prototype physical tests run = **0**; physical PASS = **0**. Tests remain NOT RUN or HOLD pending a real prototype, exact approved components, approved criteria, calibrated equipment, safe fixtures and competent review. CAD input register remains 13/13 HOLD; Premium Non-China BOM remains 28/28 HOLD.

**Current decision:** SOFTWARE / REPOSITORY CI PASS on exact head `7858a9925df33bf1bfe6a59fc6d9733fbcce141b`; R04 PASS — STATIC REFERENCE ONLY; ENGINEERING HOLD; EVT CLOSED; NOT FOR MANUFACTURE; Manufacturing Release NOT AUTHORIZED. No supplier is approved or contacted. No purchase, payment, fabrication, battery assembly, charging, energising or physical EVT is authorized.

Any subsequent commit supersedes this exact-head result and requires a fresh exact-head regression. Never transfer PASS from a prior SHA.

## 12. Corrective implementation — evidence-gate hardening (31 December 2026)

This section records the corrective code/test change set after the historical Rev 1.4 evidence snapshot above. The latest exact-head result must be recorded separately after all required workflows complete; historical PASS results are not transferred to a later SHA.

### BOM / ZCOR-6 validator correction
- tools/ai_home_bom_provenance_gate.py now rejects malformed/duplicate CSV headers, missing required columns, malformed rows, duplicate or missing line IDs, invalid/non-positive quantities and unresolved placeholders.
- COO screening now recognises China/PRC and Hong Kong/Macao aliases. Manufacturing-site and ownership/sub-tier screening detects positive China/PRC/Hong Kong/Macao control/origin indicators while avoiding a simple false-positive on an explicit non-China declaration.
- A field-complete row is labelled COMPLETE_FIELDS_REQUIRES_HUMAN_ZCOR6_REVIEW; it is not approved, authenticated or released. The validator explicitly reports auto_approval=false and supplier_approval=false.

### CAD input evidence correction
- tools/ai_home_cad_input_gate.py now requires the complete 13-row schema, unique input IDs, CLOSED status, a valid ISO approval date, reviewer and interface reference.
- Hashes are recomputed from actual repository-local evidence files referenced with repo://; missing files, unsafe/traversal paths, symlink escapes, invalid hashes and hash mismatches remain HOLD.
- Remote URLs are not fetched or treated as hash-verified. A remote-only reference cannot make an input eligible for review.
- Even a fully populated synthetic/local fixture is labelled READY_FOR_INDEPENDENT_REVIEW_ONLY; physical geometry and engineering gate closure remain false.

### Regression coverage
- BOM provenance tests cover the canonical 28-line HOLD state, human-review-only disposition, China origin, Hong Kong/Macao aliases, China-controlled ownership, explicit non-China wording, placeholders, duplicate IDs and malformed schema.
- CAD input tests cover the canonical 13/13 HOLD state, actual local-file hash verification, mismatched hashes, path traversal, remote references, invalid approval dates, duplicate IDs and malformed schema.
- These tests validate software controls only. They do not authenticate supplier evidence, prove ownership, validate geometry or establish physical performance.

**Revalidation:** the evidence-gate hardening passed in the exact-head six-workflow run recorded in Section 14. A later exact-head revalidation also includes the complete 95-function coverage audit.


## 13. Reconciled 95-function coverage

The authoritative Master Function Register contains **95 functions (MFR-001–MFR-095)**. The existing AI_HOME_P1_FUNCTION_COVERAGE_REGISTER.csv contains a separate **31-row subset** covering selected environmental sensing, platform prerequisites and privacy scope; it is not the complete 95-function register and must not be described as such.

The new AI_HOME_MASTER_95_FUNCTION_COVERAGE_REGISTER.csv mirrors all 95 authoritative master rows and carries explicit implementation, deferral, test and evidence fields. Initial disposition is **95 NOT_VERIFIED / 95 NOT_RUN / 0 approved deferrals / 0 verified implementations**. This is a truthful traceability baseline, not evidence that functions are implemented. The companion audit and tests enforce exact ID/name/source matching, block unsupported IMPLEMENTED/PASS claims, and enforce the maximum-three approved deferral rule. The audit result is structural only and does not close product gates.


## 14. Final integrated Fast Track revalidation — exact head (31 December 2026)

**Canonical PR:** #206 — OPEN / DRAFT / NOT MERGED  
**Canonical branch:** \`engineering/ai-home-prototype1-premium-nonchina-20261231\`  
**Exact tested code/test head:** \`41e9496297d59a37b33c3cb410622014498eae5d\`  
**Validation scope:** all six repository workflows completed successfully on this exact SHA. This commit includes the BOM/CAD evidence-gate hardening and the full 95-function coverage register/audit.

### Exact-head GitHub Actions — 6/6 SUCCESS

| Workflow | Result | Run |
|---|---|---|
| AI HOME Full Unit Test Suite | SUCCESS — **246 tests PASS**, compileall PASS | https://github.com/Pui89/AI-Home-Safety-Robot/actions/runs/52996347612 |
| AI HOME R04 Reference CAD Reproduction | SUCCESS — reference-only scope below | https://github.com/Pui89/AI-Home-Safety-Robot/actions/runs/52996347668 |
| AI HOME Controlled Component Input Package | SUCCESS — empty production package correctly remains HOLD | https://github.com/Pui89/AI-Home-Safety-Robot/actions/runs/52996347680 |
| PUI89 Automated Repository Quality Gate | SUCCESS | https://github.com/Pui89/AI-Home-Safety-Robot/actions/runs/52996347617 |
| PUI89 Security Audit | SUCCESS — static baseline only, not penetration testing | https://github.com/Pui89/AI-Home-Safety-Robot/actions/runs/52996347655 |
| PUI89 AI HOME Shared AI Core v0.1 Adapter | SUCCESS | https://github.com/Pui89/AI-Home-Safety-Robot/actions/runs/52996347642 |

### Full 95-function coverage audit

- Master Function Register: **95 IDs (MFR-001–MFR-095)**.
- Full coverage register: **95 rows / 95 IDs matched** to the authoritative master.
- Structural audit result: \`PASS_TRACEABILITY_STRUCTURE_ONLY\`.
- Initial disposition: **95 NOT_VERIFIED / 95 NOT_RUN / 0 IMPLEMENTED / 0 test PASS / 0 approved deferrals / 0 structural blockers**.
- The maximum-three approved deferral rule is enforced by regression tests. No function is declared implemented, tested or physically verified. The 31-row older subset remains a subset and is not the 95-function master register.
- This PASS is only ID/name/source/field traceability structure. It does not authenticate evidence, run the 95 tests, implement the functions or close product gates.

### Exact-head reference-CAD evidence

- R04 reference reproduction: 20 reference solids; generated URDF XML parses.
- Static pairwise audit: **190 pairs**, 0 volumetric collision pairs, 0 clearance-fail pairs, minimum non-contact clearance **3.22 mm** against the 3.00 mm reference threshold.
- Envelope smoke test: envelope-only valid solid at **270 × 320 × 304 mm**.
- Drive interface audit: **4/4 pairs open/unverified**; motor-to-wheel gap **25.831 mm** and motor-to-chassis gap **43.382 mm** per reference pair. The shaft/gearbox, bearing, mount, retention and load path are not modeled. Disposition remains \`HOLD_MECHANICAL_DRIVE_INTERFACE_NOT_MODELED\`.
- These results are reference/static evidence only. They are not a populated product assembly, functional drivetrain, dynamic clearance/tolerance closure, FEA, verified mass/CoG or physical fit.

### Remaining exact blockers — not passed

- Integrated engineering gates: **13 total / 0 CLOSED / 6 PARTIAL / 7 HOLD or NOT RUN / 13 blockers**.
- Controlled component intake: **0 component rows / 0 interface rows / 0 evidence rows**; production package HOLD.
- CAD release artifact inventory: **0/7** required production artifact categories.
- CAD input closure: **13/13 HOLD**.
- Premium Non-China BOM: **28/28 HOLD**.
- Physical verification: **37 planned cases / 0 run / 0 physical PASS**.
- Product engineering HOLD; EVT CLOSED / NOT READY; Manufacturing Release NOT AUTHORIZED.

### Final decision for this exact tested head

**SOFTWARE / REPOSITORY / REFERENCE-CAD AUTOMATION: PASS** on \`41e9496297d59a37b33c3cb410622014498eae5d\` — six workflows successful, 246 tests passed, compileall passed, and 95-function structural coverage audit passed within its limited scope.

**PRODUCT ENGINEERING: HOLD. ZCOR-6 / FACTORY QUALIFICATION: HOLD. PHYSICAL EVT: NOT RUN / NOT AUTHORIZED. MANUFACTURING RELEASE: NOT AUTHORIZED.**

No supplier contact, RFQ, purchase, payment, CAD disclosure, fabrication, battery assembly, charging, energising or powered movement is authorized. A later code/CAD/test change requires a new exact-head regression; do not transfer PASS from this SHA.


## 13. Historical exact-head Full Fast Track verification — superseded by Section 14

This earlier snapshot is retained for audit history only. Section 14 is the latest verified exact code/test head.

**Canonical PR:** #206 — OPEN / DRAFT / NOT MERGED  
**Branch:** `engineering/ai-home-prototype1-premium-nonchina-20261231`  
**Exact PR head SHA:** `96cb3d0fac27c1c37694200bc12b9f1ce0c2803d`  
**Base SHA:** `dfe98e0c75b27c088ef44c90dec4dc1c408c368f`

### Exact-head CI result: 6/6 SUCCESS

| Workflow | Result | Run |
|---|---|---|
| AI HOME Full Unit Test Suite | SUCCESS — 246 tests; compileall PASS | https://github.com/Pui89/AI-Home-Safety-Robot/actions/runs/52996707240 |
| AI HOME Controlled Component Input Package | SUCCESS — 15 component-input contract tests; empty production intake correctly HOLD | https://github.com/Pui89/AI-Home-Safety-Robot/actions/runs/52996707168 |
| PUI89 Security Audit | SUCCESS — read-only standard-library static audit | https://github.com/Pui89/AI-Home-Safety-Robot/actions/runs/52996707189 |
| PUI89 AI HOME Shared AI Core v0.1 Adapter | SUCCESS — adapter contract tests | https://github.com/Pui89/AI-Home-Safety-Robot/actions/runs/52996707203 |
| PUI89 Automated Repository Quality Gate | SUCCESS — read-only repository audit | https://github.com/Pui89/AI-Home-Safety-Robot/actions/runs/52996707209 |
| AI HOME R04 Reference CAD Reproduction | SUCCESS — reference STEP/URDF rebuild, 190-pair static audit, four-drive gap audit, Rev X1 envelope-only STEP smoke test | https://github.com/Pui89/AI-Home-Safety-Robot/actions/runs/52996707185 |

The Full Unit Test Suite log explicitly reports `Ran 246 tests` and `OK`. It then reports the integrated gate audit as **HOLD**: 13 gates, 0 closed, 6 partial, 7 open/NOT RUN, 13 blockers. The audit itself states that it checks register structure and evidence-reference syntax only; it does not fetch/authenticate evidence, recompute referenced hashes, or execute CAD, FEA, electrical, supplier, safety or physical tests.

The CAD release artifact inventory remains **HOLD / release_ready=false** with 0 files in all seven production categories: native FreeCAD master, STEP exports, mesh exports, editable 2D drawings, controlled 2D PDFs, KiCad schematic and KiCad PCB. The inventory explicitly does not establish geometry correctness, native FreeCAD recompute, supplier provenance, ERC/DRC, safety or EMC compliance.

The R04 workflow generated an envelope-only Rev X1 reference STEP with bounding box 270 × 320 × 304 mm, one valid solid, and SHA-256 `ba580bd066ad0b721b7a4198b438661948c5c637d871c7197f83d7a09bbc3d4d`. The workflow labels this provisional owner-target reference only / not validated / not for manufacture. It does not represent chassis, wheels, motors, gearboxes, battery, BMS, compute, sensors, wiring, connectors, fasteners, guards, dock or payload. Native FreeCAD assembly, component fit, interference, clearance, tolerances, mass, CoG, stability, strength, thermal, electrical safety, mobility, manufacturability and physical safety remain NOT VERIFIED.

The component-input contract job ran 15 tests successfully. Its empty production input template correctly returns HOLD; this is validation of the fail-closed validator, not approval of any component.

### Function traceability

The 95-row Master Function Coverage Register is a requirements/traceability baseline sourced from MFR-001 through MFR-095. Its recorded state is 95 NOT_VERIFIED, 95 NOT_RUN, 0 verified implementations and 0 approved deferrals. The separate 31-row P1 coverage CSV is a subset and must not be mistaken for the complete 95-row register. The objective of deferring no more than three functions is not demonstrated. Each row requires implementation evidence, integration/interface evidence and a verification result before it can be marked verified.

### Remaining not-passed / HOLD items

- Integrated engineering release: 0/13 gates closed; 6 partial; 7 open/NOT RUN; 13 blockers.
- Production CAD: 0/7 production artifact categories.
- CAD source inputs: 13/13 HOLD.
- Premium Non-China BOM: 28/28 HOLD; exact MPN, actual COO/site, ownership/control, sub-tier provenance and official manufacturer evidence not established.
- Component intake: 0 real components / 0 real interfaces / 0 evidence rows; blank package correctly HOLD.
- Four drive interfaces: reference-only gap checks; no approved component geometry or verified functional joints.
- Safety: no competent risk/PLr approval, implemented hardware E-stop/drive isolation/braking chain, stopping-time measurements or physical safety evidence.
- Privacy: no frozen camera inventory, per-camera physical opaque manual shutter and independent hardware capture-inhibit circuit evidence or physical optical/frame-path test.
- Power: no approved chemistry/topology, exact battery/BMS/charger MPNs, verified provenance, released electrical schematic, protection coordination or physical electrical/thermal evidence.
- Mechanical: no native FreeCAD master assembly, production drawings, verified mass/CoG, dynamic swept-volume/tolerance validation, FEA or physical fit.
- Physical verification: 0/37 tests run; 0 physical PASS. All 37 remain NOT RUN/HOLD.
- EVT remains CLOSED / NOT READY. Manufacturing remains NOT AUTHORIZED / NOT FOR MANUFACTURE.

### Decision and next actions

**Software/repository automation:** PASS on exact SHA `96cb3d0fac27c1c37694200bc12b9f1ce0c2803d` (6/6 workflows; 246 unit tests; compileall PASS).  
**Reference CAD:** PASS only for bounded static/reference reproduction and envelope smoke tests.  
**Product engineering:** HOLD. **EVT:** CLOSED. **Manufacturing:** NOT AUTHORIZED.

Continue closing only gaps that can be resolved with verified source inputs and safe, deterministic engineering. Do not fabricate dimensions, component MPNs, COO, supplier ownership, tolerances, risk ratings or physical test results. The new commit created by this baseline update requires a fresh exact-head full Fast Track run; this addendum's CI evidence applies only to SHA `96cb3d0fac27c1c37694200bc12b9f1ce0c2803d` and must not be transferred to the next SHA.


## 14. Final integrated Fast Track revalidation — exact tested head (31 December 2026)

**Canonical PR:** #206 — OPEN / DRAFT / NOT MERGED  
**Canonical branch:** \`engineering/ai-home-prototype1-premium-nonchina-20261231\`  
**Exact code/test commit validated:** \`23763017002200834007f12fbf75828462741dc1\`  
**Validation PR:** #208 was used only to trigger CI on this exact commit; it is temporary validation infrastructure and is closed after evidence capture.

### Exact-head CI result — 6/6 SUCCESS

| Workflow | Result | Run |
|---|---|---|
| AI HOME Full Unit Test Suite | SUCCESS — **293 tests PASS**, compileall PASS | https://github.com/Pui89/AI-Home-Safety-Robot/actions/runs/53000286827 |
| AI HOME Controlled Component Input Package | SUCCESS — 15 legacy contract + 17 provenance integration tests; empty production template remains HOLD | https://github.com/Pui89/AI-Home-Safety-Robot/actions/runs/53000286774 |
| PUI89 Automated Repository Quality Gate | SUCCESS — read-only repository audit | https://github.com/Pui89/AI-Home-Safety-Robot/actions/runs/53000286798 |
| PUI89 Security Audit | SUCCESS — static baseline only; not penetration testing | https://github.com/Pui89/AI-Home-Safety-Robot/actions/runs/53000286853 |
| PUI89 AI HOME Shared AI Core v0.1 Adapter | SUCCESS — adapter contract tests | https://github.com/Pui89/AI-Home-Safety-Robot/actions/runs/53000286784 |
| AI HOME R04 Reference CAD Reproduction | SUCCESS — reference STEP/URDF rebuild, static 190-pair audit, four-drive gap audit and envelope-only STEP smoke test | https://github.com/Pui89/AI-Home-Safety-Robot/actions/runs/53000286782 |

### Component provenance — corrected fail-closed contract

Every production component now requires five separate evidence groups, each bound to exact component ID, manufacturer and MPN:

1. Manufacturer datasheet.
2. Manufacturer STEP/STP source.
3. Actual COO, manufacturing site and lot/serial evidence.
4. Legal entity, beneficial-owner/control chain and sub-tier provenance, with an as-of date.
5. Separate Founder approval identifying exactly PUI89 Founder, an approval reference and an explicit UTC timestamp.

The validator recomputes SHA-256 for package-local evidence, checks HTTPS URLs with a hostname, evidence subject/MPN/manufacturer binding, COO/site matching, prohibited China/PRC/Hong Kong/Macao indicators, and Founder identity/time. The test_fixture_only field must explicitly be true or false. Synthetic fixtures are accepted only through a test-only function argument and are rejected by the production CLI. Test fixtures cannot impersonate Founder approval.

**Important limitation:** hashes establish byte integrity, not issuer authenticity or the truth of supplier claims. Independent human verification of official manufacturer documents, lot/site COO and full ownership/sub-tier evidence is still required. Current production component intake remains empty: 0 real components / 0 real interfaces / 0 production evidence rows; package disposition HOLD.

### Local observation/event software contracts

The separate software traceability map contains **16 MFR software-contract rows** covering sensor-health state, observation validity/uncertainty, configured event rules, local event history, acknowledgement/audit, calibration state, floor-coverage planning, export/deletion, cross-sensor disagreement and notification state.

The offline local runtime has **30 focused contract tests** within the 293-test suite. Recent corrections enforce sensor quality in [0,1], a strict metadata-only event-field allowlist, rejection of nested/binary payloads and invalid event severity. This is software-contract coverage only: no physical sensor acquisition, calibration certificate, independent sensor architecture, storage endurance/power-fail, production UI or notification transport has been validated. The 95-row Master Function Register therefore remains **95 NOT_VERIFIED / 95 NOT_RUN / 0 verified product implementations**; the 16-row software map must not be treated as 16 finished product functions.

### Exact-head R04 reference-CAD results

- Rebuilt 20 reference solids and parsed generated URDF XML.
- Static pairwise audit: **190 pairs**, 0 collision pairs, 0 clearance-fail pairs, minimum non-contact clearance **3.22 mm** against the configured 3.00 mm reference threshold.
- Rev X1 envelope-only reference STEP: one valid solid, bounding box **270 × 320 × 304 mm**.
- Drive audit: **4/4 interfaces remain OPEN / UNVERIFIED**. Motor-to-wheel gap **25.831 mm** and motor-to-chassis gap **43.382 mm** for each reference drive pair. Shafts, gears, bearings, mounts, retention and load paths are not modeled.
- This is not a populated product master assembly, functional drivetrain, dynamic swept-volume/tolerance closure, FEA, verified mass/CoG, physical fit or safety test.

### Remaining not-passed / HOLD inventory

- Integrated engineering release: **13 gates / 0 CLOSED / 6 PARTIAL / 7 HOLD or NOT RUN / 13 blockers**.
- Production CAD release inventory: **0/7** required artifact categories.
- CAD input closure register: **13/13 HOLD**.
- Premium Non-China BOM: **28/28 HOLD**.
- Physical verification: **37 planned cases / 0 run / 0 physical PASS**.
- Master Function Register: **95 NOT_VERIFIED / 95 NOT_RUN / 0 verified product implementations / 0 approved deferrals**. The maximum-three-deferral objective is not yet demonstrated by implemented and verified functions.
- Product engineering HOLD; EVT CLOSED / NOT READY; factory/ZCOR-6 qualification HOLD; Manufacturing Release NOT AUTHORIZED.

### Final disposition for exact tested code/test commit

**SOFTWARE / REPOSITORY / REFERENCE-CAD AUTOMATION: PASS** on \`23763017002200834007f12fbf75828462741dc1\` — six workflows successful, 293 tests passed, compileall passed.

**PRODUCT ENGINEERING: HOLD. ZCOR-6 / FACTORY QUALIFICATION: HOLD. PHYSICAL EVT: NOT RUN / NOT AUTHORIZED. MANUFACTURING RELEASE: NOT AUTHORIZED.**

No supplier contact, RFQ, purchase, payment, CAD disclosure, fabrication, battery assembly, charging, energising or powered movement is authorized. Any later code/CAD/test change requires a new exact-head regression; do not transfer PASS from this commit.


## 16. Final exact-head integrated Fast Track — full 95-function audit (31 December 2026)

**Canonical PR:** #206 — OPEN / DRAFT / NOT MERGED  
**Canonical branch:** \`engineering/ai-home-prototype1-premium-nonchina-20261231\`  
**Exact code/test head validated:** \`52795953d40c7f492739fc3396f19193d83dd0fa\`  
**PR #206 current head after this evidence-only document update:** documentation-only child of the exact tested code/test head above.  
**Temporary validation PR #208:** closed after evidence capture.

### Exact-head CI result — 6/6 SUCCESS

| Workflow | Result | Run |
|---|---|---|
| AI HOME Full Unit Test Suite | SUCCESS — **312 tests PASS**, compileall PASS, both 95-function audits executed | https://github.com/Pui89/AI-Home-Safety-Robot/actions/runs/53002650000 |
| AI HOME Controlled Component Input Package | SUCCESS — 15 legacy contract + 19 provenance integration tests; empty production template remains HOLD | https://github.com/Pui89/AI-Home-Safety-Robot/actions/runs/53002649998 |
| PUI89 Security Audit | SUCCESS — static baseline only, not penetration testing | https://github.com/Pui89/AI-Home-Safety-Robot/actions/runs/53002650127 |
| PUI89 Automated Repository Quality Gate | SUCCESS | https://github.com/Pui89/AI-Home-Safety-Robot/actions/runs/53002649996 |
| PUI89 AI HOME Shared AI Core v0.1 Adapter | SUCCESS | https://github.com/Pui89/AI-Home-Safety-Robot/actions/runs/53002649959 |
| AI HOME R04 Reference CAD Reproduction | SUCCESS — reference STEP/URDF reproduction and static geometry checks | https://github.com/Pui89/AI-Home-Safety-Robot/actions/runs/53002650086 |

### Full 95-function software traceability

The software traceability register contains all **95/95 master function IDs**. CI runs both audits:

- Master coverage audit: \`PASS_TRACEABILITY_STRUCTURE_ONLY\`; 95 master rows, 95 coverage rows, 95 covered IDs, **0 deferred, 0 implemented, 0 test PASS**.
- Software traceability audit: \`PASS_TRACEABILITY_STRUCTURE_ONLY\`; 95 master rows, 95 traceability rows, 95 covered IDs, 0 structural blockers.
- Software status distribution: **51 NOT_IMPLEMENTED; 25 PARTIAL_SOFTWARE_CONTRACT_TESTED; 17 SOFTWARE_CONTRACT_TESTED; 1 ADAPTER_CONTRACT_ONLY; 1 PROHIBITED_CAPABILITY_GUARD_TESTED**.

The status categories refer to software evidence only. The 95-row Master Function Coverage Register remains **95 NOT_VERIFIED / 95 NOT_RUN / 0 verified product implementations / 0 product test PASS**. Zero approved deferrals does not mean the maximum-three-deferral objective is achieved: 51 functions remain NOT_IMPLEMENTED and every product function remains unverified.

Important boundaries:
- MFR-079 safety-command arbitration is **PARTIAL**: deterministic software priority rules exist, but no independent safety controller, physical E-stop/watchdog precedence or drive-isolation authority is proven.
- MFR-041 event logging/recovery, MFR-071 sensor clock synchronisation, MFR-078 localization-confidence inhibit and MFR-090 cross-sensor disagreement are **PARTIAL** software contracts only.
- MFR-094 is a local notification-state machine contract; no production UI, remote transport or delivery receipt is implemented.
- The 95-row audit checks master ID/name, allowed status, boundary/next-action fields and referenced file existence. It does not authenticate evidence, prove every symbol/test mapping, or demonstrate complete product/hardware function.

### Software safety, privacy and local-operation contracts

The offline software contracts cover observation validity/freshness/quality, sensor-health state, configured event rules, local event/audit history, metadata-only storage, startup/shutdown state checks, watchdog heartbeat, motion-request limits, dock-state proposals, unexpected-motion fault state, safety-command priority proposals and local notification state.

- Sensor quality is constrained to [0,1].
- Event ledger accepts an explicit metadata allowlist and rejects unknown/nested/binary payloads; deletion de-identifies retained audit rows.
- Startup/shutdown/watchdog/motion/dock/safety arbitration functions never grant motor, camera-capture, charging or drive-isolation authority.
- The separate floor-capacity planner applies the accessible-area rule as a software calculation only; it does not establish physical robot coverage or actual floor accessibility.

These are software contract tests, not physical sensor acquisition, calibration certificates, clock synchronisation, independent sensor architecture, hardware watchdog, E-stop, braking, dock motion, charge control, storage endurance/power-fail, production UI or notification transport verification. No face-recognition capability is authorized; the prohibited-capability guard is not a complete end-to-end camera/model/data-flow audit.

### Component provenance — production evidence gate

Each production component requires five distinct evidence groups bound to exact component ID, manufacturer and MPN: manufacturer datasheet; manufacturer STEP/STP; lot/site-specific COO; structured legal-entity/beneficial-owner/control and sub-tier provenance; and separate PUI89 Founder approval with reference and UTC timestamp.

The gate checks package-local file hashes, valid HTTPS host, exact MPN/manufacturer/subject, COO and manufacturing-site matching, explicit test_fixture_only boolean, STEP/PDF file types and prohibited China/PRC/Hong Kong/Macao origin/control indicators. Beneficial-owner entries require jurisdiction, ownership percentage or control basis and evidence reference; sub-tier entries require entity, jurisdiction, material/service and evidence reference.

Synthetic fixtures are allowed only in test-only audit mode and rejected by the production CLI. Hashes prove byte integrity only; they do not authenticate issuers or prove the truth of supplier claims. Human primary-source review remains mandatory. Production intake remains empty: **0 real components / 0 real interfaces / 0 production evidence rows; HOLD**.

### Exact-head R04 reference-CAD results

- Rebuilt 20 reference solids and parsed generated URDF XML.
- Static pairwise audit: **190 pairs; 0 collision pairs; 0 clearance-fail pairs; 3.22 mm minimum non-contact reference clearance** against the configured 3.00 mm threshold.
- Envelope-only reference STEP: one valid solid, bounding box **270 × 320 × 304 mm**.
- Drive audit: **4/4 interfaces OPEN / UNVERIFIED**; motor-to-wheel gap **25.831 mm** and motor-to-chassis gap **43.382 mm** for each reference drive pair. Shafts, gears, bearings, mounts, retention and load paths remain unmodeled.
- This is not a populated robot master assembly, drivetrain fit, tolerance-stack closure, FEA, verified mass/CoG, physical test or manufacturing drawing release.

### Remaining not-passed / HOLD inventory

- Integrated engineering release: **13 gates / 0 CLOSED / 6 PARTIAL / 7 HOLD or NOT RUN / 13 blockers**.
- Production CAD release artifact inventory: **0/7** required categories.
- CAD input closure register: **13/13 HOLD**.
- Premium Non-China BOM: **28/28 HOLD**.
- Physical verification: **37 planned cases / 0 run / 0 physical PASS**.
- Master Function Coverage Register: **95 NOT_VERIFIED / 95 NOT_RUN / 0 verified product implementations / 0 product test PASS**.
- Production component intake: empty; no approved MPN/lot/COO/ownership evidence and no Founder-approved production component records.
- Product engineering HOLD; EVT CLOSED / NOT READY; ZCOR-6 and factory qualification HOLD; Manufacturing Release NOT AUTHORIZED.

### Final disposition for exact tested code/test head

**SOFTWARE / REPOSITORY / REFERENCE-CAD AUTOMATION: PASS** on \`52795953d40c7f492739fc3396f19193d83dd0fa\` — 6/6 workflows successful, 312 tests passed, compileall and both 95-function structural audits passed.

**PRODUCT ENGINEERING: HOLD. FACTORY/ZCOR-6 QUALIFICATION: HOLD. PHYSICAL EVT: NOT RUN / NOT AUTHORIZED. MANUFACTURING RELEASE: NOT AUTHORIZED.**

No supplier contact, RFQ, purchase, payment, CAD disclosure, fabrication, battery assembly, charging, energising or powered movement is authorized. Any later code/CAD/test change requires a new exact-head regression; do not transfer PASS from this commit.


## 21. Fast Track continuation — sensor obstruction/service-state contracts (31 December 2026)

**Canonical PR:** #206 — OPEN / DRAFT / NOT MERGED  
**Exact tested source/test head:** \`bf1f6518eea724c081b147144b9df1385d279bd6\`  
**Full Fast Track:** 6/6 GitHub Actions workflows SUCCESS on this exact head.

| Workflow | Result | Run |
|---|---|---|
| AI HOME Full Unit Test Suite | **SUCCESS — 383 tests PASS; compileall PASS** | https://github.com/Pui89/AI-Home-Safety-Robot/actions/runs/53005368412 |
| AI HOME Controlled Component Input Package | **SUCCESS — 15 package-contract + 19 provenance integration tests**; production template remains HOLD | https://github.com/Pui89/AI-Home-Safety-Robot/actions/runs/53005368390 |
| PUI89 Automated Repository Quality Gate | **SUCCESS** | https://github.com/Pui89/AI-Home-Safety-Robot/actions/runs/53005368366 |
| PUI89 Security Audit | **SUCCESS — limited static baseline only** | https://github.com/Pui89/AI-Home-Safety-Robot/actions/runs/53005368655 |
| PUI89 AI HOME Shared AI Core v0.1 Adapter | **SUCCESS** | https://github.com/Pui89/AI-Home-Safety-Robot/actions/runs/53005368424 |
| AI HOME R04 Reference CAD Reproduction | **SUCCESS — static reference geometry only** | https://github.com/Pui89/AI-Home-Safety-Robot/actions/runs/53005368637 |

### Latest software traceability classification

The 95-row software traceability map currently records **19 SOFTWARE_CONTRACT_TESTED, 35 PARTIAL_SOFTWARE_CONTRACT_TESTED, 1 ADAPTER_CONTRACT_ONLY, 1 PROHIBITED_CAPABILITY_GUARD_TESTED, and 39 NOT_IMPLEMENTED**. These are software-contract classifications, not verified product functions. The 95-row Master Function Register remains **95 NOT_VERIFIED / 95 NOT_RUN / 0 verified product implementations / 0 approved deferrals**.

- MFR-066: classifies supplied sensor self-test, obstruction, contamination and signal-quality flags with caller-supplied limits. No physical sensor polling or sensor-specific limits are verified.
- MFR-067: the software safety model fails closed on an open or unknown service-cover input. No physical enclosure switch, tamper circuit or mechanical interlock is verified.
- MFR-037 local status and MFR-043 local access/pairing-related contracts remain software-only; no rendered product UI, physical pairing, secure-element storage or independent security assessment has been completed.

### Remaining not-passed / HOLD inventory

- Integrated engineering release: **13 gates / 0 CLOSED / 6 PARTIAL / 7 HOLD or NOT RUN / 13 blockers**.
- Production CAD inventory: **0/7**; CAD input register **13/13 HOLD**.
- Premium Non-China BOM: **28/28 HOLD**; controlled component intake empty.
- Physical verification: **37 planned tests / 0 run / 0 physical PASS**.
- R04 static reference audit: **190 pairs / 0 collisions / 0 clearance failures / 3.22 mm minimum reference clearance**; all four drive interfaces remain OPEN / UNVERIFIED.
- No native FreeCAD product master assembly, production drawings, FEA, verified mass/CoG, dynamic tolerance closure, physical E-stop, shutter/capture-inhibit, battery/power safety or physical EVT evidence.
- ZCOR-6 and factory qualification HOLD; no supplier contact, RFQ, procurement, payment, CAD disclosure, fabrication, charging, energising or powered movement authorized.

**Disposition:** Software/repository/static reference-CAD automation PASS within tested scope. Product engineering HOLD; Master Function Verification HOLD; component qualification HOLD; EVT CLOSED / NOT AUTHORIZED; Manufacturing Release NOT AUTHORIZED.


## 22. Fast Track continuation — vibration feature comparison contracts (31 December 2026)

**Canonical PR:** #206 — OPEN / DRAFT / NOT MERGED  
**Exact tested source/test head:** \`c48a98bd0f8fd24ea347725642962cefc04579d8\`  
**Full Fast Track:** 6/6 GitHub Actions workflows SUCCESS on this exact head.

| Workflow | Result | Run |
|---|---|---|
| AI HOME Full Unit Test Suite | **SUCCESS — 393 tests PASS; compileall PASS** | https://github.com/Pui89/AI-Home-Safety-Robot/actions/runs/53005729368 |
| AI HOME Controlled Component Input Package | **SUCCESS — 15 package-contract + 19 provenance integration tests**; production template remains HOLD | https://github.com/Pui89/AI-Home-Safety-Robot/actions/runs/53005729364 |
| PUI89 Automated Repository Quality Gate | **SUCCESS** | https://github.com/Pui89/AI-Home-Safety-Robot/actions/runs/53005729371 |
| PUI89 Security Audit | **SUCCESS — limited static baseline only** | https://github.com/Pui89/AI-Home-Safety-Robot/actions/runs/53005729380 |
| PUI89 AI HOME Shared AI Core v0.1 Adapter | **SUCCESS** | https://github.com/Pui89/AI-Home-Safety-Robot/actions/runs/53005729355 |
| AI HOME R04 Reference CAD Reproduction | **SUCCESS — static reference geometry only** | https://github.com/Pui89/AI-Home-Safety-Robot/actions/runs/53005729373 |

### Latest software traceability classification

The 95-row software traceability map currently records **19 SOFTWARE_CONTRACT_TESTED, 38 PARTIAL_SOFTWARE_CONTRACT_TESTED, 1 ADAPTER_CONTRACT_ONLY, 1 PROHIBITED_CAPABILITY_GUARD_TESTED, and 36 NOT_IMPLEMENTED**. These are software-contract classifications, not verified product functions. The 95-row Master Function Register remains **95 NOT_VERIFIED / 95 NOT_RUN / 0 verified product implementations / 0 approved deferrals**.

MFR-052 and MFR-053 now share a vibration feature-comparison contract for motor/gearbox and wheel/bearing/fastener subsystems. It compares caller-supplied RMS, peak, crest-factor and kurtosis features against a caller-supplied baseline and tolerance. It fails closed when calibration is not current and never claims fault diagnosis, anomaly certification or actuation authority. Physical sensor selection, calibrated reference signatures, operating-speed/load/floor matrices, fault signatures and false-positive/negative performance remain unverified.

### Remaining not-passed / HOLD inventory

- Integrated engineering release: **13 gates / 0 CLOSED / 6 PARTIAL / 7 HOLD or NOT RUN / 13 blockers**.
- Production CAD inventory: **0/7**; CAD input register **13/13 HOLD**.
- Premium Non-China BOM: **28/28 HOLD**; controlled component intake empty.
- Physical verification: **37 planned tests / 0 run / 0 physical PASS**.
- R04 static reference audit: **190 pairs / 0 collisions / 0 clearance failures / 3.22 mm minimum reference clearance**; all four drive interfaces remain OPEN / UNVERIFIED.
- No native FreeCAD product master assembly, production drawings, FEA, verified mass/CoG, dynamic tolerance closure, physical E-stop, shutter/capture-inhibit, battery/power safety or physical EVT evidence.
- ZCOR-6 and factory qualification HOLD; no supplier contact, RFQ, procurement, payment, CAD disclosure, fabrication, charging, energising or powered movement authorized.

**Disposition:** Software/repository/static reference-CAD automation PASS within tested scope. Product engineering HOLD; Master Function Verification HOLD; component qualification HOLD; EVT CLOSED / NOT AUTHORIZED; Manufacturing Release NOT AUTHORIZED.


## 25. Fast Track continuation — environmental trend contract (31 December 2026)

**Canonical PR:** #206 — OPEN / DRAFT / NOT MERGED  
**Exact tested source/test head:** \`335cfe8c6fb7197ad3aea1be8ea5c5b9e934cdb3\`  
**Full Fast Track:** 6/6 GitHub Actions workflows SUCCESS on this exact head.

| Workflow | Result | Run |
|---|---|---|
| AI HOME Full Unit Test Suite | **SUCCESS — 412 tests PASS; compileall PASS** | https://github.com/Pui89/AI-Home-Safety-Robot/actions/runs/53006666597 |
| AI HOME Controlled Component Input Package | **SUCCESS — 15 package-contract + 19 provenance integration tests**; production template remains HOLD | https://github.com/Pui89/AI-Home-Safety-Robot/actions/runs/53006666550 |
| PUI89 Automated Repository Quality Gate | **SUCCESS** | https://github.com/Pui89/AI-Home-Safety-Robot/actions/runs/53006666479 |
| PUI89 Security Audit | **SUCCESS — limited static baseline only** | https://github.com/Pui89/AI-Home-Safety-Robot/actions/runs/53006666478 |
| PUI89 AI HOME Shared AI Core v0.1 Adapter | **SUCCESS** | https://github.com/Pui89/AI-Home-Safety-Robot/actions/runs/53006666507 |
| AI HOME R04 Reference CAD Reproduction | **SUCCESS — static reference geometry only** | https://github.com/Pui89/AI-Home-Safety-Robot/actions/runs/53006666519 |

### Latest software traceability classification

The 95-row software traceability map currently records **19 SOFTWARE_CONTRACT_TESTED, 44 PARTIAL_SOFTWARE_CONTRACT_TESTED, 1 ADAPTER_CONTRACT_ONLY, 1 PROHIBITED_CAPABILITY_GUARD_TESTED, and 30 NOT_IMPLEMENTED**. These are software-contract classifications, not verified product functions. The 95-row Master Function Register remains **95 NOT_VERIFIED / 95 NOT_RUN / 0 verified product implementations / 0 approved deferrals**.

MFR-016 and MFR-017 now have a quality-gated environmental trend contract using caller-supplied, evidence-linked time series, minimum sample/duration/gap limits, quality thresholds and caller-supplied slope limits. It can report a candidate trend only; it does not establish calibrated humidity/temperature sensing, safe thermal limits, smoke/fire/gas detection or certified alarm behaviour.

MFR-038 local-first runtime, MFR-037 status projection, MFR-043/093 local access, MFR-044 diagnostics, MFR-066/067 sensor/service state, MFR-069 indicator requests, MFR-089 calibration and MFR-091 read-only storage remain software-only contracts with explicit product/hardware boundaries.

### Remaining not-passed / HOLD inventory

- Integrated engineering release: **13 gates / 0 CLOSED / 6 PARTIAL / 7 HOLD or NOT RUN / 13 blockers**.
- Production CAD inventory: **0/7**; CAD input register **13/13 HOLD**.
- Premium Non-China BOM: **28/28 HOLD**; controlled component intake empty.
- Physical verification: **37 planned tests / 0 run / 0 physical PASS**.
- R04 static reference audit: **190 pairs / 0 collisions / 0 clearance failures / 3.22 mm minimum reference clearance**; all four drive interfaces remain OPEN / UNVERIFIED.
- No native FreeCAD product master assembly, production drawings, FEA, verified mass/CoG, dynamic tolerance closure, physical E-stop, shutter/capture-inhibit, battery/power safety or physical EVT evidence.
- ZCOR-6 and factory qualification HOLD; no supplier contact, RFQ, procurement, payment, CAD disclosure, fabrication, charging, energising or powered movement authorized.

**Disposition:** Software/repository/static reference-CAD automation PASS within tested scope. Product engineering HOLD; Master Function Verification HOLD; component qualification HOLD; EVT CLOSED / NOT AUTHORIZED; Manufacturing Release NOT AUTHORIZED.


## 26. Fast Track continuation — low-battery and camera-shutter fault traceability (31 December 2026)

**Canonical PR:** #206 — OPEN / DRAFT / NOT MERGED  
**Exact tested source/test head:** \`2533b3787bbc169a72b7dbef65849bece254d972\`  
**Full Fast Track:** 6/6 GitHub Actions workflows SUCCESS on this exact head.

| Workflow | Result | Run |
|---|---|---|
| AI HOME Full Unit Test Suite | **SUCCESS — 412 tests PASS; compileall PASS** | https://github.com/Pui89/AI-Home-Safety-Robot/actions/runs/53006985135 |
| AI HOME Controlled Component Input Package | **SUCCESS — 15 package-contract + 19 provenance integration tests**; production template remains HOLD | https://github.com/Pui89/AI-Home-Safety-Robot/actions/runs/53006985238 |
| PUI89 Automated Repository Quality Gate | **SUCCESS** | https://github.com/Pui89/AI-Home-Safety-Robot/actions/runs/53006985288 |
| PUI89 Security Audit | **SUCCESS — limited static baseline only** | https://github.com/Pui89/AI-Home-Safety-Robot/actions/runs/53006985115 |
| PUI89 AI HOME Shared AI Core v0.1 Adapter | **SUCCESS** | https://github.com/Pui89/AI-Home-Safety-Robot/actions/runs/53006985156 |
| AI HOME R04 Reference CAD Reproduction | **SUCCESS — static reference geometry only** | https://github.com/Pui89/AI-Home-Safety-Robot/actions/runs/53006985153 |

### Latest software traceability classification

The 95-row software traceability map currently records **19 SOFTWARE_CONTRACT_TESTED, 46 PARTIAL_SOFTWARE_CONTRACT_TESTED, 1 ADAPTER_CONTRACT_ONLY, 1 PROHIBITED_CAPABILITY_GUARD_TESTED, and 28 NOT_IMPLEMENTED**. These are software-contract classifications, not verified product functions. The 95-row Master Function Register remains **95 NOT_VERIFIED / 95 NOT_RUN / 0 verified product implementations / 0 approved deferrals**.

- MFR-012: supplied battery-pack/cell undervoltage and telemetry faults are classified into software FAULT_HOLD. There is no approved battery/BMS, state-of-charge/reserve prediction, safe docking behaviour or physical protection test.
- MFR-025: camera privacy interlock rejects closed/unknown/fault shutter states and unknown hardware-inhibit inputs in software. No physical shutter, independent capture-inhibit circuit or per-camera electrical fault-injection test is verified.
- These statuses remain PARTIAL_SOFTWARE_CONTRACT_TESTED only; they do not authorize charging, motor enable, camera capture or any actuator.

### Remaining not-passed / HOLD inventory

- Integrated engineering release: **13 gates / 0 CLOSED / 6 PARTIAL / 7 HOLD or NOT RUN / 13 blockers**.
- Production CAD inventory: **0/7**; CAD input register **13/13 HOLD**.
- Premium Non-China BOM: **28/28 HOLD**; controlled component intake empty.
- Physical verification: **37 planned tests / 0 run / 0 physical PASS**.
- R04 static reference audit: **190 pairs / 0 collisions / 0 clearance failures / 3.22 mm minimum reference clearance**; all four drive interfaces remain OPEN / UNVERIFIED.
- No native FreeCAD product master assembly, production drawings, FEA, verified mass/CoG, dynamic tolerance closure, physical E-stop, shutter/capture-inhibit, battery/power safety or physical EVT evidence.
- ZCOR-6 and factory qualification HOLD; no supplier contact, RFQ, procurement, payment, CAD disclosure, fabrication, charging, energising or powered movement authorized.

**Disposition:** Software/repository/static reference-CAD automation PASS within tested scope. Product engineering HOLD; Master Function Verification HOLD; component qualification HOLD; EVT CLOSED / NOT AUTHORIZED; Manufacturing Release NOT AUTHORIZED.


## 27. Full Fast Track verification and consolidated software-function update — 31 December 2026

**Canonical PR:** #206 — OPEN / DRAFT / NOT MERGED  
**Exact tested source/test head:** \`d9ea92603a2280999fd8b8524a4198706a083592\`  
**Full Fast Track:** 6/6 GitHub Actions workflows SUCCESS on this exact head.

| Workflow | Result | Run |
|---|---|---|
| AI HOME Full Unit Test Suite | **SUCCESS — 412 tests PASS; compileall PASS; both 95-function structural audits PASS** | https://github.com/Pui89/AI-Home-Safety-Robot/actions/runs/53007291583 |
| AI HOME Controlled Component Input Package | **SUCCESS**; empty production intake remains HOLD | https://github.com/Pui89/AI-Home-Safety-Robot/actions/runs/53007291482 |
| PUI89 Automated Repository Quality Gate | **SUCCESS** | https://github.com/Pui89/AI-Home-Safety-Robot/actions/runs/53007291791 |
| PUI89 Security Audit | **SUCCESS — static audit scope only** | https://github.com/Pui89/AI-Home-Safety-Robot/actions/runs/53007291493 |
| PUI89 AI HOME Shared AI Core v0.1 Adapter | **SUCCESS** | https://github.com/Pui89/AI-Home-Safety-Robot/actions/runs/53007292012 |
| AI HOME R04 Reference CAD Reproduction | **SUCCESS — static/reference geometry only** | https://github.com/Pui89/AI-Home-Safety-Robot/actions/runs/53007291554 |

### Master function and software traceability

- Master coverage: **95/95 IDs**, exact master names, 0 structural blockers. The audit reports 0 verified implementations and 0 product-test PASS; it validates traceability structure only.
- Software traceability: **95/95 IDs**, 0 structural blockers. Status counts: **28 NOT_IMPLEMENTED; 46 PARTIAL_SOFTWARE_CONTRACT_TESTED; 19 SOFTWARE_CONTRACT_TESTED; 1 ADAPTER_CONTRACT_ONLY; 1 PROHIBITED_CAPABILITY_GUARD_TESTED**.
- Software-contract status is not a claim that the complete product function is implemented, integrated or physically verified.

### Software-only increments captured in the current traceability map

- Local account authentication, roles and session revocation; read-only storage integrity/capacity checks; calibration due-date and supplied-tolerance comparison.
- Evidence-linked maintenance diagnostics; local status snapshot and local-first readiness policy.
- Environmental event/trend analysis from supplied observations; vibration feature extraction and caller-supplied baseline comparison.
- Fail-closed sensor obstruction/service-state classification; advisory status-indicator mapping; media metadata ledger guard.
- Software request gates for supervised mobility, dock alignment, low-battery fault HOLD and per-camera shutter fault/unknown-state handling.
- Candidate cable/spill awareness is limited to model-supplied detections and human review/hold; no physical detection limits are proven.

### Exact-head engineering HOLD results

- Integrated engineering release audit: **13 gates / 0 CLOSED / 6 PARTIAL / 7 HOLD or NOT RUN / 13 blockers**. Audit limitation: it checks register structure and evidence-reference syntax; it does not authenticate evidence, recompute referenced hashes, or execute CAD, FEA, electrical, supplier, safety or physical tests.
- Production CAD artifact inventory: **HOLD / release_ready=false**; all seven production categories remain absent: native FreeCAD master, STEP release exports, mesh exports, editable production 2D drawings, controlled production PDFs, KiCad schematic and KiCad PCB.
- Physical verification plan: **37 planned tests / 0 run / 0 physical PASS**.
- Four drive interfaces remain unverified. No approved production MPN/COO/ownership chain, physical E-stop/motor-disable proof, per-camera physical shutter/hardware-inhibit proof, qualified battery/BMS/charger package, physical EVT or Manufacturing Release evidence.
- Strict ZCOR-6 and Zero-Cost remain binding. Unknown COO/control is HOLD. No supplier contact, RFQ, procurement, payment, CAD disclosure, fabrication, energising or powered movement is authorized.

**Disposition:** Repository/software CI PASS within tested scope; 95-function traceability structure PASS only; R04 reference CAD PASS — STATIC / REFERENCE ONLY; engineering HOLD; EVT CLOSED / NOT AUTHORIZED; NOT FOR MANUFACTURE.


## 27. Fast Track continuation — charge-state, vibration-feature and permitted-zone contracts (31 December 2026)

**Canonical PR:** #206 — OPEN / DRAFT / NOT MERGED  
**Exact tested source/test head:** \`775bb46d42f07571d4eef717b8dec64fda9f55be\`  
**Full Fast Track:** 6/6 GitHub Actions workflows SUCCESS on this exact head.

| Workflow | Result | Run |
|---|---|---|
| AI HOME Full Unit Test Suite | **SUCCESS — 437 tests PASS; compileall PASS** | https://github.com/Pui89/AI-Home-Safety-Robot/actions/runs/53007899215 |
| AI HOME Controlled Component Input Package | **SUCCESS — 15 package-contract + 19 provenance integration tests**; production template remains HOLD | https://github.com/Pui89/AI-Home-Safety-Robot/actions/runs/53007899088 |
| PUI89 Automated Repository Quality Gate | **SUCCESS** | https://github.com/Pui89/AI-Home-Safety-Robot/actions/runs/53007899173 |
| PUI89 Security Audit | **SUCCESS — limited static baseline only** | https://github.com/Pui89/AI-Home-Safety-Robot/actions/runs/53007899092 |
| PUI89 AI HOME Shared AI Core v0.1 Adapter | **SUCCESS** | https://github.com/Pui89/AI-Home-Safety-Robot/actions/runs/53007899062 |
| AI HOME R04 Reference CAD Reproduction | **SUCCESS — static reference geometry only** | https://github.com/Pui89/AI-Home-Safety-Robot/actions/runs/53007899150 |

### Latest software traceability classification

The 95-row software traceability map currently records **19 SOFTWARE_CONTRACT_TESTED, 49 PARTIAL_SOFTWARE_CONTRACT_TESTED, 1 ADAPTER_CONTRACT_ONLY, 1 PROHIBITED_CAPABILITY_GUARD_TESTED, and 25 NOT_IMPLEMENTED**. These are software-contract classifications, not verified product functions. The 95-row Master Function Register remains **95 NOT_VERIFIED / 95 NOT_RUN / 0 verified product implementations / 0 approved deferrals**.

- MFR-011: report-only charging state is derived from supplied power telemetry; it does not authorize charging or prove BMS/charger readback or charge completion.
- MFR-051/MFR-054: vibration sample windows can be converted into RMS, peak, crest factor and kurtosis features only when calibration is reported current. This is feature extraction, not a sensor accuracy, fault diagnosis or anomaly-certification result.
- MFR-070: local permitted-zone polygons are schema/geometry validated in millimetres, including duplicate IDs, degenerate/self-intersecting polygons and evidence references. This is configuration validation only; no map generation, localization, pose estimation or motion authority is included.

### Remaining not-passed / HOLD inventory

- Integrated engineering release: **13 gates / 0 CLOSED / 6 PARTIAL / 7 HOLD or NOT RUN / 13 blockers**.
- Production CAD inventory: **0/7**; CAD input register **13/13 HOLD**.
- Premium Non-China BOM: **28/28 HOLD**; controlled component intake empty.
- Physical verification: **37 planned tests / 0 run / 0 physical PASS**.
- R04 static reference audit: **190 pairs / 0 collisions / 0 clearance failures / 3.22 mm minimum reference clearance**; all four drive interfaces remain OPEN / UNVERIFIED.
- No native FreeCAD product master assembly, production drawings, FEA, verified mass/CoG, dynamic tolerance closure, physical E-stop, shutter/capture-inhibit, battery/power safety or physical EVT evidence.
- ZCOR-6 and factory qualification HOLD; no supplier contact, RFQ, procurement, payment, CAD disclosure, fabrication, charging, energising or powered movement authorized.

**Disposition:** Software/repository/static reference-CAD automation PASS within tested scope. Product engineering HOLD; Master Function Verification HOLD; component qualification HOLD; EVT CLOSED / NOT AUTHORIZED; Manufacturing Release NOT AUTHORIZED.


## 28. Full Fast Track verification — exact PR #206 head 55720480 (31 December 2026)

**Canonical PR:** #206 — OPEN / DRAFT / UNMERGED  
**Branch:** `engineering/ai-home-prototype1-premium-nonchina-20261231`  
**Exact source/test head:** `55720480e266da2804c5bd406cd42b6d7e529c7e`  
**Full Fast Track:** 6/6 GitHub Actions workflows SUCCESS on this exact head.

| Workflow | Exact result | Run |
|---|---|---|
| AI HOME Full Unit Test Suite | **SUCCESS — 437 tests PASS; compileall PASS** | https://github.com/Pui89/AI-Home-Safety-Robot/actions/runs/53008189188 |
| AI HOME Controlled Component Input Package | **SUCCESS — 15 package-contract + 19 provenance integration tests PASS; empty production intake remains HOLD** | https://github.com/Pui89/AI-Home-Safety-Robot/actions/runs/53008189380 |
| PUI89 Security Audit | **SUCCESS — limited static repository baseline only** | https://github.com/Pui89/AI-Home-Safety-Robot/actions/runs/53008189139 |
| PUI89 Automated Repository Quality Gate | **SUCCESS** | https://github.com/Pui89/AI-Home-Safety-Robot/actions/runs/53008189239 |
| AI HOME R04 Reference CAD Reproduction | **SUCCESS — static/reference geometry only** | https://github.com/Pui89/AI-Home-Safety-Robot/actions/runs/53008189240 |
| PUI89 AI HOME Shared AI Core v0.1 Adapter | **SUCCESS — adapter contract scope only** | https://github.com/Pui89/AI-Home-Safety-Robot/actions/runs/53008189175 |

### Exact-head software-function disposition

The 95-row software traceability register classifies **19 SOFTWARE_CONTRACT_TESTED, 49 PARTIAL_SOFTWARE_CONTRACT_TESTED, 25 NOT_IMPLEMENTED, 1 ADAPTER_CONTRACT_ONLY, and 1 PROHIBITED_CAPABILITY_GUARD_TESTED**. This is code/test traceability only. The Master Function Register remains **95 NOT_VERIFIED / 95 NOT_RUN / 0 verified product implementations / 0 approved deferrals**. No function may be marked product-verified solely from unit or contract tests.

### Current not-passed inventory

- Integrated engineering release: **13 gates / 0 CLOSED / 6 PARTIAL / 7 HOLD or NOT RUN / 13 blockers**.
- Production CAD artifact inventory: **0/7 categories** — native FreeCAD master assembly, controlled STEP exports, mesh exports, editable production 2D drawings, controlled drawing PDFs, KiCad schematic and KiCad PCB.
- Physical verification: **37 planned tests / 0 run / 0 physical PASS**.
- Component/provenance intake: **0 real component rows / 0 interface rows / 0 primary-source evidence rows**; the fail-closed validator tests pass, but production intake remains HOLD.
- Four drive interfaces remain unverified; no approved MPN/COO/manufacturing-site/ownership/sub-tier dossiers; no qualified battery/BMS/charger; no physical E-stop, motor inhibit, per-camera shutter/hardware capture inhibit, FEA, electrical/thermal validation, physical EVT or manufacturing release.
- R04 static geometry is reference-only and does not establish a complete product assembly, dynamic swept-volume/tolerance clearance, structural strength, mass/CoG, safety or manufacturability.

**Disposition:** software/repository CI PASS within exact tested scope; component/provenance validator PASS for synthetic regression fixtures only; R04 reference CAD PASS — STATIC / REFERENCE ONLY; engineering HOLD; Master Function Verification HOLD; EVT CLOSED / NOT AUTHORIZED; NOT FOR MANUFACTURE.

No supplier contact, RFQ, NDA, CAD/BOM disclosure, purchase, procurement, payment, fabrication, charging, energising, powered movement or EVT is authorized. PR #206 remains OPEN / DRAFT / UNMERGED.


## 29. Add 95-function verification-protocol crosswalk (1 January 2027)

**Current PR #206 head at this addition:** `acadda99f21ed814b726053e9c1e3fc40e609f64`  
**Full GitHub Actions CI source/test head:** `55720480e266da2804c5bd406cd42b6d7e529c7e` (6/6 workflows SUCCESS; 437 unit tests PASS; compileall PASS).  
**New controlled files:**
- `engineering/prototype-1/AI_HOME_P1_MFR_95_TRACEABILITY_REGISTER.csv` — 95 ordered function rows with verification protocol, evidence requirements, source references and explicit NOT_VERIFIED / NOT_DECIDED status.
- `tests/test_ai_home_p1_mfr_95_traceability.py` — regression tests for ID order, master-register alignment, acceptance/dependency/disposition consistency, protocol presence, evidence status and the maximum-three-deferral rule.

### Protocol crosswalk audit on current PR branch

A read-only audit of the current branch files completed **14/14 checks PASS**: 95 rows; ordered MFR-001–MFR-095; 95 matching master rows; names, acceptance criteria, dependencies and initial dispositions match; all methods are populated, labelled as protocols and distinct from acceptance text; all rows remain NOT_VERIFIED / NOT_DECIDED; all source references are present; no more than three approved deferrals are present.

**Execution boundary:** this 14-check audit was executed against the current branch data through the available read-only repository interface. The new Python unittest file has **not yet been executed by GitHub Actions**: no workflow run was returned for the new commit `acadda99f21ed814b726053e9c1e3fc40e609f64`. Therefore do not claim that the new test has passed under Actions or that the full 437-test suite was rerun on this new head. The last complete GitHub Actions result remains the exact source/test head `55720480e266da2804c5bd406cd42b6d7e529c7e`. No product implementation or verification status is changed by adding this traceability file.


## 30. Integrate fail-closed observation, privacy and human-review software layers (1 January 2027)

**Integrated into PR #206 branch:** `engineering/ai-home-prototype1-premium-nonchina-20261231`  
**Current source/test commit before this documentation update:** `531990ee1dd359dc3cb91a11c3d85b8476942f70`  
**New source/test files copied byte-for-byte from PR #207 head `c30ee2945a177343f3e91e9b95bc28edd994b4b9`:**
- `src/pui89_home/observation.py` — typed sensor-observation schema, timestamp/freshness, finite-value, uncertainty and declared health/calibration/provenance checks; review eligibility only.
- `src/pui89_home/privacy.py` — fail-closed per-camera policy; shutter/inhibit/owner state must be explicitly confirmed; never authorizes capture.
- `src/pui89_home/review_events.py` — evidence-linked in-memory event, severity and human acknowledgement/dismissal; no execution authority.
- `tests/test_ai_home_software_reference_layers.py` — regression tests for these three reference layers.
- `docs/AI_HOME_SOFTWARE_REFERENCE_LAYERS_V1.0.md` — function mapping and explicit non-claims.

The five copied files have identical Git blob SHAs on PR #206 and PR #207, so the source/test content is byte-for-byte the same as the validated reference-layer increment. PR #207 exact head `c30ee2945a177343f3e91e9b95bc28edd994b4b9` completed **6/6 Actions workflows SUCCESS**; its Full Unit Test Suite reports **215 tests PASS** (run https://github.com/Pui89/AI-Home-Safety-Robot/actions/runs/53012218978). This is validation of that increment in PR #207's checkout, not a combined-suite run on PR #206.

The PR #206 software traceability map now links these modules/tests for 19 relevant MFR rows: MFR-023–025, 027–028, 029–036, 041, 045, 071, 089–090 and 094. Existing software classification labels remain unchanged; no product function is promoted to IMPLEMENTED or VERIFIED.

**Combined validation boundary:** PR #206's full 437-test suite passed on exact head `55720480e266da2804c5bd406cd42b6d7e529c7e` before these copied source/test files were added. PR #207's 215-test suite passed with the new reference-layer files on its own exact head. The combined PR #206 tree at `531990ee1dd359dc3cb91a11c3d85b8476942f70` has **not yet received a complete GitHub Actions rerun**; no workflow run was returned for the connector-created commits. Do not claim a combined 469-test or 437+32 PASS until the combined tree is actually executed.

These are software-only layers. Physical sensors, calibration, provenance authentication, physical camera shutter, independent hardware capture inhibit, persistent storage, UI, notification delivery, robot motion and safety hardware remain NOT VERIFIED / HOLD.


## 28. Full Fast Track continuation — notification, multi-unit, update and user-guide contracts (1 January 2027)

**Canonical PR:** #206 — OPEN / DRAFT / NOT MERGED  
**Exact tested source/test head:** `526693b0c3990c4ed2705a1bac4bd17ab9ad3ac5`  
**Full Fast Track:** 6/6 GitHub Actions workflows SUCCESS on this exact head.

| Workflow | Result | Run |
|---|---|---|
| AI HOME Full Unit Test Suite | **SUCCESS — 571 tests PASS; 95-function structural audits PASS; integrated gate and CAD artifact audits correctly HOLD; compileall PASS** | https://github.com/Pui89/AI-Home-Safety-Robot/actions/runs/53013978394 |
| Controlled Component Input Package | **SUCCESS — blank production intake correctly remains HOLD** | https://github.com/Pui89/AI-Home-Safety-Robot/actions/runs/53013978361 |
| Repository Quality Gate | **SUCCESS** | https://github.com/Pui89/AI-Home-Safety-Robot/actions/runs/53013978427 |
| Security Audit | **SUCCESS — limited static repository baseline only** | https://github.com/Pui89/AI-Home-Safety-Robot/actions/runs/53013978356 |
| Shared AI Core v0.1 Adapter | **SUCCESS — adapter contract scope only** | https://github.com/Pui89/AI-Home-Safety-Robot/actions/runs/53013978365 |
| R04 Reference CAD Reproduction | **SUCCESS — static/reference geometry only** | https://github.com/Pui89/AI-Home-Safety-Robot/actions/runs/53013978387 |

### Software traceability — current 95-row classification

| Classification | Count |
|---|---:|
| SOFTWARE_CONTRACT_TESTED | 19 |
| PARTIAL_SOFTWARE_CONTRACT_TESTED | 74 |
| ADAPTER_CONTRACT_ONLY | 1 |
| PROHIBITED_CAPABILITY_GUARD_TESTED | 1 |
| NOT_IMPLEMENTED | 0 |
| **Total** | **95** |

All 95 rows now have an explicit software classification and linked source/test references. This is a traceability-structure result, not product-function verification. MFR-006, MFR-007, MFR-073, MFR-092 and MFR-095 have bounded software contracts and tests but remain PARTIAL because the missing safety hardware, cable geometry, cryptographic/hardware root-of-trust and EMC evidence cannot be created by software-only work.

New software-only increments:
- MFR-002/MFR-004: ideal differential-drive kinematics and conservative advisory path-candidate selection; no motor command, perception/localization accuracy or dynamic mobility proof.
- MFR-010: charging precondition policy only; no charge enable authority or approved battery/BMS/charger.
- MFR-013/014/015/019/020/021/083/084: evidence-linked environmental observation contracts, water-presence input validation and dew-point-margin calculation; no sensor acquisition, calibration or field/chamber validation.
- MFR-023/024/027: per-camera privacy policy and microphone policy contracts; no physical shutter, hardware capture inhibit or microphone mute/capture-path proof.
- MFR-039/040: data-minimised notification-intent and deterministic multi-unit event reconciliation; no network transport, secure device identity or delivery.
- MFR-042: payload SHA-256/target/version/rollback metadata preflight only; no cryptographic signature verification, secure boot, installation or rollback execution.
- MFR-050: safety/privacy quick-start content draft only; explicitly not released and not an operating manual.
- MFR-074/075: human inspection-record and manual-recovery review contracts only; no structural certification, physical isolation, brake release or transport authority.

All software labels describe bounded contracts and test coverage, not verified product functions. The Master Function Register remains **95 NOT_VERIFIED / 95 NOT_RUN / 0 verified product implementations / 0 approved deferrals**.

### Exact-head R04 reference geometry

- 20 concept/reference parts and 190 unique static pairs.
- 0 collision pairs; 0 non-contact clearance-fail pairs.
- Minimum non-contact clearance 3.22 mm against the configured 3.00 mm reference threshold.
- Envelope STEP read-back: 270 × 320 × 304 mm, zero bounding-box delta.
- Four drive interfaces remain OPEN / UNVERIFIED.
- Rev X1 envelope-only STEP is one valid solid; it is not a populated product assembly.

These are static/reference results only. Native FreeCAD product assembly, production STEP/mesh/2D drawings, dynamic swept-volume and tolerance closure, mass/CoG, FEA, physical fit, strength, thermal, electrical safety, mobility and manufacturability remain NOT VERIFIED.

### Remaining engineering and physical HOLD

- Integrated engineering release: **13 gates / 0 CLOSED / 6 PARTIAL / 7 HOLD or NOT RUN**.
- Production CAD/ECAD inventory: **0/7 release artifact categories**; CAD input register **13/13 HOLD**.
- Premium Non-China BOM: **28/28 HOLD**; no production component is approved.
- Physical verification: **37 planned tests / 0 run / 0 physical PASS**.
- No physical E-stop/motor isolation/braking evidence, per-camera opaque shutter and independent hardware capture-inhibit proof, qualified battery/BMS/charger, electrical/thermal/EMC test, physical EVT or independent safety approval.
- ZCOR-6 and factory qualification remain HOLD. No supplier contact, RFQ, purchase, payment, procurement, fabrication, charging, energising, powered movement, EVT or Manufacturing Release is authorized.

**Disposition:** Software/repository/adapter/static reference-CAD automation PASS within the exact tested scope; 95-row traceability structure PASS only; product engineering HOLD; Master Function Verification HOLD; component qualification HOLD; EVT CLOSED / NOT AUTHORIZED; NOT FOR MANUFACTURE. PR #206 remains OPEN / DRAFT / UNMERGED; no merge without Founder approval.


## 29. Local event ledger integrity and export continuation — 1 January 2027

**Canonical PR:** #206 — OPEN / DRAFT / UNMERGED  
**Source/test head:** `6fdd813b8c40e1cac68f1257e7a45ca0f04bec92`

### Implemented and tested software changes

- Added SHA-256 chained audit records to the SQLite local event metadata ledger. Each record binds sequence, event ID, action, timestamp, detail and previous-record hash.
- Added `verify_audit_chain()` to detect record-content changes and broken links.
- Explicit event deletion verifies the existing chain first and refuses to proceed if it is already invalid; it then anonymises event IDs, reseals the intentionally modified audit history and appends a data-deletion record.
- Added persistence-across-reopen tests, tampered-record and tampered-link detection tests, deletion-integrity tests, fail-closed refusal of deletion when the audit chain is invalid, and human review queue/decision tests.
- Added `export_bundle_json()` to export metadata events, audit history and chain status as a versioned JSON bundle. Export is refused when the audit chain is invalid.
- Added a persistent metadata-only review queue and reviewer/note acknowledgement/dismissal method. Decisions are written to the hash-chained audit history; reviewer names are caller-supplied labels, not authenticated identities.
- Updated MFR-034/035/036/041/047 traceability to reflect SQLite persistence, audit chaining, review transitions, export and deletion accurately. MFR-035 and MFR-036 are SOFTWARE_CONTRACT_TESTED; MFR-034 and MFR-041 remain PARTIAL; MFR-047 remains SOFTWARE_CONTRACT_TESTED.

**Security limitation:** SHA-256 chaining is tamper-evident only when checked against a trusted checkpoint. It is not tamper-proof; an attacker able to rewrite the entire database can recompute the chain. It is not a signature, secure element, authenticated remote checkpoint, forensic erasure guarantee or product security certification. Legacy audit rows are rehashed on migration but their pre-migration authenticity is explicitly not established.

### Exact-head CI evidence

- Full Unit Test Suite: **597 tests PASS**, 95-row software traceability structure audit PASS, integrated gate and CAD artifact inventory audits correctly HOLD, compileall PASS.
- Shared AI Core Adapter: SUCCESS.
- Security Audit: SUCCESS.
- Repository Quality Gate: SUCCESS.
- R04 Reference CAD: SUCCESS within static/reference-only scope.
- Controlled Component Input Package: PENDING at document issue; do not claim 6/6 until it completes successfully on this exact head.

### Product boundary remains unchanged

This work improves local software event history, audit integrity checks, data export and deletion contracts only. It does not create a rendered local interface, authenticated identity system, secure hardware-backed log, sensor fault acquisition, automatic fault recovery, alarm certification, storage endurance/power-loss qualification, filesystem forensic erasure, physical EVT or Manufacturing Release.

All 95 Master Function Register entries remain NOT_VERIFIED / NOT_RUN until their individual product evidence is complete. No physical PASS or approved deferral is claimed. CAD production release, 13 CAD input holds, 28 BOM holds, ZCOR-6 supplier qualification and all 37 physical tests remain under the previously stated HOLD status.


## 30. Rev 3.0 — notification queue, time-sync regression and exact-head audit — 1 January 2027

**Pre-documentation code/test head:** `3aa1e34617b7449622046257a0044c64c14d22c1`  
**Fast Track on that exact code/test head:** 6/6 SUCCESS  
**Full Unit Test Suite:** **653 tests PASS**

### Corrected test fixture defect

An earlier run exposed three timestamp synchronisation test failures. The implementation correctly rejected observations whose observation time was later than the declared receive time or later than the evaluation clock. The test fixtures had unintentionally violated those invariants. The fixture was corrected to use a later receive/evaluation time and a genuinely future sample for the future-rejection test. No production acceptance rule was weakened. The exact-head test suite then passed.

### New MFR-094 software implementation

- Added persistent SQLite notification metadata queue with QUEUED, ATTEMPTED, DELIVERED and FAILED states.
- Added attempt counts, transport reference and bounded error-code metadata.
- Added hash-chained audit entries for enqueue, attempt and caller-reported delivery result.
- Queue mutations fail closed when the existing audit chain is invalid.
- Added persistence-across-reopen, valid/invalid transition, required transport reference/error code and tampered-audit refusal tests.
- Updated MFR-094 traceability to SOFTWARE_CONTRACT_TESTED with an explicit boundary: delivery outcomes are caller-reported, not independently verified; no notification transport, product UI, remote delivery, certified alarm or execution authority is implemented.

This is a durable notification queue and delivery-state contract, not an actual transport or proof that a person received a notification.

### Exact-head CI evidence on the pre-documentation code/test head

- Full Unit Test Suite: **653 tests PASS**; 95-row software traceability structure audit PASS; integrated engineering gate audit correctly HOLD; CAD artifact inventory audit correctly HOLD; compileall PASS — run `53018195259`.
- Controlled Component Input Package: SUCCESS — run `53018195234`.
- Repository Quality Gate: SUCCESS — run `53018195270`.
- Security Audit: SUCCESS — run `53018195266`.
- Shared AI Core Adapter: SUCCESS — run `53018195161`.
- R04 Reference CAD Reproduction: SUCCESS within static/reference-only scope — run `53018195237`.

The Rev 3.0 documentation commit must be tested again on its own exact HEAD. The above run IDs belong to the pre-documentation code/test head only.

### Product boundary

The Master Function Register remains **95 NOT_VERIFIED / 95 NOT_RUN / 0 verified product PASS / 0 approved deferrals**. Integrated gates remain **0/13 CLOSED**; 13 CAD inputs remain HOLD; 28 BOM lines remain HOLD; physical verification remains 0/37. No native FreeCAD master assembly, released production CAD/ECAD, approved ZCOR-6 component, physical E-stop/brake, camera shutter/capture-inhibit proof, battery/BMS/charger qualification, physical EMC/ingress/mobility/durability tests, EVT or Manufacturing Release is claimed.


## 31. Rev 3.1 — consolidated PR #207 reconciliation and 654-test exact-head verification (1 January 2027)

**Pre-documentation source/test head:** `27ac88c60febcb3c84c8fe8a82de61f4fc9ede6d`  
**Full Fast Track on that exact head:** 6/6 workflows SUCCESS; Full Unit Test Suite 654/654 PASS; compileall PASS.  
**PR reconciliation:** all 92 files changed by PR #207 are now present in PR #206 (zero missing changed paths). PR #206 remains OPEN / DRAFT / UNMERGED. PR #207 remains OPEN / DRAFT; no merge or close action is implied.

### Software additions and corrections since Rev 3.0

- MFR-071 timestamp metadata-skew evaluator `src/pui89_home/time_sync.py`, synthetic tests and a reference-test note are integrated. It compares supplied timestamp metadata only; it does not synchronise hardware clocks or prove clock accuracy. MFR-071 remains PARTIAL / product NOT VERIFIED.
- MFR-039 now traces to both the data-minimised communication intent gate and the persistent local SQLite notification queue. Queue results are caller-reported, not independently verified; no remote transport, companion app, pairing or authenticated delivery is implemented.
- Notification result validation now rejects non-string and unhashable result values with a controlled ValueError; regression coverage is included.
- The R04 reference generator now reads the controlled `cad/AI_HOME_MASTER_ENVELOPE.json` and derives its external envelope/bumper coordinates from that source. This keeps the 270 × 320 × 304 mm nominal owner target in one configuration source; R04 remains reference/concept geometry only.
- The Rev X2 262 mm height record and historical 3.13 mm discrepancy are explicitly retained as outstanding dimensional exceptions; no scaling, spacer or invented geometry repair was applied.
- Startup self-check now rejects unknown check names and requires the full declared software checklist; software self-check still grants no device-ready or motion authority.

### Current 95-function software traceability

| Classification | Count |
|---|---:|
| SOFTWARE_CONTRACT_TESTED | 19 |
| PARTIAL_SOFTWARE_CONTRACT_TESTED | 74 |
| ADAPTER_CONTRACT_ONLY | 1 |
| PROHIBITED_CAPABILITY_GUARD_TESTED | 1 |
| NOT_IMPLEMENTED | 0 |
| **Total mapped** | **95** |

This is a software reference/contract classification, not product implementation or physical verification. The Master Function Register remains **95 NOT_VERIFIED / 95 NOT_RUN / 0 verified product PASS / 0 approved deferrals**.

### Engineering and physical release state

- Integrated engineering release matrix: **13 gates / 0 CLOSED**. Current dispositions are 2 PARTIAL_REFERENCE_ONLY, 2 NOT_RUN, 5 HOLD, 1 PARTIAL_PUBLIC_CANDIDATE_ONLY, 2 PARTIAL_REQUIREMENTS_ONLY and 1 PARTIAL_PLAN_ONLY.
- Physical verification plan: **37 planned tests / 0 run / 0 physical PASS**.
- Component intake: component, interface and evidence registers remain empty (0 real production rows); the validator's synthetic contract fixtures do not qualify as approved components or provenance.
- BOM and assembly registers remain subsystem placeholders; no approved exact MPN, manufacturer datasheet, native CAD, lot/site COO, ownership/control or sub-tier provenance is established.
- No native FreeCAD master assembly, production STEP/mesh/drawings, KiCad schematic/PCB, qualified battery/BMS/charger, independent physical E-stop/drive-energy inhibit, per-camera physical shutter plus hardware capture inhibit, physical EMC/thermal/ingress/durability evidence or EVT is closed.
- R04 PASS is limited to reproducible reference STEP generation, URDF/static pairwise audit and envelope smoke test. It is not an approved physical assembly or manufacturing design.

**Disposition:** software reference coverage is mapped across all 95 MFR IDs with zero NOT_IMPLEMENTED rows, but product verification remains 95 NOT_VERIFIED. Engineering release remains HOLD; EVT CLOSED / NOT AUTHORIZED; NOT FOR MANUFACTURE. No supplier contact, RFQ, procurement, payment, CAD/BOM disclosure, fabrication, charging, energising or powered movement is authorised. ZCOR-6 and Zero-Cost restrictions remain binding.


## 15. Rev 3.2 — GPT-first vibration acquisition contract

The Rev 3.2 implementation delta adds `src/pui89_home/vibration_record.py`, `tests/test_ai_home_vibration_record.py` and `docs/engineering/AI_HOME_VIBRATION_RECORD_CONTRACT_V0.1.md`. The contract binds each supplied vibration window to sensor identity, mounting location, zone, axis, measurement mode, unit, timezone-aware timestamp, sample rate, sensor health, calibration state, clipping state and evidence reference before descriptive feature extraction.

It keeps ROBOT_SELF and AMBIENT_FIXED_NODE measurements separate, checks freshness and caller-configured window duration, bounds sample count, and rejects malformed, stale, future, clipped, uncalibrated, unhealthy or non-finite records. It does not acquire sensors, select bandwidth, infer thresholds, diagnose mechanical or structural faults, establish environmental coverage, issue a certified alarm or authorize actuation.

The 14 new contract tests passed in a GPT-first isolated local harness. This does not replace exact-repository integration or physical sensor verification. MFR-051 and MFR-054 now reference the new contract and tests; MFR-051–054 remain PARTIAL_SOFTWARE_CONTRACT_TESTED. Exact-head GitHub regression for this Rev 3.2 delta is pending; preserve all product and engineering HOLD states.


### Rev 3.2 privacy fail-closed correction

The per-camera software interlock `src/pui89_home/camera_privacy_interlock.py` now reports only `POLICY_PRECHECK_COMPLETE_HARDWARE_VERIFICATION_REQUIRED` when its supplied software preconditions are satisfied. It always returns `capture_allowed=false` and `frame_path_allowed=false`; no software-only state can authorize frame acquisition. The safety/privacy regression suite was updated to assert this invariant across nominal, closed, unknown, fault, inhibited, startup, permission and remote-command cases. Three isolated local contract tests passed. This does not verify the physical shutter, independent hardware inhibit or actual camera frame path.


## 16. Rev 3.3 — GPT-first engineering calculation kernel

The Rev 3.3 implementation delta adds a dependency-free, unit-explicit calculation kernel and fail-closed mass-properties audit:
- tools/ai_home_engineering_calculations.py
- tools/audit_ai_home_mass_properties.py
- engineering/one-person-build/AI_HOME_MASS_PROPERTIES_INPUT.csv
- tests/test_ai_home_engineering_calculations.py
- docs/engineering/AI_HOME_ENGINEERING_CALCULATION_KERNEL_V0.1.md

The calculator contracts cover (1) evidence-gated total mass and centre of gravity in one declared datum, (2) idealised straight-line longitudinal drive demand, (3) kinematic reaction/braking-distance estimate, (4) battery energy-balance runtime estimate, (5) one-dimensional worst-case/RSS tolerance magnitude and (6) single-node steady-state thermal margin. Inputs are explicit; malformed, unreviewed, out-of-range and non-finite values are rejected. Numerical overflow checks are included.

The mass input register is deliberately header-only: 0 approved production rows, no inferred component masses or coordinates, and audit disposition HOLD. Every mass row requires component ID, common coordinate-frame ID, evidence source/reference/SHA-256, APPROVED review status, reviewer, ISO date and approval reference. The SHA-256 field format is checked; referenced evidence is not authenticated by this tool.

The isolated GPT-first calculation-kernel harness passed 26/26 tests in a temporary test repository with a header-only mass register. This is not the repository's exact-head CI result. The committed test file must pass the full repository suite on the final PR head before CI PASS is claimed.

No production mass/CoG, torque, stopping distance, runtime, thermal margin or tolerance result is claimed because approved product inputs are absent. The drive model omits turning, transient/traction limits and motor curves; stopping estimates require separately validated deceleration; battery estimates omit cell ageing, peak load and safety; tolerance support is not GD&T or assembly simulation; thermal support is not transient analysis or FEA. No physical verification is implied.

The integrated G10 disposition remains PARTIAL_PLAN_ONLY and all engineering/physical release gates remain unchanged. No native CAD, FEA, physical E-stop, battery test, thermal test, EVT or Manufacturing Release is closed. No procurement, supplier contact, energising, charging, powered movement or fabrication is authorized.

**Disposition:** CALCULATION SOFTWARE IMPLEMENTED / PRODUCTION INPUTS 0 / PRODUCT ENGINEERING HOLD / NOT FOR MANUFACTURE.


## 17. Founder-directed mobility decision and Global Compliance by Design — 2 January 2027

### 17.1 Controlled mobility decision

The Founder selected **Architecture A — two powered fixed wheels + two passive casters** as the primary engineering-development candidate. **Architecture B — four powered wheels** remains the backup comparison only. Preserve exactly four wheel positions: WHL-FL, WHL-FR, WHL-RL and WHL-RR.

This decision supersedes earlier working-status statements that Architecture A was only a leading candidate or that the topology was not selected. Historical records remain preserved. The decision does not freeze powered axle orientation, coordinates, wheelbase, track, wheel/caster dimensions, caster trail, mounting interfaces, torque, braking or acceptance thresholds. Those remain HOLD until supported by approved requirements, exact component evidence and engineering calculations.

The legacy R04 four-motor reference geometry is Architecture B-style comparison geometry, not an Architecture A model. Its static collision/clearance result cannot validate the selected A architecture. See [Founder Drive Architecture Decision](AI_HOME_FOUNDER_DRIVE_ARCHITECTURE_DECISION_20270102.md).

### 17.2 Global Compliance by Design

Adopt [PUI89 AI HOME — Global Compliance by Design](PUI89_AI_HOME_GLOBAL_COMPLIANCE_BY_DESIGN_V1.0.md) from Rev X1.

**One Product Architecture. Multi-Market Compliance. Phased Global Launch.**

EU and US requirements are design inputs from the beginning. UK, Canada, Australia, Japan, South Korea, Singapore and Thailand are tracked in the same country-by-country compliance system. Market-specific variants must be controlled; no assumption is made that one SKU, one certificate or one conformity route automatically covers all countries. Country release is permitted only after all applicable legal, safety, conformity, manufacturing and commercial conditions for that exact configuration are evidenced.

This principle is a design and compliance-planning requirement, not a certification or market-approval claim.

### 17.3 Baseline evidence snapshot at parent code head

The selected working branch was based on commit `7a836eca5f5b0356679f5a9fb5f144d6b3793fae` (1 January 2027). Six GitHub Actions workflows completed successfully on that exact parent code head: Full Unit Test Suite, Controlled Component Input Package, R04 Reference CAD Reproduction, Shared AI Core Adapter, Security Audit and Repository Quality Gate. These are software, repository, validator and reference-CAD results only.

The repository evidence continues to show:

- Integrated engineering release matrix: 13 gates, **0 CLOSED**; remaining statuses are partial, HOLD or NOT RUN.
- CAD input register: **13/13 HOLD**.
- Premium Non-China BOM: **28/28 HOLD**; the general master BOM contains subsystem placeholders, not approved physical parts.
- Master Function Register: **95/95 NOT VERIFIED / NOT RUN**, with zero verified product-level PASS and zero approved deferrals.
- Physical verification plan: **37 planned tests / 0 run / 0 physical PASS**.
- No approved native FreeCAD master assembly, controlled production STEP/mesh/2D drawing release or KiCad schematic/PCB release artifacts were established by the repository inventory.
- R04: 20 conceptual/reference solids and 190 static pairs; its result is reference-only and does not prove a complete physical assembly, Architecture A fit, dynamic clearance, tolerance stack, mass/CoG, strength, thermal behaviour, braking or safety.
- Rev X2 exported STL remains recorded at 270 × 320 × 262 mm against the 270 × 320 × 304 mm owner target: 42 mm height discrepancy, OPEN / HOLD.
- No physical AI HOME prototype or physical EVT verification is evidenced. EVT remains CLOSED / NOT AUTHORIZED / NOT FOR MANUFACTURE.

### 17.4 Regression and change-control boundary

The Founder decision, compliance principle and associated register corrections in this increment are documentation / engineering-control changes; no product source-code behaviour is changed. The six-workflow evidence above belongs to the parent code head and must not be relabelled as a test run on a later commit. Do not consume GitHub Actions quota solely to re-run unchanged software because of documentation-only edits; run the relevant regression on the next source-code, CAD-generator or executable-validator change and record the exact head.

### 17.5 Next critical path

1. Convert Architecture A into a dimensioned engineering layout only after performance requirements and exact candidate component interfaces are evidence-qualified.
2. Close wheel/caster coordinates, drive mounting, torque/traction/braking, threshold, load distribution, mass/CoG and dynamic-clearance analyses.
3. Resolve authoritative source CAD and the 42 mm Rev X2 height discrepancy without scaling or invented geometry.
4. Close exact MPN, datasheet, COO, manufacturing-site, ownership/control and sub-tier provenance; preserve ZCOR-6 HOLD until evidenced.
5. Close electrical, battery, thermal, E-stop, motor-disable and per-camera physical privacy-shutter / hardware capture-inhibit design.
6. Prepare the controlled EVT factory package and country-by-country compliance traceability.
7. Keep procurement, factory contact, RFQ, fabrication, energization and physical movement testing gated by separate Founder authorization.

**Disposition remains PRE-EVT / ENGINEERING HOLD / EVT CLOSED / NOT FOR MANUFACTURE.**


### 17.6 Architecture A performance inputs — options prepared, Founder decisions pending

The preliminary [Architecture A Performance Requirement Options](AI_HOME_ARCHITECTURE_A_PERFORMANCE_REQUIREMENT_OPTIONS_V0.1.md) records candidate ranges for indoor speed, threshold crossing, slope, runtime, payload, floor surfaces, turning and stopping. These are sensitivity-analysis inputs only, not approved requirements or product claims. Engineering calculations must compare the options and identify their effects on wheel/caster sizing, torque, traction, braking, stability, battery mass, thermal duty and the 6 kg / 10 kg mass limits. Do not freeze component MPNs or manufacturing geometry until the Founder-approved performance targets and exact component evidence are available.


## 18. Founder-confirmed integrated Master Scope — 2 January 2027

The Founder confirms that the following items constitute **one authoritative PUI89 AI HOME Master Scope**. This section consolidates scope; it does not create a second function register, add function IDs, or replace existing technical baselines.

### 18.1 Function scope — fixed count

- **135 Functions total:** 95 New Functions + 40 Legacy Functions.
- Preserve the existing canonical function IDs, descriptions, dependencies, status history and evidence links.
- Do not renumber, duplicate, remove, or silently redefine any function. Reconcile the 95 New and 40 Legacy entries against their authoritative source registers before asserting the final 135-row inventory is reconciled.
- Engineering work packages, disciplines, documents, tests, release gates and commercial activities are not additional functions unless the Founder explicitly approves a controlled function-register change.

### 18.2 Integrated engineering command and disciplines

The Founder-provided **ULTIMATE MASTER EXECUTION COMMAND — One Engineering Platform. EVT Factory Build Readiness. Global Export Readiness.** is included in this same scope. It covers the complete product and subsystem engineering lifecycle, including product requirements/system architecture; mechanical design and Architecture A four-wheel system; native CAD and drawings; electrical, power, battery/BMS and motor control; embedded software, AI, sensors and connectivity; safety, privacy and cybersecurity; thermal, vibration, noise, reliability and environmental engineering; BOM, supplier qualification and ZCOR-6 provenance; manufacturing, quality, verification and technical documentation; regulatory/global market compliance; and configuration, revision and evidence control.

Architecture A remains the primary development configuration: exactly two powered fixed wheels and two passive casters, with permanent position IDs WHL-FL, WHL-FR, WHL-RL and WHL-RR. Architecture B (four powered wheels) remains comparison/backup only. This does not freeze wheel assignment by position, geometry, interfaces, MPNs or performance limits without supporting evidence and controlled approval.

### 18.3 Lifecycle and release scope

The same Master Scope includes engineering validation; mechanical/electrical/software/AI/safety integration; native CAD and controlled drawings; component qualification and BOM; EVT Factory Build Readiness; separately authorized physical EVT; DVT; PVT; Manufacturing Release; country-specific Global Export Readiness; Commercial Launch Readiness; and Product Lifecycle / after-sales support.

### 18.4 Governance, verification and evidence

Maintain one traceable source of truth linking requirements, the 135-function register, architecture, interfaces, CAD, BOM, risks, verification procedures, results, compliance obligations, manufacturing records, changes and release decisions. Preserve the distinction between software, static-CAD, simulation and physical evidence. No PASS, EVT authorization, Manufacturing Release, certification or country launch may be claimed without its applicable objective evidence and approvals.

### 18.5 Execution and authorization boundaries

Continue from the best verified existing repository baseline; inspect before editing; preserve valid work and revision history; avoid duplicate registers and parallel competing masters; implement and test authorized engineering work; commit only to the designated working branch; do not merge to main or open a PR without authorization. No purchase, paid service, supplier/factory contact, RFQ, hiring, fabrication, assembly, energization, powered movement or physical testing is authorized by this scope statement. Such actions require separate explicit Founder authorization.

**Master Scope disposition:** SCOPE CONFIRMED / IMPLEMENTATION IN PROGRESS / FUNCTION REGISTER RECONCILIATION REQUIRED / ENGINEERING HOLD / EVT CLOSED / NOT FOR MANUFACTURE. This scope confirmation is not evidence that the 135 functions are implemented or verified, nor that any physical or export release gate is closed.

## GPT-first engineering execution policy — Founder confirmed (2 January 2027)

**Execution order: GPT-first → local verification → GitHub last.** This policy applies across the AI HOME engineering programme, its controlled documents and project website summaries where the execution method is described.

1. **GPT-first analysis and implementation:** inspect the existing authoritative baseline before changing anything; reconcile requirements and interfaces; draft specifications, calculations, source code, CAD-generation scripts, BOM schemas, test cases, verification procedures and document updates. Preserve the fixed Master Scope: 135 Functions (95 New + 40 Legacy) plus the ULTIMATE MASTER EXECUTION COMMAND, complete engineering integration, EVT → DVT → PVT → Manufacturing Release, Global Export & Commercial Readiness, Governance, Verification, Evidence and Product Lifecycle. Do not add, duplicate, remove or renumber functions.
2. **Local, free verification:** use available local CPU and free/open-source tools first. Run reproducible unit, contract, regression, static analysis, calculation, CAD geometry, schema, security and simulation checks where the required tools and inputs exist. Record commands, environment, exact inputs, outputs, test counts and evidence hashes. Synthetic or simulated results must be labelled and must never be presented as physical product evidence.
3. **GPT independent review:** inspect test results and generated artifacts, correct defects, check cross-document consistency and trace each result to the exact source revision. Keep software, static-CAD, simulation and physical evidence classifications separate.
4. **GitHub last:** use the working branch for versioned integration after local review. Use GitHub Actions only where remote execution adds necessary reproducibility or capability, and conserve available Actions quota. A prior run is not evidence for a later commit unless it is the exact tested head.
5. **One controlled source of truth:** propagate this policy through relevant authoritative documents and public website summaries without blindly duplicating or overwriting every file. Each document must retain its own purpose, revision history and evidence status; link to the authoritative master policy rather than creating competing copies.
6. **Release and authorization limits:** no PASS without actual evidence. Physical assembly, calibrated measurement, battery/energisation, E-stop and shutter tests, physical EVT, certification and factory validation require real equipment/qualified parties. No purchase, paid service, supplier/factory contact, RFQ, hiring, fabrication, assembly, energisation, powered movement, physical testing, PR or merge to main without separate explicit Founder authorization.

**Status:** GPT-FIRST POLICY ADOPTED / LOCAL VERIFICATION FIRST / GITHUB LAST / IMPLEMENTATION AND EVIDENCE CONTINUE.
