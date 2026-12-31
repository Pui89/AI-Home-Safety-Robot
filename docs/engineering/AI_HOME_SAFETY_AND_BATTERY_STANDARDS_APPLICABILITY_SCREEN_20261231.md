# AI HOME Prototype 1 — Safety and Battery Standards Applicability Screen

**Document ID:** PUI89-AIH-SAFE-STD-001  
**Revision:** 1.0  
**Date:** 31 December 2026  
**Status:** PRELIMINARY PUBLIC-SOURCE SCREEN — NOT A COMPLIANCE ASSESSMENT / NOT A CERTIFICATION CLAIM  
**Product:** AI HOME / AIH-X1-001 / indoor mobile home-awareness robot

## 1. Purpose and decision boundary

This screen identifies authoritative standards that should be assessed during product architecture and market-compliance planning. It does not establish that a standard is legally mandatory, that AI HOME falls definitively within its scope, or that the product complies.

The applicable standards depend on the final intended use, product classification, mobility and speed, energy architecture, markets, whether the product is treated as a personal-care/mobile-servant robot or household appliance, and the final design. Obtain a competent product-safety / conformity-assessment review before design freeze or any EVT.

No paid standards purchase, certification engagement, laboratory booking or supplier contact is authorised in the current Zero-Cost preparation phase. Public catalogue abstracts and scope pages are screening evidence only; they are not substitutes for the normative text.

## 2. Preliminary standards register

| Standard | Official scope relevance | AI HOME action | Status |
|---|---|---|---|
| ISO 13482:2014 — Robots and robotic devices: Safety requirements for personal care robots | Includes mobile servant robots and earthbound personal-care robots; addresses human-robot physical-contact hazards. AI HOME is an indoor mobile robot, so applicability must be formally assessed against its actual intended purpose and user interaction. | Use as a primary candidate framework for robot hazard identification, protective measures and information for use; confirm scope and any successor/revision before design freeze. The ISO catalogue page currently lists the 2014 edition as current but also signals expected replacement in the coming months; re-check status at the next design gate. | APPLICABILITY REVIEW REQUIRED |
| ISO 12100:2010 — Safety of machinery: Risk assessment and risk reduction | General machinery safety terminology, risk assessment and risk-reduction methodology; ISO lists this edition as current while a replacement draft is under development. | Establish the product-wide hazard log, foreseeable misuse, risk estimation, risk reduction hierarchy and verification traceability. | DESIGN METHOD CANDIDATE |
| ISO 13850:2015 — Emergency stop function | Functional requirements and design principles for machinery emergency-stop functions; ISO notes it does not itself cover braking or disconnection details that may form part of the E-stop function. | Define the physical E-stop function, latching, intentional reset, priority and prevention of unexpected restart; separately design and validate the energy-isolation/braking implementation. | DESIGN REVIEW REQUIRED |
| IEC 60204-1:2016 + AMD1:2021 — Electrical equipment of machines | Applies to electrical, electronic and programmable electronic equipment/systems of machines, starting at the supply connection to the machine electrical equipment. | Assess applicability to AI HOME's electrical architecture, wiring, protection, control circuits, documentation and verification. | APPLICABILITY REVIEW REQUIRED |
| ISO 13849-1:2023 — Safety-related parts of control systems | Methodology and requirements for design/integration of safety-related control-system parts, including software; it does not prescribe the required performance level for a particular application. | Conduct risk-based determination of required performance level (PLr) for each safety function; design, calculate and validate the complete input-logic-output chain. Do not assign a PLr by assumption. | DESIGN REVIEW REQUIRED |
| IEC 62133-2:2017 + AMD1:2021 — Portable sealed secondary lithium cells/batteries | Safety requirements and tests for portable sealed secondary lithium cells and batteries under intended use and reasonably foreseeable misuse. | Assess only if the final battery/cell configuration and end-use classification fall within its scope. | BATTERY CLASSIFICATION REQUIRED |
| IEC 62619:2022 — Secondary lithium cells/batteries for industrial applications | Covers industrial applications including certain motive applications such as AGVs; special-application standards can take precedence where applicable. | Compare AI HOME's final product classification and battery architecture with the scope; do not assume AGV classification solely because it is mobile. | BATTERY CLASSIFICATION REQUIRED |
| ISO/TR 23482-2:2019 — Application guidelines for ISO 13482 | Guidance for applying ISO 13482, including risk-assessment/risk-reduction guidance for personal-care robots. | Use as a public-scope pointer for specialist review if ISO 13482 is applicable. | GUIDANCE CANDIDATE |

