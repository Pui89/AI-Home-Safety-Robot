# PUI89 AI HOME — Product Requirements & Engineering Verification Matrix v1.0

**Product ID:** HOME  
**Baseline date:** 10 December 2026  
**Maturity:** Preliminary requirements for a concept and software/architecture engineering track.  
**Product direction:** Compact four-wheel indoor home-condition awareness, change/anomaly detection and privacy-conscious alerts.  
**Preliminary envelope:** 250–280 × 300–330 × 300–350 mm (W × D × H); complete mass target 4–6 kg; 10 kg maximum design ceiling.

## 1. Purpose and status

This matrix converts the current product concept baseline into traceable requirements and verification plans. It does not claim that a physical product has been built, integrated, tested, field-validated or certified. Dimensions are preliminary targets. Any acceptance values not explicitly quantified here must be baselined through a controlled engineering decision before verification begins.

## 2. Requirements and verification

| Requirement ID | Requirement | Acceptance criteria | Verification method | Required evidence | Current evidence status |
|---|---|---|---|---|---|
| HOME-SYS-001 | Preliminary envelope and mass | Design records shall show W 250–280 mm, D 300–330 mm, H 300–350 mm; complete mass target 4–6 kg and maximum design ceiling 10 kg. | CAD dimensional inspection and calibrated mass measurement on a physical prototype. | CAD, drawing, bill of materials, measured mass record. | Specified targets; physical measurements unavailable. |
| HOME-AI-001 | Home-condition change/anomaly awareness | System shall identify configured observable changes and label unknown/ambiguous conditions as uncertain; alerts shall include evidence/time and avoid unsupported diagnosis. | Scenario-based labelled evaluation in representative lighting/room conditions; false-alert and missed-event analysis. | Scenario catalogue, labelled evidence, confusion matrix, alert-quality report. | Specified; no validated performance. |
| HOME-PRI-001 | Local privacy defaults | Processing and evidence retention shall default to local operation; collection, retention and sharing controls must be explicit and user-configurable; no face identification or covert remote camera activation. | Privacy threat-model review, network-egress inspection, permission and retention tests. | Data-flow diagram, privacy test logs, configuration record. | Specified; implementation not verified. |
| HOME-SAFE-001 | Supplementary alert boundary | Product messaging and UI shall state that the system is not a substitute for certified smoke, fire, gas, carbon-monoxide or electrical protection; it shall not autonomously operate hazardous household systems. | Content/UI review and negative tests for unsupported safety claims or hazardous actuation pathways. | Claims checklist, UI review, API/actuator boundary tests. | Specified; no certified hazard detection. |
| HOME-OPS-001 | Human-reviewed alerts | Alerts shall be advisory, explain evidence and uncertainty, support acknowledgement/dismissal and preserve a local event record; no enforcement or emergency dispatch is implied. | Workflow tests for acknowledge, dismiss, stale event, low confidence and offline state. | UI workflow tests, event records, usability review. | Specified; product usability not validated. |
| HOME-ROB-001 | Indoor mobility envelope | Speed, slope, threshold crossing, stopping distance, obstacle clearance, stability and runtime shall be set only after prototype measurement and risk review. | Simulation followed by controlled indoor mobility tests with safe obstacles and emergency stop. | Test protocol, calibrated measurements, incident/stop logs. | Not yet verified; no physical robot established. |
| HOME-FAIL-001 | Safe degraded mode | On sensor failure, low battery, blocked camera or conflicting observations, the system shall declare degraded/unknown state and avoid presenting a normal/clear condition. | Fault injection and sensor occlusion/disconnect tests. | Fault matrix, test output, state-transition logs. | Specified; execution pending. |

## 3. Common software and AI requirements

| Requirement ID | Requirement | Acceptance criteria | Verification method | Required evidence | Current evidence status |
|---|---|---|---|---|---|
| HOME-CORE-001 | Shared contract compatibility | Product adapter uses versioned Observation, WorldState, ActionProposal and FailureReport contracts; preserves timestamps, provenance, quality, uncertainty and missing/conflicting data. | Schema validation, contract tests and compatibility tests. | Adapter implementation, schema-validation output, compatibility report. | Specified by Shared AI Core; product adapter not yet verified. |
| HOME-CORE-002 | Advisory-only AI boundary | AI may observe, interpret and propose; no direct actuator command or bypass of independent product safety/human authority. | Static/interface audit, negative tests and safety review. | Interface map, negative-test output, hazard review. | Specified principle; product integration not established. |
| HOME-CORE-003 | Offline-first operation | Core status, safety-relevant state and local evidence handling operate without cloud; reconnection never automatically resumes hazardous activity. | Network isolation, reconnect and fault-injection tests. | Test logs, state-transition trace, recovery review. | Specified; product execution not yet verified. |
| HOME-CORE-004 | Abstention and degraded state | Insufficient, stale, invalid or conflicting evidence produces explicit unknown/abstain/degraded state rather than an unsupported confident output. | Negative, stale-data, sensor-loss and conflict tests. | Test fixtures, outputs, error analysis. | Specified; product execution not yet verified. |
| HOME-CORE-005 | Traceable evidence | Every material AI output links to source evidence, model/version, timestamp, quality, uncertainty and operator disposition where applicable. | End-to-end lineage and integrity tests. | Evidence bundle, hash/metadata audit, test report. | Specified; end-to-end product evidence not yet verified. |

## 4. Verification gates

- **V0 — Requirements review:** IDs, assumptions, interfaces, operating domain and measurable acceptance criteria reviewed and approved.
- **V1 — Software verification:** schema, unit, integration, negative, security/privacy and fault-injection tests executed; results retained.
- **V2 — Simulation:** scenario coverage, assumptions, model/version and repeatable results retained. Simulation is not physical validation.
- **V3 — Bench/prototype verification:** calibrated instruments, controlled setup, safety controls and repeatable test records.
- **V4 — Controlled field/closed-course validation:** approved protocol, representative conditions, risk controls, incidents/deviations and independent review.
- **V5 — Compliance/certification:** applicable standards and independent conformity evidence completed where required.

A gate is **not passed** until the required evidence is attached, reviewed and dispositioned. Do not mark a requirement PASS from a proposed design, a document, a generated image or an unexecuted test.

## 5. Change control and ownership

- Requirement IDs are stable; changes require revision history and rationale.
- Product-specific numerical acceptance limits must be approved before a test is considered pass/fail.
- A test record must identify requirement ID, build/commit, hardware and software versions, model/data provenance, setup, operator, date, raw result, deviations and reviewer.
- Safety-critical requirements require independent review; AI model metrics alone cannot establish system safety.
- This matrix is documentation and planning. It does not authorize procurement, hazardous actuation, public-road testing, physical deployment or certification.

## 6. Related baseline

Refer to the product's `PUI89_PRODUCT_CONCEPT_BASELINE_V1.1.md` and the Shared AI Core common contracts and portfolio registry. Keep concept targets, implemented artifacts, test results and validated performance separate.
