# AI HOME Rev X1 — Product Requirements & Operating Design Domain V1.0

**Document ID:** P89-AIH-PRD-001  
**Owner:** GPT/PUI89 Product Engineering  
**Date:** 29 December 2026  
**Status:** CONTROLLED REQUIREMENTS BASELINE — ENGINEERING HOLD  
**Applies to:** One indoor AI HOME prototype, Rev X1  
**Release:** NOT FOR MANUFACTURE / NOT FOR CUSTOMER USE

## 1. Purpose and authority
This document consolidates the currently evidenced owner requirements and establishes traceable requirement IDs. GPT/PUI89 authors and controls product engineering. A factory may only physically build a subsequently released design and return factual records. This requirements baseline is not a build authorisation.

Requirement states: **BASELINED** = explicit owner/product constraint; **PROPOSED** = engineering requirement awaiting Founder confirmation or validation; **TBD/HOLD** = cannot be specified truthfully without further design evidence; **VERIFY** = requires test evidence.

## 2. Product intent and boundary
AI HOME is a compact, four-wheel, indoor home-assistance/safety robot. It is not a medical device, emergency-response guarantee, security patrol guarantee, childcare substitute, or replacement for human supervision. No face identification is permitted. Local-first operation is preferred; no cloud dependency is assumed or approved.

## 3. Controlled requirements

| ID | Requirement | State | Verification |
|---|---|---|---|
| SYS-001 | Product revision is AI HOME Rev X1; prototype quantity is one. | BASELINED | Configuration audit |
| MEC-001 | Owner target envelope is 270 W × 320 D × 304 H mm. | BASELINED / VERIFY | CAD dimensional inspection |
| MEC-002 | Complete mass target is 4–6 kg; absolute design ceiling is 10 kg. | BASELINED / VERIFY | Calibrated weighing |
| MEC-003 | Mobility is four-wheel indoor operation. Exact drive/support topology is not yet selected. | BASELINED / TBD | CAD/BOM review and mobility test |
| MEC-004 | Payload rating shall not be published or used until structural, traction, braking and stability analyses support it. | BASELINED | Calculation and controlled test |
| SAF-001 | Face identification shall not be implemented, trained, enabled or exposed through user interfaces. | BASELINED | Code/model/configuration audit |
| PRI-001 | If an imaging sensor is selected, it shall have an opaque, user-operated physical shutter and an independent capture-inhibit mechanism. | BASELINED / VERIFY | Design inspection and capture-inhibit test |
| PRI-002 | No audio/video capture or transmission shall occur in a privacy-disabled state. | PROPOSED / VERIFY | Instrumented privacy test |
| SYS-002 | Safety-critical functions shall not depend on cloud availability or AI inference. | PROPOSED | Architecture review and fault injection |
| SAF-002 | Loss of control communications, watchdog expiry or critical fault shall transition to a defined safe state. | PROPOSED / TBD | Fault-injection test |
| SAF-003 | Motion shall be inhibited during startup, maintenance/service mode and unresolved critical faults. | PROPOSED | State-machine review/test |
| ELE-001 | Battery, charger, BMS, wiring, connectors and protection shall be selected as a compatible, traceable system. | PROPOSED / HOLD | Datasheet review and electrical tests |
| CYB-001 | No China-origin compute, hardware, sensors, models/weights, cloud or platform dependency is permitted. | BASELINED | Provenance audit |
| SUP-001 | No China-origin parts, materials, subassemblies, equipment, machines, tools or manufacturing inputs; no Chinese beneficial ownership/control, JV or strategic partner. | BASELINED | Supplier/site/sub-tier evidence |
| SUP-002 | Unknown or unsupported origin is HOLD; distributor country or brand nationality is not COO evidence. | BASELINED | BOM evidence audit |
| MFG-001 | Factory shall build only to released GPT/PUI89 drawings, BOM, instructions and revision. No substitution without approved ECN. | BASELINED | Build traveller audit |
| DOC-001 | All digital engineering and documentation are GPT/PUI89-owned; factory role is physical build and factual records only. | BASELINED | Responsibility audit |
| VAL-001 | No safety, performance, certification or customer-readiness claim without appropriate objective evidence. | BASELINED | Release review |

## 4. Operating Design Domain (ODD)
**Intended environment:** indoor residential spaces on floors suitable for wheeled mobile equipment.  
**Excluded until specifically engineered and verified:** outdoor use; stairs; lifts/escalators; wet floors; standing water; bathrooms/shower areas; ramps beyond a yet-to-be-established slope limit; public roads; industrial sites; unsupervised operation near infants, pets or vulnerable persons; operation in explosive/flammable atmospheres; operation in medical/emergency-critical roles.

The following ODD limits are **TBD/HOLD** and shall not be inferred: floor friction range, floor gaps/threshold height, maximum slope, minimum passage width, obstacle dimensions, lighting range, ambient temperature/humidity, acoustic limits, operating speed, stopping distance, duty cycle, runtime, charging environment and network coverage.

## 5. Use cases and exclusions
Candidate use cases requiring later prioritisation and requirements decomposition:
- indoor presence/obstacle awareness and status reporting;
- user-initiated mobile assistance within the verified ODD;
- local alerts based on validated sensors and deterministic rules;
- supervised movement and return/recovery workflows once dock topology is defined.

The robot shall not claim to detect every fall, intrusion, fire, medical emergency or hazardous condition. AI outputs are advisory and must not override deterministic safety interlocks.

## 6. Assumptions and open decisions
Open decisions include target users and exact task list; sensor modality; camera inclusion; radio protocols; compute platform; drive topology; dock; battery chemistry/pack; speed and runtime; acoustic/visual indicators; human interface; accessibility; payload; ingress protection; applicable market jurisdictions and product classification. Each must be resolved through a documented decision and evidence before dependent design closure.

## 7. Verification and change control
Every requirement must map to a design element, verification method, acceptance criterion, evidence record and revision. A requirement is not verified by being present in this document. Numeric limits may only be added with traceable rationale, source or approved engineering calculation. Founder approval is required for changes to owner targets, ODD, privacy, supply-chain restrictions or intended use.

## 8. Release statement
This is a controlled requirements baseline, not a completed product design. Detailed CAD, ECAD, BOM, calculations, test limits and physical validation remain open. **HOLD — NOT FOR MANUFACTURE.**
