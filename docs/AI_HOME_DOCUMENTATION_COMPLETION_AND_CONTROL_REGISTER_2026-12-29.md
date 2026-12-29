# AI HOME — Documentation Completion & Controlled Document Register

**Document ID:** P89-HOME-DOC-CTRL-001  
**Revision:** A / 29 December 2026  
**Owner:** PUI89 Founder / Design Authority  
**Prepared by:** GPT  
**Status:** INTERNAL DOCUMENTATION BASELINE COMPLETE FOR CURRENT PRE-EVT SCOPE / TECHNICAL EVIDENCE AND RELEASE GATES OPEN  
**Release:** INTERNAL ONLY — NOT FOR EXTERNAL ISSUE — NOT AN RFQ — NOT BUILD AUTHORISATION

## 1. Purpose and completion definition

This register closes the GPT-authored documentation work that can be completed from the available repository evidence for the current AI HOME Pre-EVT scope. It establishes one index of authoritative documents, controlled registers, supporting references, templates, current revisions and remaining evidence-dependent closures.

“Documentation complete” means the required document structures, instructions, traceability, registers, acceptance procedures, cost controls, supplier evidence requirements and release restrictions have been authored and indexed. It does **not** mean unknown engineering inputs have been guessed, design calculations have passed, physical evidence exists, suppliers have been approved, or the product is ready to manufacture.

The existing factory handoff package remains the single source of truth. This register does not create a second RFQ, replace the Master BOM, replace the CAD closure register, or authorise external release.

## 2. Controlling decisions

1. **Product:** AI HOME only; indoor, supervised, four-wheel concept; no face identification.
2. **Provisional envelope:** W 270 × D 320 × H 304 mm. It is a target, not a verified assembly or frozen manufacturing dimension.
3. **Mass:** 4–6 kg complete-robot target; 10 kg maximum design ceiling; payload TBD.
4. **Area allocation:** 150 m² per robot per accessible floor is an unvalidated planning target. One robot is assigned to one floor; physical 50/100/150 m² trials are NOT RUN.
5. **Geometry discrepancy:** current recorded Rev X2 STL is 270 × 320 × 262 mm, 42 mm below nominal target height. Native CAD and source revision reconciliation remain HOLD. No stretching or inferred geometry is permitted.
6. **Supply chain:** strict Non-China origin, manufacturing-site, material/sub-tier and ownership/control evidence is required. Unknown origin or ownership = HOLD.
7. **Contracting:** one accountable turnkey prime contractor; subcontractors may be used only with disclosure and approval. No factory outreach is authorised by this register.
8. **Authority:** no purchase, NDA/data-room access, RFQ issue, procurement, fabrication, assembly, battery energisation or mobility test without the appropriate written Founder approval and gate clearance.

## 3. Canonical document and register index

All paths below are relative to the repository root. “Document complete” refers to authored content/control structure only; any HOLD/NOT RUN state remains binding.

