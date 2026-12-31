# AI HOME — Structural FEA & Thermal Analysis Input Plan

**Document ID:** PUI89-AIH-FEA-PLAN-001  
**Revision:** 0.1  
**Status:** INTERNAL PREPARATION / PLAN ONLY / NO ANALYSIS RUN  
**Product:** AI HOME / AIH-X1-001  
**Phase boundary:** Zero-cost desk and local preparation only. No physical prototype, test loading, powered operation, paid solver or external engineering service.

## 1. Purpose

Define the minimum controlled inputs and review steps for structural and thermal analysis. This plan does not claim that an FEA model exists, a solver is installed, or any stress, deflection, fatigue, thermal or safety result has passed.

The R04 20-part reference model is not the approved Rev X1 physical design. No FEA should be run against guessed component geometry, placeholder material properties, unverified masses or a reference envelope-only solid and then described as product validation.

## 2. Mandatory inputs before analysis

| Input | Required source | Current status |
|---|---|---|
| Authoritative native CAD assembly and per-part solids | Controlled G01 source and revision manifest | HOLD / absent |
| Exact material grades and condition | Manufacturer material certificates/datasheets for each part | HOLD / absent |
| Exact component masses and locations | Datasheets then calibrated physical weighing | HOLD / absent |
| Battery/compute/motor mass and mounting | Approved MPN and controlled CAD | HOLD / absent |
| Fasteners, inserts, joints and contact definitions | Controlled drawings and component data | HOLD / absent |
| Operating domain and prohibited conditions | Approved product requirements and hazard analysis | PARTIAL / requirements only |
| Load cases and combinations | Approved engineering basis, operating limits and safety factors | NOT FROZEN |
| Thermal power dissipation and ambient limits | Exact electrical load budget and manufacturer datasheets | HOLD / absent |
| Solver, version, element formulation and validation | Free/local solver availability and benchmark problem | NOT VERIFIED |

## 3. Structural load-case register

No numerical loads or acceptance margins are invented here. The engineering authority must define and approve each load magnitude, direction, combination and safety factor from the actual operating domain before running analysis.

| ID | Case | Required boundary conditions / outputs | Current status |
|---|---|---|---|
| STR-01 | Gravity and static support | Component mass distribution, wheel/support reactions, chassis displacement and stress | NOT RUN |
| STR-02 | Normal acceleration and braking | Longitudinal load transfer, wheel reactions, mount and fastener loads | NOT RUN |
| STR-03 | Turning / lateral load | Lateral load transfer, stability and mount stresses | NOT RUN |
| STR-04 | Wheel torque reaction | Motor/gearbox mount loads, fastener and local chassis stresses | NOT RUN |
| STR-05 | Floor transition / threshold | Wheel contact, chassis torsion, local impact and clearance | NOT RUN |
| STR-06 | Obstacle contact / bumper | Bumper deformation, energy path, sensor/mount protection | NOT RUN |
| STR-07 | Handling / lifting / service | Approved handling points, enclosure and insert loads | NOT RUN |
| STR-08 | Fastener preload / joint slip | Contact, preload, bearing and separation; only where source data supports it | NOT RUN |
| STR-09 | Battery retention / containment | Mount retention and enclosure response to defined mechanical loads | NOT RUN |
| STR-10 | Modal / vibration | Natural frequencies, mode shapes and excitation ranges based on actual motor/gear data | NOT RUN |

## 4. Thermal case register

| ID | Case | Required inputs / outputs | Current status |
|---|---|---|---|
| TH-01 | Compute steady-state | Exact board power, workload, ambient, airflow, enclosure geometry, junction/case limits | NOT RUN |
| TH-02 | Motor driver and DC/DC | Losses, current duty, switching conditions, thermal path and component limits | NOT RUN |
| TH-03 | Battery normal operation | Cell/pack datasheet limits, charge/discharge duty, ambient and enclosure thermal path | NOT RUN |
| TH-04 | Battery fault / abnormal heating | Manufacturer safety data, BMS behaviour, propagation/containment assumptions and hazard review | NOT RUN |
| TH-05 | Enclosure hot/cold soak | Defined storage/operating environment, material properties, sensor drift and condensation | NOT RUN |

## 5. Solver and verification protocol

- Preferred zero-cost candidate: CalculiX or another verifiably free local solver, subject to confirming installation, supported element types and benchmark validation. Do not use paid cloud/GPU/solver services.
- Pre-processing: controlled geometry, mesh quality report, contact and constraint review, material source traceability and unit audit.
- Convergence: repeat with systematically refined meshes; record element counts, quality metrics, key stress/displacement/temperature outputs and convergence trend. Numerical acceptance tolerance must be approved before analysis; do not invent a pass threshold.
- Sensitivity: vary uncertain material, contact, load and boundary assumptions over justified ranges; identify non-conservative assumptions.
- Review: independent engineering review of load paths, constraints, singularities, contacts, mesh and safety margins.
- Correlation: compare model predictions with physical strain/deflection/temperature measurements only after an approved and safe physical test phase. Do not claim model validation without correlation.
- Preserve native solver inputs, material cards, meshes, solver logs, result files, plots, reviewer sign-off and SHA-256 manifest.

## 6. Exit criteria for G10

G10 may be considered passed only after:
1. G01 authoritative geometry and source revision are controlled.
2. Material properties, mass distribution, fasteners and interfaces are traceable.
3. All relevant structural and thermal cases are approved with justified loads and acceptance margins.
4. Solver setup and benchmark are independently reviewed.
5. Mesh convergence and sensitivity studies are documented.
6. Every critical result meets approved margins with no unresolved failure.
7. Independent review and required physical correlation evidence are complete.

**Current G10 disposition:** PARTIAL_PLAN_ONLY. This document defines the required analysis inputs and cases; no structural FEA or thermal simulation has been executed. G10 remains open and is not a PASS.