## 3. Mandatory engineering implications for the current design

### 3.1 E-stop and drive safety

- The E-stop must be a physical, readily accessible, deliberate human action, independent of AI, app, voice, network and cloud.
- Define what hazardous energy is removed or inhibited, how residual motion is stopped/held, and what happens on loss of control power.
- Define the safety function from initiating device through logic and final power-control elements; monitoring feedback must be considered.
- Reset must be deliberate and must not itself initiate motion. A separate start action and safe preconditions are required.
- A software state evaluator or GitHub test cannot prove the physical E-stop path, stopping distance/time, brake behaviour, fault tolerance or achieved PL.

### 3.2 Safety-related control system

- Perform hazard analysis before choosing architecture or target PLr.
- Identify each safety function, initiating sensor/device, safety logic, output element, diagnostic feedback, common-cause failures, fault response and validation evidence.
- Separate safety control from application/AI compute. The current software model intentionally never authorises motor enable.
- Validate fault behaviour, diagnostic coverage, restart and foreseeable misuse against the selected standard and actual circuit.

### 3.3 Battery and electrical protection

- First freeze battery chemistry, cell format/count, series/parallel topology, pack voltage, maximum charge/discharge conditions and intended use from verified requirements; do not infer them from envelope or runtime aspirations.
- Select the battery standard only after product and battery classification. IEC 62133-2 and IEC 62619 have different scopes and must not be treated as interchangeable.
- Coordinate cell limits, BMS, fuse, short-circuit protection, charger, dock contacts, reverse polarity, wiring, thermal monitoring and enclosure/venting as a complete system.
- Certification reports and transport test evidence (including UN 38.3 where relevant) are separate evidence items; do not infer one from another.
- No cell/pack procurement, assembly, charging, energising or abuse testing in this zero-cost preparation phase.

### 3.4 Human, pet and domestic environment hazards

Include robot impact/contact, trapping/pinch points, wheel/drive entanglement, stair/drop-off, tip-over, unexpected movement, docking contact faults, liquid ingress, condensation, thermal hazards, acoustic/visual privacy, foreseeable child/pet interaction, manual lifting/recovery and service access. Assess each with the intended environment and user instructions.

## 4. Explicit open items

1. Confirm final intended-purpose wording and whether AI HOME is classified as a mobile servant / personal-care robot for target markets.
2. Build a formal ISO 12100-style hazard log with severity, exposure, possibility of avoidance, risk estimate, risk-reduction measure, residual risk and verification evidence.
3. Determine each safety function and required PLr only after hazard/risk analysis.
4. Define the E-stop circuit and drive/brake energy-isolation topology from exact components.
5. Confirm whether IEC 60204-1 applies to the final product configuration and identify any overriding product-specific standard.
6. Freeze the battery architecture and determine whether IEC 62133-2, IEC 62619 or another product-specific battery standard applies.
7. Map each target-market regulatory requirement and conformity-assessment route after intended markets and final product classification are confirmed.
8. Have a competent independent safety engineer review the complete design before any physical EVT.

## 5. Public authoritative references

- ISO 13482:2014 — https://www.iso.org/standard/53820.html
- ISO/TR 23482-2:2019 — https://www.iso.org/standard/71627.html
- ISO 12100:2010 — https://www.iso.org/standard/12100
- ISO 13850:2015 — https://www.iso.org/standard/13850
- ISO 13849-1:2023 — https://www.iso.org/standard/73481.html
- IEC 60204-1:2016 + AMD1:2021 — https://webstore.iec.ch/en/publication/26037
- IEC 62133-2:2017 + AMD1:2021 — https://webstore.iec.ch/en/publication/70017
- IEC 62619:2022 — https://webstore.iec.ch/en/publication/64073

## 6. Decision

This standards screen identifies material review gaps and is not a compliance pass. Product classification, standard applicability, required safety performance levels, battery classification, target-market regulations and independent review remain OPEN. AI HOME remains ENGINEERING HOLD / EVT CLOSED / NOT FOR MANUFACTURE.