| ID | Controlled artifact | Role | Documentation status | Evidence / release status |
|---|---|---|---|---|
| DOC-001 | `docs/AI_HOME_DOCUMENTATION_COMPLETION_AND_CONTROL_REGISTER_2026-12-29.md` | Master document index and completion boundary | COMPLETE | Internal only |
| DOC-002 | `docs/AI_HOME_FACTORY_PACKAGE_RELEASE_READINESS_2026-12-29.md` | Release-readiness index | COMPLETE | PRE-EVT / external release HOLD |
| DOC-003 | `docs/AI_HOME_PRE_EVT_INTEGRATED_ENGINEERING_GATE_REVIEW_2026-12-29.md` | Integrated engineering gate review | COMPLETE | G0–G3 not approved |
| DOC-004 | `docs/factory/AI_HOME_FACTORY_HANDOFF_PACKAGE_REV_A.md` | Existing integrated handoff package | COMPLETE AS CONTROLLED DRAFT | Not issued / not RFQ / not build authority |
| DOC-005 | `docs/factory/AI_HOME_FACTORY_DOCUMENT_MANIFEST_REV_A.csv` | Controlled document manifest | COMPLETE | 27 controlled entries; internal |
| DOC-006 | `docs/factory/AI_HOME_REQUIREMENT_TO_TEST_TRACEABILITY_REV_A.csv` | Requirement-to-test traceability | COMPLETE AS TEMPLATE | 32 requirements; NOT RUN |
| DOC-007 | `docs/factory/AI_HOME_DESIGN_VERIFICATION_PLAN_DVP_R_REV_A.csv` | Design verification plan | COMPLETE AS PROCEDURE SET | 58 procedures; NOT RUN |
| DOC-008 | `docs/factory/AI_HOME_TECHNICAL_QUERY_REGISTER_REV_A.csv` | Open technical queries | COMPLETE AS OPEN-ISSUE REGISTER | 33 queries; OPEN/HOLD |
| DOC-009 | `docs/factory/AI_HOME_FACTORY_PACKAGE_STRUCTURAL_AUDIT_2026-12-29.md` | Structural audit and limitations | COMPLETE | Structural checks pass; engineering HOLD |
| DOC-010 | `docs/engineering/PUI89_AI_HOME_SINGLE_PRIME_TURNKEY_REQUIREMENTS_V1.0.md` | Single-prime scope and contract deliverables | COMPLETE | Prime not selected; internal only |
| DOC-011 | `docs/AI_HOME_FOUNDER_COST_MINIMISATION_PRE_FACTORY_2026-12-29.md` | Founder cost-down controls | COMPLETE | Engineering gates open |
| DOC-012 | `docs/AI_HOME_GPT_PRE_FACTORY_EXECUTION_BACKLOG_2026-12-29.md` | GPT work breakdown and exit criteria | COMPLETE | Work items remain evidence-dependent |
| DOC-013 | `docs/AI_HOME_NON_CHINA_SUPPLIER_EVIDENCE_AND_PROTOTYPE_COST_CONTROL_2026-12-29.md` | Supplier provenance and quote controls | COMPLETE | No supplier/part approved |
| DOC-014 | `docs/AI_HOME_GEOMETRY_BASELINE_DECISION_GEO-DCN-001.md` | Controlled geometry decision | COMPLETE | Design freeze HOLD |
| DOC-015 | `docs/AI_HOME_CONTROLLED_PRODUCT_DIMENSIONS_AND_AREA_CAPACITY_BASELINE_V1.0.md` | Product dimensions, mass and area planning | COMPLETE | Targets only; trials NOT RUN |
| DOC-016 | `docs/AI_HOME_INTERNAL_LAYOUT_AND_MASS_BUDGET.md` | Internal layout and mass budgeting method | COMPLETE AS PRELIMINARY STUDY | No selected components or measured mass |
| DOC-017 | `docs/AI_HOME_R05_CAD_SOURCE_CONTROL_AND_28_PART_AUDIT_V1.0.md` | CAD source intake and part-count audit | COMPLETE AS AUDIT FRAMEWORK | Native R05 source not available in inspected tree |
| DOC-018 | `docs/AI_HOME_UNIFIED_ENGINEERING_CAD_SIGNAL_INTEGRATION_V1.0.md` | Cross-discipline engineering and signal architecture | COMPLETE AS ARCHITECTURE SPEC | Implementation not fully verified |
| DOC-019 | `docs/SAFETY_AND_CYBERSECURITY_REQUIREMENTS.md` | Safety and cybersecurity requirements | COMPLETE AS REQUIREMENTS BASELINE | Hazard controls and tests not all executed |
| DOC-020 | `docs/PHYSICAL_PRIVACY_PROTECTION_REQUIREMENTS.md` | Physical privacy requirements | COMPLETE AS REQUIREMENTS BASELINE | Hardware implementation/test HOLD |
| DOC-021 | `cad/ai_home_v0_2/CAD_INPUT_CLOSURE_REGISTER.csv` | Critical CAD input closure | COMPLETE AS REGISTER | 13/13 HOLD |
| DOC-022 | `engineering/one-person-build/MASTER_BOM.csv` | Sole controlled Master BOM | COMPLETE AS REGISTER | 10 subsystem placeholders; all HOLD |
| DOC-023 | `engineering/one-person-build/AI_HOME_ENGINEERING_CALCULATION_INPUT_REGISTER.csv` | Calculation input and evidence register | COMPLETE AS REGISTER | 30/30 HOLD |
| DOC-024 | `engineering/one-person-build/ASSEMBLY_INSTANCE_REGISTER.csv` | Assembly instance and quantity register | COMPLETE AS TEMPLATE | 10 placeholders; HOLD |
| DOC-025 | `engineering/one-person-build/ONE_PERSON_BUILD_STANDARD_V1.0.md` | One-person assembly package standard | COMPLETE AS STANDARD | Actual assembly/build not verified |
| DOC-026 | `tools/validate_ai_home_factory_package.py` | Fail-closed package validator | IMPLEMENTED | Software checks passed in PR workflow |
| DOC-027 | `tests/test_ai_home_factory_package.py` | Validator regression tests | IMPLEMENTED | Covered by successful AI HOME unit-test workflow |
| DOC-028 | `tools/ai_home_preliminary_engineering_calculator.py` | Input-required first-order drive, stopping and battery-energy calculator | IMPLEMENTED | GPT-side tests pass; not a validated design or component approval |
| DOC-029 | `tests/test_ai_home_preliminary_engineering_calculator.py` | Calculator input-validation and equation regression tests | IMPLEMENTED | 6/6 GPT-side tests pass; native repository workflow not yet verified |

## 4. Register and consistency audit

Read-back of the controlled feature-branch files confirms:

- Master BOM: 10 data rows, 47 columns; all 10 rows remain HOLD.
- CAD input closure register: 13 data rows, 14 columns; all 13 rows remain HOLD; priorities P0/P1 and GPT/factory responsibility split are populated.
- Engineering calculation input register: 30 data rows, 11 columns; all 30 remain HOLD.
- Assembly instance register: 10 placeholder rows; no actual assembly is claimed.
- Requirement-to-test traceability: 32 unique requirement IDs; all execution states remain NOT_RUN.
- DVP&R: 58 procedures; all execution states remain NOT_RUN.
- Technical query register: 33 open queries.
- Manifest is updated to index the control and evidence registers, including physical privacy requirements.
- Manifest now also indexes the preliminary engineering calculator and its test module (29 entries total).

GitHub Actions for implementation commit `170691d6007adf7437b46dcdd42668cf80cecea1` completed successfully:
- AI HOME Full Unit Test Suite — SUCCESS, including full unit-test and compile steps.
- PUI89 Security Audit — SUCCESS.
- PUI89 Automated Repository Quality Gate — SUCCESS.

These automated results establish repository/software checks only. They do not establish mechanical design correctness, CAD completeness, component selection, electrical/battery safety, Non-China origin, physical performance, regulatory conformity or manufacturing readiness.

## 5. Open items that documentation cannot truthfully close

The following are not missing prose; they require source files, engineering evidence, qualified review, physical equipment or Founder decisions:

1. Recover native master CAD and linked part files; resolve the 42 mm height discrepancy; generate controlled complete assembly and STEP/2D drawing set.
2. Define and approve the operating design domain, payload, speed, slope, thresholds, duty cycle and measurable acceptance limits.
3. Select exact wheel, motor, gearbox, brake/stop architecture and verify torque, current, thermal, traction and stopping calculations.
4. Select exact battery cells/pack, BMS, charger, protection, wiring, compute, sensors, PCB and connectors; verify ratings and interfaces.
5. Replace subsystem placeholders with exact part-level BOM lines, datasheets, mass, lifecycle, dated quote, manufacturing site, COO, material/sub-tier origin and ownership/control evidence.
6. Close structural loads, material grades, fasteners, mass/CG, wheel reactions, stability, enclosure, clearances and service access.
7. Complete physical camera shutter/capture inhibit and microphone disconnect design where applicable; verify independent hardware behavior.
8. Complete hazard analysis, safety case, EMC/regulatory applicability review and independent engineering reviews.
9. Perform simulations with validated parameters and later correlate against bench/physical results.
10. Build and test the physical prototype under controlled conditions; collect calibrated raw evidence, deviations, corrective actions and retests.
11. Obtain Founder Design Freeze and separate written G4 build authorisation before fabrication.

## 6. Final document disposition

**GPT documentation authorship for the currently defined AI HOME Pre-EVT package is complete to the maximum extent supported by available evidence.** All controlled documents, registers, procedures, cost controls, supplier evidence requirements, traceability, open-query tracking and package controls are indexed above.

**The technical package is not manufacturing-complete.** Do not convert HOLD, TBD or NOT_RUN into PASS to make the document set appear closed. Do not send this internal package to a factory, request quotations, disclose CAD, procure parts, energise the battery or fabricate until the relevant gates and explicit Founder approvals are complete.

**Next GPT work is evidence closure and engineering implementation—not creation of more duplicate documents.** A first-order input-required calculator now supports drive-force/torque, idealized stopping-distance and battery-energy/runtime estimates once sourced values are supplied. It deliberately has no hidden defaults and cannot approve a design. Update these controlled source files in place as real evidence becomes available.
