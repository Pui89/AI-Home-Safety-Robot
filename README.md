# PUI89 AI HOME — Indoor Home Assistant Robot

## 360° Engineering — Seven Mandatory Gates

**Unified engineering authority:** [CAD, complete signal catalogue, multimodal fusion, ROS 2, safety, verification and manufacturing integration standard](docs/AI_HOME_UNIFIED_ENGINEERING_CAD_SIGNAL_INTEGRATION_V1.0.md). FreeCAD is the primary mechanical CAD authority; KiCad is used for electronics. The document is a controlled design standard, not evidence of implementation.

Product-specific engineering workflow covering component/datasheet verification, origin and usage rights, circuit/PCB, CAD, firmware, simulation/testing and physical validation: [Open implementation record](docs/engineering/PUI89_AI_HOME_360_ENGINEERING_IMPLEMENTATION_20261226.md). **DOCUMENTED; gate evidence and physical implementation remain NOT YET VERIFIED.**



**Engineering standard:** [PUI89 AI-First Engineering Adoption Profile](docs/PUI89_AI_FIRST_ENGINEERING_ADOPTION_V1_2026-12-20.md)
[English](README.md) · [ภาษาไทย](README.th.md)


## AI implementation audit and integration test backlog (28 December 2026)\n\n[Capability Implementation Audit & Test Backlog Rev 1.0](docs/AI_HOME_CAPABILITY_IMPLEMENTATION_AUDIT_AND_TEST_BACKLOG_V1.0.md) records the source-level status of AIH-AI-001…020, the five-file/31-method test inventory (not executed in this audit), CAD/ICD gaps and the next 18 integration tests. Current release decision: HOLD.\n\n## Factory & export engineering specification (28 December 2026)\n\n**Selected scope:** hybrid area-care · single- and multi-storey deployment · Thailand and export markets. [Factory & Export Engineering Specification Rev 1.0](docs/AI_HOME_FACTORY_EXPORT_ENGINEERING_SPEC_REV1.0.md) defines requirements, provisional qualification targets Q-001…Q-022, DVP&R, factory gates G0–G6 and market-specific compliance evidence. It is a design/RFQ input, not a production release or certification.\n\n## First physical product priority — AI HOME (26 December 2026)

**Execution priority:** AI HOME is the first PUI89 product targeted for a verified, working physical prototype. The other five active products remain in the portfolio.

PUI89 prioritises hands-on Thai technicians and manufacturers who can interpret controlled CAD, fabricate parts, wire systems, assemble mechanisms, troubleshoot faults and produce test evidence. A Ph.D. is not required; demonstrated practical capability is the selection basis.

Engineering workstreams are to run in parallel across CAD/DFMA, fabrication, electrical/power, mobility/stopping, embedded safety, sensors/local AI, privacy/cybersecurity, Non-China sourcing, Thai technician/factory screening, verification/quality and cost/serviceability.

**Current evidence boundary:** R05 reference geometry reports 28 parts and a 260 × 315 × 334 mm envelope, but the geometry is not a manufacturing release. The report records no verified manufacturer parts and no verified non-China-origin parts. Procurement remains HOLD; no physical prototype, approved supplier or passed mobility/safety validation is claimed.

- [AI HOME First Physical Product Parallel Execution Plan](docs/AI_HOME_FIRST_PRODUCT_PARALLEL_EXECUTION_PLAN_V1.0.md)
- [Thai Build-Team & Manufacturer Screening Standard](docs/AI_HOME_BUILD_TEAM_AND_MANUFACTURER_SCREENING_V1.0.md)
- [Parallel execution tracker](docs/AI_HOME_PARALLEL_EXECUTION_TRACKER_V1.0.csv)

## Factory area-coverage design input

**Design target:** one AI HOME unit shall be designed to patrol and provide mobile environmental-awareness coverage for **150 m² per indoor floor**. This is not a validated or guaranteed capability. A 100 m² baseline and 150 m² target qualification test are required before any verified area-coverage claim. Patrol coverage is not simultaneous continuous surveillance. See [AI HOME Area Coverage Requirement — Factory Design Input](docs/AI_HOME_AREA_COVERAGE_REQUIREMENT_V1.0.md).

**Preliminary camera architecture for factory evaluation:** assess four perimeter wide-angle RGB cameras plus one forward RGB-D/depth camera (five optical modules), with 360° FOV/overlap/occlusion validation and a separate 360° ranging-sensor assessment. This is a proposal only; exact parts, placement, performance and provenance are not verified. Deployment planning assumes one robot per floor (two floors = two units; three floors = three units), subject to each floor passing coverage validation. Details: [Factory area coverage and camera architecture requirement](docs/AI_HOME_AREA_COVERAGE_REQUIREMENT_V1.0.md).

**Integrated export engineering baseline:** all camera/sensor, signal, AI/perception/task, safety, cybersecurity, privacy, battery/power, thermal, maintenance, factory validation and EU-first regulatory screening requirements are controlled in [AI HOME Integrated System Architecture & Export Engineering Baseline](docs/AI_HOME_SYSTEM_ARCHITECTURE_EXPORT_BASELINE_V1.0.md). This is an engineering baseline, not a certification, CE declaration, validated 150 m² performance claim or manufacturing release.

## Image Evidence & Licensing Standard

**Real-world reference:** cite genuine indoor mobile robots, home-monitoring sensors, RGB/depth cameras and representative home environments. References show available technologies, not an integrated PUI89 home robot.

**PUI89 concept image:** the compact four-wheel AI HOME artwork is a proposed product design, not proof of a manufactured, integrated or tested device.

**Evidence caption:** distinguish real reference hardware, PUI89 concept artwork, software/simulation screenshots and verified physical test evidence. Do not imply that a concept image demonstrates home monitoring, emergency response or sensor performance.

**Image source & licence:** Image platforms are discovery sources only; neither is blanket-approved. Use an asset only after verifying its exact commercial-use, derivative-work and redistribution rights. Record source page, creator, asset URL, exact licence, required attribution, access date and modifications. Verify the individual asset's reuse, commercial-use, privacy and derivative-work conditions before publication.

## Product and AI system update — 18 November 2026

**Public product summary (EN):** PUI89 AI HOME is a compact, low-profile, four-wheel indoor assistant concept. It observes owner-authorised home conditions, identifies selected unusual events and sends understandable alerts so residents can verify and respond.

**เทคโนโลยีและประโยชน์ (TH):** หุ่นยนต์ผู้ช่วยภายในบ้านแบบ 4 ล้อ ช่วยสังเกตความเคลื่อนไหว การเข้าออก เสียงเตือน และข้อมูลจากเซนเซอร์ที่ติดตั้ง เช่น ควัน ก๊าซ อุณหภูมิ หรือการรั่วซึมของน้ำ เมื่อพบเหตุที่กำหนดไว้จะส่งสัญญาณให้เจ้าของตรวจสอบ เหมาะสำหรับครอบครัว ผู้สูงอายุ ผู้ดูแล และผู้จัดการอาคาร

**AI technology direction:** computer vision and selected object/motion detection; anomaly detection against configured context; optional sound-event classification; edge AI; IoT sensor integration; event fusion, timestamped history, privacy permissions and phone notifications. Sensor types must be selected for the hazard and installed/calibrated appropriately.

**Physical design target:** four-wheel indoor robot; 25–28 cm wide, 30–33 cm deep, 30–35 cm high; 4–6 kg target complete mass and 10 kg maximum design ceiling. These remain design targets; payload and detailed mechanical performance require validation.

**Safety boundary:** AI HOME is an additional awareness layer, not a replacement for certified smoke, fire, carbon-monoxide, gas, electrical or water-protection devices. No physical robot, live sensor integration, alert-delivery reliability or validated home-safety performance is claimed. Consequential alerts require human verification and privacy-aware configuration.

**Project website:** [English](https://pui89.github.io/home.html) · [ภาษาไทย](https://pui89.github.io/home-th.html) · [PUI89 portfolio](https://pui89.github.io/)

---

![PUI89 AI HOME — compact low-profile indoor four-wheel assistant concept](https://pui89.github.io/images/ai-home-compact-four-wheel.svg)

## Product at a glance

**Product direction:** A compact four-wheel indoor assistant for home awareness and everyday support.

**User value:** Help residents notice changes in home conditions and receive understandable, evidence-based prompts for human attention.

**Key capabilities and design priorities:** Indoor scene and condition awareness; home-safety observations; family and emergency support concepts; human-reviewed alerts and privacy-aware operation.

**Evidence maturity:** **Implemented** — early requirements, architecture and software foundations are documented. No physical robot, real sensor integration or validated home-safety performance is established.

**Evidence reviewed:** 17 November 2026. See the [shared PUI89 development record](https://pui89.github.io/) for current evidence, limitations and the next milestone.

**Evidence boundary:** AI recommendations do not replace certified smoke, fire, carbon-monoxide or electrical protection.

**Project links:** [English website](https://pui89.github.io/home.html) · [ภาษาไทย](https://pui89.github.io/home-th.html) · [PUI89 portfolio](https://pui89.github.io/)

---

## Public privacy boundary

This public README is limited to the project overview, approved concept material and evidence that can be shared openly. Do not publish API keys, passwords, private tokens, Wi-Fi or internal network settings, private camera footage, personal or precise location data, detailed security configurations, unreleased engineering specifications, or confidential commercial plans. Keep sensitive material in an appropriately access-controlled private location. If a credential may have been exposed, revoke it; removing it from the latest commit does not remove it from Git history.

## Open-source-first engineering

PUI89 prioritises open-source software, transparent licensing, reproducible workflows and evidence-led collaboration. Model weights, datasets, hosted services and hardware are assessed separately for provenance, licence terms, security, data handling, resource requirements and intended use. Public availability alone does not establish permission for reuse or commercial deployment.


> **PUI89 engineering standard:** [Simple, Safe and Professional](https://github.com/Pui89/Pui89.github.io/blob/main/docs/PUI89_SIMPLE_SAFE_PROFESSIONAL_STANDARD.md) — shared guidance for usability, safety, evidence, privacy and maintainable engineering.

> **PUI89 | Intelligent Systems. Verifiable Decisions. Safer Outcomes.**
> 
> **Project:** PUI89 AI HOME  
> **Focus:** Indoor home-assistant robot concept and home-safety software platform  
> **Development stage:** Initial Stage 2 indoor-perception decision layer added; no completed robot, live camera input or real sensor integration is established.
> 
> **Project website:** [English](https://pui89.github.io/home.html) · [ภาษาไทย](https://pui89.github.io/home-th.html) · [PUI89 portfolio](https://pui89.github.io/)
> 
> **Validation boundary:** AI recommendations do not replace certified smoke, fire, carbon-monoxide or electrical protection; no physical safety function is claimed.

## Project overview

**PUI89 AI HOME** is an indoor, four-wheel assistant concept for home-condition awareness and everyday support. The project is software-first and evidence-led.

- **Stage:** early software foundation and product requirements; no completed robot or real sensor integration is established.
- **Purpose:** help residents notice changes, understand evidence and decide when human attention is needed.
- **Websites:** [English](https://pui89.github.io/home.html) · [ภาษาไทย](https://pui89.github.io/home-th.html) · [PUI89 portfolio](https://pui89.github.io/)
- **Repository:** [Pui89/AI-Home-Safety-Robot](https://github.com/Pui89/AI-Home-Safety-Robot)
- **Related product:** [PUI89 AI NOMAD](https://github.com/Pui89/AI-Mobile-Assistant-Robot) is a separate indoor/outdoor and travel platform.

![PUI89 AI HOME — compact low-profile indoor four-wheel assistant concept](https://pui89.github.io/images/ai-home-compact-four-wheel.svg)

*Concept illustration built as an embedded SVG. Proposed design only; physical construction and validation remain pending.*

## Compact physical design target — AI HOME

The revised compact form factor is a **proposed design target**, subject to CAD, component selection and physical validation.

| Parameter | Revised target |
|---|---:|
| Width (W) | **25–28 cm** |
| Length / depth (D) | **30–33 cm** |
| Height (H) | **30–35 cm** |
| Complete robot mass | **4–6 kg target**, including battery and all installed hardware |
| Maximum complete robot mass | **10 kg design ceiling**, including battery and all installed hardware |
| Payload | **TBD**; define after structural, traction, braking and stability calculations |
| Mobility | Four wheels; indoor use |

The external dimensions include the wheels, fixed sensor housing and all permanent external features. Robot mass includes the chassis, enclosure, wheels, motors, battery/BMS, computer, sensors, wiring, connectors, fasteners and guards; payload is accounted for separately.

**Design intent:** a small, low-profile indoor assistant. Keep the battery and other heavy components low and near the centreline. Prioritise a short wheelbase, protected wheels, stable turns, safe stopping, service access and adequate ventilation. Do not add optional displays, audio or sensors unless their function justifies their mass, power and cost.

**Mass-reduction strategy:** use a lightweight but adequately stiff frame; consolidate compute/control electronics where technically appropriate; choose motors from calculated wheel torque and duty cycle rather than oversizing; minimise brackets, fasteners and duplicated housings; use appropriately rated lightweight enclosure materials; and maintain a component-level mass ledger. Do not reduce battery protection, electrical protection, wheel guarding or structural safety to meet the target.

**Engineering checks before design freeze:** verify the complete external envelope in CAD; weigh every selected component and the assembled robot; calculate centre of gravity and tip resistance; validate the 1 kg initial payload and separately assess the 2 kg stretch target, wheel loading, floor transitions, stopping distance, battery containment/charging, thermal behaviour, ventilation, acoustic performance and maintenance access.

**Status: PROPOSED / NOT MEASURED / NOT VALIDATED.** The 4–6 kg target and 10 kg maximum are design targets, not measured results from a physical prototype. Payload capacity remains TBD and must be established through engineering analysis and testing. No stair climbing, outdoor terrain capability, waterproofing, fire resistance, IP rating or certified safety performance is claimed.


## What it is designed to monitor

Research areas include water leaks and moisture; temperature, humidity and heat; smoke/fire-related signals from appropriate certified devices; non-invasive electrical indicators; visible surface or vibration changes; and environmental changes such as sound and light.

These are monitoring and evidence-research areas—not validated detection, diagnosis or prevention capabilities.

## Proposed operating modes

AI HOME is intended to support three distinct, supervised product modes. These are proposed product requirements and research directions—not implemented, integrated or validated safety functions.

### Mode 1 — Intelligent Living & Environmental Safety

Support owner-supervised awareness of household and building conditions:

- Monitor supported sensor readings and anomalies for temperature, humidity, air quality, water-leak indicators, smoke/gas sensor alerts and equipment conditions where suitable sensors are installed.
- Support building-vibration observation and comparison with a documented baseline; distinguish robot-generated vibration and sensor faults from environmental measurements.
- Assist visual review of visible cracks, moisture marks and surface changes. These are screening observations only, not structural diagnoses or safety certifications.
- Maintain timestamped observations, sensor-health status, uncertainty and reviewable event history.

### Mode 2 — Home Security

Provide privacy-aware, owner-configured security awareness inside the home:

- Detect people and relevant objects in permitted camera views.
- Notify the owner about unexpected visitors or entry events when supported by configured door/window sensors and authorized monitoring zones.
- Monitor owner-designated restricted areas and report possible zone-entry events for human verification.
- Detect selected sound events such as alarms, glass-breaking-like sounds or calls for help, subject to microphone permissions and task-specific validation.
- Identify visible signs of forced entry, such as a damaged window or door, as indications requiring human inspection—not proof of a crime.
- Create concise event records with timestamp, room/zone label, event category, confidence/uncertainty and minimum necessary evidence.
- Support owner-approved notification to designated contacts; emergency calls or external sharing must require explicit configuration and appropriate confirmation.

### Mode 3 — Family & Emergency Care

Support household safety awareness without presenting AI HOME as a medical device or substitute caregiver:

- Research fall-like event detection, prolonged inactivity alerts and calls-for-help detection, with clear uncertainty and human confirmation.
- Support child and pet presence awareness in owner-designated risk areas, subject to privacy and supervised operation.
- Provide emergency event summaries and notify configured caregivers or household contacts when authorized.
- Never diagnose a medical condition or infer a person's identity, health status or intent from appearance alone.

### Shared operating and privacy requirements

- No facial recognition or identity profiling by default. Use temporary, session-limited tracking only when necessary and authorized.
- Do not label a person as an intruder or criminal based solely on appearance, presence or an AI score. Distinguish an observed event from an interpretation.
- Minimise indoor audio/video collection; provide clear owner controls for camera/microphone activation, access permissions, retention and deletion.
- Do not expose private camera footage, floor plans, detailed security configurations, access credentials or resident routines in public documentation.
- Do not autonomously lock or unlock doors, operate barriers, disable alarms, control breakers/valves/appliances, pursue or physically restrain people.
- Certified smoke, fire, carbon-monoxide, gas and electrical protection devices remain primary. AI must not delay evacuation or emergency procedures.
- Consequential alerts and responses require human review. Safe-stop, obstacle avoidance and manual recovery remain independent of security-mode decisions.
- Every capability remains proposed until sensor suitability, model provenance/licensing, privacy controls, false-alarm behaviour and real-world performance are tested and documented.

## Shared AI Core

The project is designed to use versioned `WorldState`, `Observation`, `ActionProposal` and `FailureReport` contracts, with evidence provenance, timestamps, sensor-health checks, uncertainty handling, safety gates and human-reviewed recommendations.

## AI Model & Intelligence profile

**Candidate capability profile:** Object Detection, Image Segmentation and Object Tracking for indoor scene awareness; Sensor Fusion and Anomaly Detection for environmental/sensor-health alerts; bounded VLM/LLM assistance for explanation and communication; Predictive Models only for evidence-supported trends. Certified safety devices remain primary; AI is not an emergency authority.

All nine shared capability families and their definitions, evaluation requirements, provenance/uncertainty rules and safety boundaries are maintained in the [PUI89 Shared AI Core Model Intelligence Framework](https://github.com/Pui89/PUI89-Shared-AI-Core/blob/main/docs/architecture/PUI89_MODEL_INTELLIGENCE_FRAMEWORK_V1.0.md). This product profile is a **candidate engineering allocation**, not evidence of model installation, runtime integration, benchmark results, field validation or certified performance. Select and enable each capability only after product-specific requirements, approved data, compute/energy budgets and verification gates are satisfied.

## Safety and privacy

- Certified smoke, fire, carbon-monoxide and electrical protection devices remain primary.
- Never delay evacuation or emergency procedures for AI analysis.
- Do not control locks, breakers, valves, appliances or certified alarms.
- Do not claim structural, fire, electrical or mould diagnosis without suitable independent validation.
- Stop when localization, obstacle evidence or battery state is uncertain; minimise personal data.

## Development approach

Requirements and hazard analysis → software contracts and synthetic tests → evidence reports → simulation → reviewed sensor integration. No physical safety performance, real-world sensor accuracy or certified function is currently claimed.

## Engineering foundation — Phase 2

The following documents define the proposed engineering baseline. They are requirements and test plans, **not evidence that a robot or safety function has been built or validated**.

- [Product requirements](docs/PRODUCT_REQUIREMENTS.md) — scope, users, measurable requirements and design targets.
- [System architecture](docs/SYSTEM_ARCHITECTURE.md) — evidence flow, shared AI Core contracts and human-review boundary.
- [Safety and cybersecurity requirements](docs/SAFETY_AND_CYBERSECURITY_REQUIREMENTS.md) — safety gates, privacy and security controls.
- [Verification and validation plan](docs/VERIFICATION_AND_VALIDATION_PLAN.md) — software, simulation, bench and supervised test stages.
- [Hardware specification](docs/HARDWARE_SPECIFICATION.md) — component selection criteria and TBD engineering values; research only, no purchasing.
- [Power, battery and Five-Sense engineering baseline](docs/AI_HOME_POWER_AND_FIVE_SENSE_ENGINEERING_BASELINE.md) — proposed power states, battery sizing method, chip-level inventory, six sensor groups, privacy boundaries and verification gates; no parts selected or validated.
- [Preliminary internal layout and historical mass plan (superseded by the current 4–6 kg target / 10 kg maximum)](docs/AI_HOME_INTERNAL_LAYOUT_AND_MASS_BUDGET.md) — packaging zones, category-level BOM and engineering gates; planning allocations only, not measured weights or selected parts.\n- [Indoor Perception MVP](docs/INDOOR_PERCEPTION_MVP.md) — initial deterministic CPU-first decision layer, conservative safe-hold logic and repeatable unit tests; no vision model or hardware integration is claimed.

### Software-only MVP demonstrator

The first AI HOME MVP work is being developed as a browser-only demonstrator. It uses synthetic temperature and humidity values; it is not connected to physical sensors.

- [MVP product specification](docs/MVP_PRODUCT_SPECIFICATION.md)
- [Sensor integration specification](docs/SENSOR_INTEGRATION_SPECIFICATION.md) — interface and validation requirements; no part selected or purchase approved.
- [Local dashboard specification](docs/DASHBOARD_SPECIFICATION.md)
- [Test and validation plan](docs/TEST_AND_VALIDATION_PLAN.md)
- [Open the local dashboard demo](demo/ai-home-dashboard/index.html) — open this HTML file in a modern browser; no installation is required.
- [Run the browser-based software self-tests](demo/ai-home-dashboard/tests.html) — execute deterministic decision-core checks locally without packages or network access.

The demo has configurable example thresholds and normal, warning, stale, disconnected and invalid scenarios. All readings are simulated, session-only and local to the browser. This work does not establish real sensor accuracy, a built robot, certified alarm capability or physical safety performance.

## Hardware & Materials Sourcing

PUI89 uses a traceable sourcing workflow for materials, mechanical parts, sensors, compute, power and control components. See the [bilingual Hardware & Materials Sourcing guide](https://pui89.github.io/materials.html) for the process covering exact manufacturer/model identification, Thailand and international supplier discovery, country-of-origin evidence, dated pricing and availability, lead times, shipping, compatibility checks and verification gates. Product-specific candidates are added only when supported by evidence; research candidates are not purchases or validated hardware.

### Prototype materials & cost snapshot

**Planning allowance for one research prototype: ฿29,000–90,500.** This is a preliminary estimate from the [PUI89 project-specific BOM](https://pui89.github.io/materials.html#project-boms), not a supplier quotation or verified current market price.

Indoor four-wheel home assistant; 4–6 kg target design mass and 10 kg maximum design mass.

| Main item | Prototype quantity | Purpose |
|---|---:|---|
| Lightweight chassis/body | 1 set | Frame and enclosure |
| Encoder drive motors + caster wheels | 2 + 2 | Differential drive and support |
| RGB-D camera | 1 shared | Depth perception |
| 2D LiDAR | 1 | Indoor navigation research |
| IMU + bumper switches | 1 + 4 | Motion and contact detection |
| Battery/BMS/protection | 1 set | Protected power |
| Compute/controller | 1 set | Reuse shared compute where suitable |

**Special engineering / purchase gate:** Keep the design indoors and owner-supervised. Verify total mass, wheel guarding, pinch points, emergency stop, battery protection, obstacle sensing and safe docking before any mobile prototype test. The 4–6 kg target and 10 kg maximum are design targets, not measured results.

**Shared engineering bench (tracked separately):** approximately ฿16,500–46,000 if the existing development computer is reused. This is a portfolio-level allowance for reusable compute, one RGB-D camera, bench power supply/multimeter, two microcontroller boards and reusable tools/wiring/adapters; it is not added to each project total. Allocate each shared item once, not once per product.

**Cost status:** exact manufacturer/model, manufacturing origin, supplier, stock, lead time and dated prices remain to be verified. Freight, insurance, duty, VAT, brokerage, local delivery, custom fabrication labour and certification are not priced here; calculate Thai landed cost only from dated quotations. Quantities are for one prototype; no purchase or supplier commitment is authorised. Software-first work can continue with available computing and appropriately licensed open-source tools before hardware procurement.

## Perception & Task Intelligence (PTI)

**Role in this product:** support privacy-aware indoor awareness and owner-supervised assistance within a defined home environment. PTI is the shared PUI89 perception-and-task framework; the tasks below are intended capabilities and are not a claim of validated household autonomy.

**Priority perception tasks**
- Check camera and sensor quality, visibility, freshness and availability before interpreting a scene.
- Recognise supported rooms, common objects and people within explicitly defined scope.
- Detect obstacles and changes in the robot's immediate path; estimate distance only with suitable calibrated sensing.
- Interpret mapped indoor regions and navigable areas when a tested map/localisation stack is available.
- Fuse camera observations with approved proximity, contact, battery and environmental sensors while preserving source and uncertainty.
- Report unknown or conflicting conditions, request owner assistance and enter a safe hold when perception or localisation is unreliable.

**Task flow:** OBSERVE → PERCEIVE → ASSESS → DECIDE → RESPOND → LEARN FROM EVIDENCE. Outputs are owner-facing status, alerts and bounded assistance suggestions; they do not establish medical monitoring or unrestricted home autonomy.

**First evidence gate:** recorded indoor scenes and synthetic obstacle cases, followed by supervised tests in a controlled area. Measure obstacle misses, false alarms, localisation loss, safe-stop behaviour, privacy handling and resource use.

**Not established:** reliable household autonomy, medical/fall monitoring, safe operation around children or pets, or validated physical mobility. See the [shared PTI specification](https://github.com/Pui89/PUI89-Shared-AI-Core/blob/main/docs/perception/PUI89_PERCEPTION_TASK_INTELLIGENCE_V1.0.md) (maintainer repository access required).

## Six Core Intelligence Groups — Product Allocation

PUI89 uses six shared intelligence groups across its five active products. This product allocation is a target architecture and capability map; it does not claim that every model, sensor, integration or physical function is implemented or validated.

- Vision Intelligence — image/video understanding, detection, classification, segmentation, tracking, depth and spatial cues.
- Audio Intelligence — speech recognition, sound/event perception, speaker diarisation where justified, audio-visual association, acoustic diagnostics and speech response.
- Multimodal Intelligence — context-aware fusion of vision, audio, text, video and authorised sensor/time-series data with provenance and uncertainty.
- Robotics Intelligence — robot/environment understanding, localisation, navigation, motion planning and manipulation where the product has suitable hardware.
- Action & Reaction Intelligence — task planning, bounded proposals, event response, prediction, recovery and escalation.
- Safety & Control Intelligence — independent permissions, operating limits, verification, human approval, fault handling, safe hold and emergency-stop boundaries.

### PUI89 AI HOME capability allocation

- **Vision:** Indoor people, pets, objects, obstacles, rooms, pose and depth cues.
- **Audio:** Voice commands, speech, doorbell, alarms and household sound events.
- **Multimodal:** RGB-D, audio, IMU, proximity and approved home-context fusion.
- **Robotics:** Indoor navigation, docking and owner-approved assistance tasks.
- **Action & Reaction:** Obstacle/pet/door-alarm/localisation-loss and low-battery responses.
- **Safety & Control:** Owner permissions, privacy-first processing, safe stop and manual override.

**Integration rule:** each product uses only the modules justified by its mission, data rights, hardware, compute budget and validation evidence. Model outputs remain observations or bounded proposals. Safety policy is product-specific and independent of model confidence. Unknown, stale, conflicting or out-of-scope inputs must be surfaced rather than guessed.

**Evidence status:** proposed capability allocation unless a separate implementation record, reproducible test or domain-specific validation explicitly says otherwise. Audio models, speaker diarisation, sound classifiers, VLM/VLA policies and robotics stacks require separate provenance, licence, compute, privacy and suitability review before adoption. No automatic model download or installation is authorised.

### Six-intelligence concept visual

![PUI89 AI HOME six-group AI architecture concept](docs/images/home-six-intelligence-concept.svg)

*Concept diagram only: it illustrates intended software intelligence domains, not a built product, installed model stack, integrated sensor suite or validated capability.*

## Development stage

**Current stage:** Early software foundation & requirements  
**ขั้นการพัฒนา:** พื้นฐานซอฟต์แวร์และข้อกำหนดระยะแรก

**Evidence:** Product requirements, architecture, software contracts and early adapter/test foundations are documented.

**Limitations:** No built robot, real sensor integration, certified alarm, or validated home-safety performance is established.

**Next milestone:** Complete a software-only home-safety demonstrator using mock sensor inputs and explicit failure states.


## Website QR codes

| English | ภาษาไทย |
|---|---|
| [![English QR](https://pui89.github.io/qr/home-en.png)](https://pui89.github.io/home.html) | [![Thai QR](https://pui89.github.io/qr/home-th.png)](https://pui89.github.io/home-th.html) |
| [Open English page](https://pui89.github.io/home.html) | [เปิดเว็บไซต์ภาษาไทย](https://pui89.github.io/home-th.html) |

## Hugging Face vision models — opt-in local integration

This repository now includes real Hugging Face checkpoint adapters in [`pui89_models/hf_vision.py`](pui89_models/hf_vision.py), with project-specific usage boundaries in [`docs/HUGGING_FACE_MODEL_INTEGRATION.md`](docs/HUGGING_FACE_MODEL_INTEGRATION.md).

- **OWLv2:** `google/owlv2-base-patch16-ensemble` for text-conditioned object proposals.
- **Intel DPT-Hybrid:** `Intel/dpt-hybrid-midas` for relative scene depth where appropriate; not calibrated distance or physical depth.
- **local-first default:** no packages or model weights are installed/downloaded automatically; CPU-only inference, local cache only by default, no hosted inference API or cloud GPU.
- **Evidence status:** adapter code is added; model inference and project-specific accuracy are NOT YET TESTED. Outputs remain uncertain observations for human review, never actuator commands.

## Licence — Apache-2.0 for selected source code only

The Apache License, Version 2.0 applies **only** to the two source-code files listed in [`LICENSE-SCOPE.md`](LICENSE-SCOPE.md) and marked `SPDX-License-Identifier: Apache-2.0`:

- `pui89_models/hf_vision.py`
- `tests/test_hf_vision_adapter.py`

**Not licensed under Apache-2.0:** the PUI89 name, logos, trademarks, brand identity, AI Home Assistant Robot product identity, robot appearance and industrial/product designs, CAD or mechanical drawings, concept images/artwork, website, this README, other documentation, repository configuration, and all unlisted files. Those materials remain reserved to their respective rights holders, to the extent those rights exist and are owned or controlled by them. Third-party assets and models remain under their own terms.

See [`LICENSE`](LICENSE), [`LICENSE-SCOPE.md`](LICENSE-SCOPE.md) and [`NOTICE`](NOTICE). Apache-2.0 does not grant permission to use PUI89 trademarks or imply PUI89 endorsement.




---

## Security, malware and supply-chain protection

Security policy: [SECURITY.md](SECURITY.md). Report suspected vulnerabilities privately; do not post resident data, camera footage, access details or exploit steps publicly.

Project-specific controls and review requirements:
- Treat sensor readings, camera/audio inputs, network messages, configuration files and imported logs as untrusted.
- Validate source, timestamps, ranges, file sizes and stale/conflicting readings; fail safely when evidence is unreliable.
- Never commit credentials, resident information, floor plans, private recordings or network secrets.
- Review dependencies, model files and GitHub Actions for provenance, licences and vulnerabilities before adoption.
- AI recommendations must not automatically operate locks, breakers, valves, appliances or emergency systems; retain human authority.
- Use least-privilege CI and never expose secrets to untrusted pull-request code.

A scan or passing test is evidence only for the checks actually run; it does not establish whether the repository contains malware or vulnerabilities.

## Shared PUI89 standards

Project-wide guidance is maintained centrally to avoid repeating the same framework in every repository:

- [Simple, Safe and Professional Engineering Standard](https://github.com/Pui89/Pui89.github.io/blob/main/docs/PUI89_SIMPLE_SAFE_PROFESSIONAL_STANDARD.md)
- [Project strength scorecard method](https://github.com/Pui89/Pui89.github.io/blob/main/docs/PROJECT_STRENGTH_SCORECARD.md)
- [Security policy](SECURITY.md)



## Spatial Intelligence integration

See [the project-specific spatial integration profile](docs/spatial-intelligence/README.md). Runtime sensor integration and physical validation remain pending.

<!-- PUI89_EVIDENCE_BACKED_REVIEW:START -->
## Evidence-backed project review status

**Project:** PUI89 AI HOME  
**README snapshot (13 November 2026): 0 completed evidence-backed reviews.** This snapshot is not auto-synchronised; the live [PUI89 portfolio review register](https://pui89.github.io/#evidence-backed-project-reviews) is the source of truth.

This is a review-record count, not a statement that development or testing has not occurred. Engineering work, CI runs, test results and simulation evidence may support a review, but do not automatically count as a completed review.

A review is counted only when its record includes all required fields: **completed status, review date, defined scope, reviewer role, outcome, and at least one supporting evidence reference**. Drafts, ratings, stars, page views and comments are excluded.

The portfolio-wide count is published on the [PUI89 website](https://pui89.github.io/#evidence-backed-project-reviews). Refresh this README snapshot when the shared register changes.

**สถานะการทบทวนโครงการที่มีหลักฐาน**  
**จำนวนการทบทวนที่เสร็จสมบูรณ์: 0** — ยังไม่มีบันทึกการทบทวนที่ผ่านเกณฑ์สำหรับโครงการนี้ในทะเบียนกลาง PUI89

ตัวเลขนี้เป็นจำนวนบันทึกการทบทวน ไม่ได้หมายความว่าไม่มีการพัฒนาหรือทดสอบ งานวิศวกรรม ผล CI การทดสอบ และหลักฐานจากการจำลองอาจใช้ประกอบการทบทวน แต่ไม่นับเป็นการทบทวนที่เสร็จสมบูรณ์โดยอัตโนมัติ

จะนับเมื่อมีสถานะเสร็จสมบูรณ์ วันที่ ขอบเขต บทบาทผู้ทบทวน ผลการทบทวน และหลักฐานอ้างอิงอย่างน้อยหนึ่งรายการครบถ้วนเท่านั้น รายการร่าง คะแนน ดาว ยอดเข้าชม และความคิดเห็นจะไม่นับ
<!-- PUI89_EVIDENCE_BACKED_REVIEW:END -->

## AI Engineering Intelligence & Home-Robot Design

This project adopts PUI89 Engineering Intelligence to connect indoor perception, task planning, mechanical packaging, energy use, reliability and human-centred safety. The AI layer proposes and explains tasks; independent hardware safeguards and human authority remain essential.

**Product-specific design priorities**
- **Indoor mobility:** study footprint, turning radius, wheelbase, threshold crossing, floor transitions, carpet interaction, slope limits and low-speed stability.
- **Human-safe structure:** rounded external geometry, pinch/entrapment avoidance, compliant contact surfaces, guarded moving parts and accessible emergency stop.
- **Payload and manipulation:** target a 4–6 kg complete robot mass and keep the design within the 10 kg maximum, including battery and installed hardware; assess payload, centre of mass, tip-over margin, braking distance, retention and safe handling separately.
- **Home-environment awareness:** detect people, pets, furniture, stairs, cables, spills and temporary obstacles with uncertainty-aware stop/slow/ask behaviour.
- **Power and thermal design:** assess battery protection, charging safety, runtime estimation, thermal monitoring, serviceability and graceful low-power shutdown.
- **Privacy by design:** local-first processing where feasible, clear camera/microphone states, data minimisation and user-controlled retention.
- **Environmental boundary:** design for indoor dust, spills and cleaning exposure; do not imply flood immersion or outdoor weather capability.

**AI engineering methods to evaluate:** visual/depth perception, semantic mapping, obstacle tracking, human/pet-aware scene understanding, task planning, voice/interface intelligence, anomaly detection, energy scheduling and indoor digital-twin simulation.

**Evidence gates:** accessible indoor dataset and task definitions → simulation and safety scenarios → stationary perception tests → supervised low-speed mobility tests → payload/stability and electrical safety review → controlled home pilot. Physical autonomy, manipulation and safety remain unvalidated until independently tested.


## Preliminary hardware sourcing

**Current research:** [Preliminary component sourcing and Thailand cost review](docs/PRELIMINARY_COMPONENT_SOURCING_AND_THAILAND_COSTS.md). Public price snapshots are estimates; origin and engineering compatibility remain subject to verification.

## Global-by-Design Product Requirement

**Strategic target:** every PUI89 product is designed for potential international use and lawful purchase, not only for the Thai market. This is a development and market-readiness target; it does **not** mean the product is currently manufactured, orderable, shipped worldwide, certified, or approved in every country.

### Requirements for global usability and purchasing
- **International usability:** design clear workflows, accessible interfaces, metric and local-unit support where relevant, time-zone/date/number formatting, and language-ready UI/documentation. English is the initial shared documentation language; additional languages are added according to user and market evidence.
- **Regional configuration:** make country, region, voltage/frequency, radio bands, network connectivity, environmental conditions, plugs/connectors, and local operating constraints explicit where applicable. Never assume one configuration fits every market.
- **Compliance before sale:** identify destination-country laws, product classification, safety, EMC/radio, electrical, battery transport, privacy, cybersecurity, accessibility, import/export, labelling and sector-specific requirements. Use qualified local review and accredited testing where required. Standards references are design inputs, not certification claims.
- **Purchasing transparency:** future buyer information must state exact model/configuration, included items, exclusions, intended use, limitations, warranty, maintenance, support, software/data terms, taxes, shipping, import duties, delivery region and return process. Publish a price only when supported by a dated quote or approved live price source.
- **Global supply and service:** qualify suppliers in multiple regions where practical; document manufacturer and country of manufacture, authorised distributors, spare parts, repair routes, lead times, end-of-life notices and regional support. Do not imply worldwide shipping or service until confirmed.
- **Open-source and commercial rights:** separate open-source software from hardware, model weights, datasets, trademarks and third-party components. Verify each licence and commercial-use right individually.
- **Privacy and security:** minimise collected data, document retention and data location, provide secure update and vulnerability-handling processes, and review applicable privacy laws before deployment.
- **Human safety and local operating limits:** preserve product-specific human oversight and safety boundaries. AI advisory software must not be described as autonomous physical control unless separately engineered, tested and legally approved.

### Release gates
1. **Global design-ready:** requirements, user groups, languages, regions and operating environments documented.
2. **Market research verified:** target-market demand, alternatives, price evidence and channel assumptions documented.
3. **Compliance mapped:** destination-market obligations identified; gaps and required tests recorded.
4. **Prototype validated:** reproducible technical, usability, reliability and safety evidence exists for the stated conditions.
5. **Commercially orderable:** exact configuration, verified price, production capacity, warranty, logistics, returns and support are confirmed.
6. **Region released:** all required local approvals, labels, documentation, import arrangements and service readiness are complete for that region.

**Current status:** global readiness is a portfolio-wide design target. Each product must report its actual gate and evidence separately. No product is to be described as globally available or purchasable until the relevant commercial and regional release gates are met.

**Shared standard:** [PUI89 Global Product Readiness Standard v1.0](https://github.com/Pui89/PUI89-Shared-AI-Core/blob/main/docs/product/PUI89_GLOBAL_PRODUCT_READINESS_STANDARD_V1.0.md).

---

## Preliminary Prototype Cost Estimate (15 November 2026)

**Indicative one-unit engineering prototype planning range: ฿120,000–฿350,000 (THB).**

**Included at a planning level:** A four-wheel indoor mobile base, RGB/depth sensing, LiDAR or equivalent navigation sensors, edge computer, battery and integration.

**Estimate status:** preliminary internal planning estimate only; not a supplier quotation, purchase commitment, verified bill of materials, fixed project budget or claim that a prototype exists. The range depends on final requirements, component selection, non-Chinese-origin supplier availability, compatibility, import/shipping costs and test scope. Obtain current written quotations and verify country of manufacture/origin, exact model/part number, specifications, warranty and lead time before any procurement.

**Generally excluded:** engineering labour, research salaries, facilities, taxes/VAT, import duties, shipping unless stated in a supplier quotation, certification/regulatory approvals, production tooling, mass production, long-term maintenance and contingency. Project-specific exclusions: any major custom manufacturing or certification not specified in the prototype scope.

**Lower-cost development path:** continue software-first development, open-source tools and simulation before purchasing physical hardware. Shared AI Core software and reusable development equipment may reduce duplicated costs; savings are not yet quantified. No purchase or installation is authorised by this estimate.


### Prototype hardware, materials and component budget breakdown

**Planning scope:** one engineering prototype; total planning range remains **฿120,000–฿350,000 THB**. The following subsystem allowances are preliminary engineering estimates, not supplier quotes. Individual ranges are not a promise of purchase price and must be reconciled against exact selected parts and written quotations before procurement.

| Subsystem / component type | Qty per prototype | Material / specification and function | Indicative allowance (THB) |
|---|---:|---|---:|
| Four-wheel chassis + enclosure | 1 set | Lightweight metal/aluminium frame, polymer covers, guarded wheel wells and service access | ฿20,000–฿55,000 |
| Drive motors + encoders | 2 drive + 2 caster wheels | Differential drive motors with encoders, caster set, brakes/holding strategy as required | ฿15,000–฿40,000 |
| RGB-D + 2D LiDAR + IMU | 1 set | Indoor depth camera, 2D navigation LiDAR, IMU and bumper sensors | ฿20,000–฿60,000 |
| Edge computer + MCU | 1 set | CPU-first edge computer, memory/storage and MCU for deterministic I/O | ฿20,000–฿60,000 |
| Battery + BMS + charging | 1 set | Protected battery, BMS, charger interface, fuse and power distribution | ฿10,000–฿30,000 |
| Safety / docking / user interface | 1 set | Emergency stop, bumpers, status display/audio, docking contacts and protected enclosure | ฿10,000–฿35,000 |
| Harness, connectors + fabrication | 1 lot | Wiring, connectors, brackets, fasteners, assembly and cable protection | ฿5,000–฿20,000 |
| Integration + controlled validation | 1 lot | Navigation tuning, payload/weight checks, docking, braking and supervised indoor tests | ฿20,000–฿50,000 |

**Material families:** aluminium alloy or stainless-steel structural members where suitable; engineering polymer covers; corrosion-resistant fasteners; rated cables/connectors; protective enclosures; and product-specific seals, guards or vibration isolation. Exact alloy/grade, IP rating, load rating and country of manufacture remain unselected until engineering calculations and supplier evidence are available.

**Shared hardware accounting:** Shared AI Core software is not a product BOM. Reusable development computers, cameras or bench instruments must be listed as shared assets and allocated once; do not duplicate their full purchase cost across all five active products. Product-specific mounts, wiring, protection and integration remain in each product allowance.

**Sourcing controls:** prefer non-Chinese-origin candidates only when the exact manufacturing origin is evidenced. Record legal manufacturer, brand, exact model/part number, manufacturing country, evidence URL/document, authorised supplier, dated price/currency, stock, MOQ, lead time, warranty and landed-cost assumptions. Brand headquarters or seller location is not proof of manufacturing origin. Unknown origin = **UNVERIFIED**.

**Prototype boundary:** the allowance is for a controlled engineering prototype, not a certified commercial product or production-ready system. It excludes labour, research salaries, facilities, VAT/tax, import duties, freight/insurance unless explicitly quoted, certification, production tooling, mass production, maintenance and contingency. No purchase, download, installation or supplier commitment is authorised by this documentation.

## Shared Interaction Intelligence — AI HOME

AI HOME uses the portfolio-wide interaction architecture defined in [PUI89 Shared AI Core](https://github.com/Pui89/PUI89-Shared-AI-Core). Its proposed indoor interaction profile includes:

- Thai/English speech input and spoken responses, subject to language-specific evaluation.
- Voice activity detection and an optional, locally processed wake phrase.
- Resident dialogue for everyday assistance, home-condition explanations and emergency-status communication.
- Environmental sound-event awareness for selected alarms and unusual sounds; sound classification is advisory and cannot replace certified alarms.
- Optional visual question answering for describing visible household conditions, always grounded in current sensor evidence and uncertainty.

**Privacy and safety:** no default continuous audio recording; use clear microphone controls, local processing where feasible, retention limits and resident consent. A spoken request becomes an ActionProposal and must pass the independent safety gate. Voice or model output cannot independently unlock doors, disable alarms, operate appliances or make emergency decisions.

**Recommended model candidates for AI HOME (not approved or integrated):**

| Model/tool | Role in AI HOME | Status |
|---|---|---|
| [openai/whisper-small](https://huggingface.co/openai/whisper-small) | Thai/English speech-to-text candidate; evaluate noisy-room accuracy and CPU/RAM | PENDING_REVIEW |
| [microsoft/Phi-4-mini-instruct](https://huggingface.co/microsoft/Phi-4-mini-instruct) | Optional dialogue and instruction clarification; 3.8B parameters, likely a higher-resource option | PENDING_REVIEW |
| [hexgrad/Kokoro-82M](https://huggingface.co/hexgrad/Kokoro-82M) | English spoken responses; this candidate does not establish Thai TTS support | PENDING_REVIEW |
| [qualcomm/YamNet](https://huggingface.co/qualcomm/YamNet) | Selected environmental sound-event classification, advisory only | PENDING_REVIEW |
| [Silero VAD](https://github.com/snakers4/silero-vad) | Voice activity / speech-segment detection | PENDING_REVIEW |
| [HuggingFaceTB/SmolVLM2-500M-Video-Instruct](https://huggingface.co/HuggingFaceTB/SmolVLM2-500M-Video-Instruct) | Optional bounded descriptions of current camera observations; never a home-security decision-maker | PENDING_REVIEW |

Do not add openWakeWord's included pretrained weights at this stage: their CC BY-NC-SA 4.0 terms require separate review. Thai speech generation remains an open candidate-research task.

**Maturity:** proposed product configuration only. No interaction model is approved, downloaded, installed, integrated or validated for AI HOME. See the Shared AI Core interaction specification and model registry for candidate status.

## World-Class Engineering Standard v1.0

This product follows the proposed [PUI89 World-Class Engineering Standard v1.0](https://github.com/Pui89/Pui89.github.io/blob/main/docs/PUI89_WORLD_CLASS_ENGINEERING_STANDARD_V1.0.md), alongside the [PUI89 Simple, Safe & Professional Engineering Standard](https://github.com/Pui89/Pui89.github.io/blob/main/docs/PUI89_SIMPLE_SAFE_PROFESSIONAL_STANDARD.md). The shared standard defines requirements traceability, Shared AI Core contracts, PTI evaluation, simulation, safety, hardware provenance, cost engineering, verification and release gates. Product capabilities remain subject to their stated evidence and validation boundaries; this reference does not imply that a gate has been passed.


## PUI89 Technical Visual — AI workflow

![AI HOME indoor assistant workflow showing room observation, scene understanding, task assessment and resident confirmation.](https://pui89.github.io/assets/images/technical/pui89-home-ai-workflow.svg)

*Proposed indoor-assistant workflow. AI does not replace certified smoke, fire, carbon-monoxide or electrical safety devices.*

This diagram follows the [PUI89 Technical Visual Standard v1.0](https://github.com/Pui89/PUI89-Shared-AI-Core/blob/main/docs/PUI89_TECHNICAL_VISUAL_STANDARD_V1.0.md). It explains the proposed product-specific AI workflow and does not imply unverified implementation or physical capability.


## Everyday Intelligence, Simple Operation & On-Device Alerts

**Design principle:** AI for Everyone. Easy to Use. Safe to Trust. Ready for the Real World.

PUI89 AI HOME follows the PUI89 shared design direction: make everyday life easier through intelligence, not make people learn complicated technology.

- **Simple physical operation:** clear buttons and a safe, bounded start workflow. Basic local use should not require an app, smartphone pairing or internet where technically feasible. Voice is optional.
- **Multi-Perception Intelligence (MPI):** select mission-appropriate vision, audio, touch/contact, spatial, motion, thermal and environmental sensing. Chemical sensing or material analysis is only for specific validated instruments; these are not universal human-equivalent senses.
- **On-device text alerts:** a readable physical display is a mandatory design requirement. Show plain-language Information, Warning and Emergency messages, what happened, uncertainty and the next safe step. Keep local alert history. Optional mobile notifications supplement, never replace, device alerts.
- **Accessibility:** large readable text, clear controls, high contrast, optional audio, plain language and adjustable preferences.
- **Safety and reliability:** preserve human authority, independent emergency/protective stops, safe hold, fault reporting, uncertainty/abstention and controlled recovery. No silent restart into hazardous action.
- **Offline-first essentials:** local functions and alerts should continue without internet where technically possible and supported by the final hardware.

- **Animal awareness (where validated):** observe relevant pets and wildlife, maintain distance, avoid collisions, show uncertainty and alert a human. Never chase, touch, capture or disturb animals; species or venom identification is not claimed without dedicated validation.

**Shared specification:** [PUI89 Everyday Intelligence & Multi-Perception Standard v1.0](https://github.com/Pui89/PUI89-Shared-AI-Core/blob/main/docs/interaction/PUI89_EVERYDAY_INTELLIGENCE_MPI_STANDARD_V1.0.md). These are design requirements, not claims that displays, sensors, offline operation, animal recognition or physical functions are already implemented or validated.


## Local Access, Controls & On-Device Information

**No single point of access. No mandatory smartphone. No remote-only operation.**

The product must remain usable for its essential intended functions if a remote is lost, a phone is unavailable, an app is not installed, or internet/cloud connectivity is lost. The primary interface must fit the product; it does not have to be a button on the robot.

- Provide a clear **primary local control** integrated into the robot, operator station or installation, as appropriate.
- Provide an **independent fallback** that does not rely on the same remote, phone, app, wireless link or cloud service.
- Put essential status, instructions and warnings on a display or indicators physically associated with the product or its normal operator station.
- Remotes and mobile apps are optional convenience/secondary interfaces, never the only way to operate, receive critical alerts or safely stop the system.
- If control or communication is lost, enter a defined safe state and provide a documented local recovery path. Never bypass safety interlocks.
- Show concise plain-language information: Ready/Not ready, current task, what was detected and confidence, warning and next action, power/health, human-confirmation requests, and completion/fault history.
- Use Thai/English where implemented, large readable text, clear symbols and optional audio. Do not rely on sound or colour alone.

**Product-specific interface direction**
- Primary: on-robot physical controls and accessible local interaction. Fallback: local physical stop/control independent of phone or remote. Direct information: built-in display, lights and audio.
- Example: “Possible animal detected near the doorway. Please check from a safe distance. Identification not confirmed.”

These are design requirements and message examples, not claims that the display, controls, sensors or detection capability are already installed or validated.

**Shared standard:** [PUI89 Everyday Intelligence & Multi-Perception Standard v1.0](https://github.com/Pui89/PUI89-Shared-AI-Core/blob/main/docs/interaction/PUI89_EVERYDAY_INTELLIGENCE_MPI_STANDARD_V1.0.md).


## No App Required — End-to-End User Experience

**Customer-facing requirement:** AI HOME must be usable from initial setup through everyday operation, monitoring, configuration, safe stopping and recovery without requiring the customer to download or install an application on a smartphone, tablet or computer. Essential functions must be available directly through the product or its appropriate local operator station.

- No mandatory smartphone application, application download, account registration or phone pairing for essential local operation.
- Essential local functions should work without internet access wherever technically feasible.
- Built-in controls and the appropriate local interface are primary. A remote or mobile app may be an optional convenience, never the sole means of control, critical alert access or recovery.
- Provide an independent local fallback, a safe state when control/communication is lost, and documented local recovery.
- Present operating state, warnings, recommended user actions and event history directly on the product or its normal operator station.
- Product-appropriate interface: onboard controls and local interaction.

**Engineering distinction:** Developers and authorized service personnel may use engineering tools for development, diagnostics and maintenance. These tools must not become prerequisites for ordinary customers.

**Evidence boundary:** This is a design requirement, not evidence that the controls, displays, offline behavior or hardware have been implemented, tested or certified.

### ไม่ต้องใช้แอป — ประสบการณ์ใช้งานตั้งแต่ต้นจนจบ

ลูกค้าต้องสามารถตั้งค่า ใช้งาน ตรวจสอบ ปรับการตั้งค่า หยุดอย่างปลอดภัย และกู้คืน AI HOME ได้โดยไม่ต้องดาวน์โหลดหรือติดตั้งแอปบนสมาร์ตโฟน แท็บเล็ต หรือคอมพิวเตอร์ ฟังก์ชันที่จำเป็นต้องเข้าถึงได้โดยตรงจากตัวผลิตภัณฑ์หรือสถานีควบคุมในพื้นที่ที่เหมาะสม

- ไม่บังคับใช้แอปมือถือ ดาวน์โหลดแอป ลงทะเบียนบัญชี หรือจับคู่โทรศัพท์สำหรับการใช้งานพื้นฐาน
- ฟังก์ชันพื้นฐานภายในเครื่องควรทำงานได้โดยไม่พึ่งอินเทอร์เน็ตเมื่อเป็นไปได้ทางเทคนิค
- ระบบควบคุมที่ติดตั้งมากับผลิตภัณฑ์เป็นช่องทางหลัก รีโมตหรือแอปเป็นเพียงทางเลือกเสริม ไม่ใช่ช่องทางเดียวสำหรับควบคุม รับการแจ้งเตือนสำคัญ หรือกู้คืนระบบ
- ต้องมีช่องทางสำรองในพื้นที่ สถานะปลอดภัยเมื่อการควบคุมหรือการสื่อสารขัดข้อง และขั้นตอนกู้คืนที่ชัดเจน
- แสดงสถานะ คำเตือน การดำเนินการที่แนะนำ และประวัติเหตุการณ์บนผลิตภัณฑ์หรือสถานีปฏิบัติงาน

**ข้อแตกต่างด้านวิศวกรรม:** ทีมพัฒนาและเจ้าหน้าที่บริการที่ได้รับอนุญาตยังใช้เครื่องมือทางวิศวกรรมได้ แต่ลูกค้าทั่วไปไม่จำเป็นต้องใช้เครื่องมือเหล่านั้น

**ขอบเขตหลักฐาน:** เป็นข้อกำหนดด้านการออกแบบ ไม่ใช่หลักฐานว่าระบบควบคุม หน้าจอ การทำงานออฟไลน์ หรือฮาร์ดแวร์ได้รับการติดตั้ง ทดสอบ หรือรับรองแล้ว.


## On-Device Warning & Alert Experience

**Design requirement:** essential warnings and system status must be shown directly on the product's integrated display or appropriate local operator station. No smartphone app, account, pairing, internet connection or remote service may be required for critical alerts, safe stopping or essential recovery.

**Severity:** use four levels — **Information, Advisory, Warning and Emergency**. Each alert should state what happened, affected area/subsystem, time and source, confidence/uncertainty, recommended safe action, and whether human acknowledgement is needed. Missing, stale or conflicting evidence must not be presented as confirmed or safe.

**home warning scope:** Possible water leaks or moisture changes; smoke, heat or unusual environmental signals only when supported by suitable sensors; configured activity or door/window events; sensor obstruction, connectivity, power and system faults.

**Product safety boundary:** AI HOME is not a certified fire, medical, intrusion or life-safety alarm. Never delay evacuation or emergency services while waiting for an AI message; certified independent alarms remain primary.

**Local resilience:** keep active alerts and timestamped history locally, including acknowledgement and cleared state. Support Thai and English where the interface supports both. Essential alerts should continue during internet/cloud loss where technically feasible; optional mobile notifications only mirror local alerts. Report sensor obstruction, stale data, communication loss and internal faults. Define a safe response; never silently continue or automatically restart hazardous operation. Provide local acknowledge, inspect, pause/stop and documented recovery paths. Never advise bypassing an interlock or protective stop.

### ภาษาไทย — การแจ้งเตือนบนตัวผลิตภัณฑ์

ต้องแสดงคำเตือนและสถานะสำคัญผ่านหน้าจอที่ติดตั้งกับผลิตภัณฑ์หรือสถานีควบคุมในพื้นที่ที่เหมาะสม ห้ามบังคับให้ใช้แอป บัญชีผู้ใช้ การจับคู่โทรศัพท์ อินเทอร์เน็ต หรือบริการระยะไกล เพื่อรับคำเตือนสำคัญ หยุดระบบอย่างปลอดภัย หรือกู้คืนการใช้งานพื้นฐาน

กำหนดระดับความรุนแรง 4 ระดับ ได้แก่ **ข้อมูล (Information), คำแนะนำ (Advisory), คำเตือน (Warning) และฉุกเฉิน (Emergency)** แต่ละข้อความควรระบุเหตุการณ์ ระบบที่เกี่ยวข้อง เวลาและแหล่งข้อมูล ความเชื่อมั่น/ความไม่แน่นอน การดำเนินการที่ปลอดภัย และการยืนยันจากมนุษย์เมื่อจำเป็น ห้ามแสดงข้อมูลที่ขาดหาย ล้าสมัย หรือขัดแย้งกันว่าเป็นข้อเท็จจริงหรือปลอดภัย

**ขอบเขตคำเตือนเฉพาะผลิตภัณฑ์:** ความเป็นไปได้ของน้ำรั่วหรือความชื้นเปลี่ยนแปลง ควัน ความร้อน หรือสัญญาณสภาพแวดล้อมผิดปกติเมื่อมีเซนเซอร์รองรับ เหตุการณ์ประตู/หน้าต่าง เซนเซอร์ถูกบัง และความขัดข้อง

**ขอบเขตความปลอดภัย:** AI HOME ไม่ใช่สัญญาณเตือนไฟไหม้ การแพทย์ การบุกรุก หรือความปลอดภัยต่อชีวิตที่ผ่านการรับรอง ห้ามชะลอการอพยพหรือการติดต่อหน่วยฉุกเฉินเพื่อรอ AI โดยสัญญาณเตือนมาตรฐานที่เป็นอิสระยังคงเป็นระบบหลัก

เก็บคำเตือนที่ยังทำงานและประวัติเหตุการณ์พร้อมเวลาไว้ในระบบภายใน รองรับภาษาไทยและอังกฤษตามความสามารถของส่วนติดต่อ คำเตือนสำคัญควรทำงานได้เมื่ออินเทอร์เน็ตหรือคลาวด์ขัดข้องเท่าที่เทคโนโลยีรองรับ การแจ้งเตือนผ่านมือถือเป็นเพียงช่องทางเสริม ต้องรายงานเซนเซอร์ถูกบัง ข้อมูลล้าสมัย การสื่อสารขาดหาย และความขัดข้อง พร้อมกำหนดการตอบสนองที่ปลอดภัยและห้ามเริ่มการทำงานเสี่ยงต่อโดยอัตโนมัติ ผู้ใช้ต้องรับทราบ ตรวจสอบ หยุดหรือพักระบบ และกู้คืนจากส่วนควบคุมในพื้นที่ได้ ห้ามแนะนำให้ข้ามระบบป้องกัน

**Evidence status:** design requirement only; no display, alert hardware, offline behaviour or safety performance is claimed as implemented or validated. Conformance remains **Unknown / Not Tested** until traceable evidence exists.


## Incident Evidence, Image Recall & User-Requested Review

When an abnormal condition is detected, create a traceable incident record locally. Where a suitable camera or image sensor is actually available, save relevant captured image(s) on protected product storage. Never imply an image exists if none was captured; link original evidence to its incident.

Each record should include, where available: unique incident ID; local date/time and time zone; product/subsystem and location or zone; severity; event title and plain-language summary; full alert text and spoken message; source sensor; confidence/uncertainty and data-quality state; captured image(s); and acknowledgement, review and resolution history. Clearly mark missing images, unavailable sensors, uncertain timestamps and incomplete records.

**User-controlled history:** provide a local **READ / VIEW HISTORY** control on the product display or appropriate console. Browse year → month → day; open summaries; press to read full alerts; view saved images; replay spoken alerts where supported; and navigate earlier/later incidents. Show event date/time and incident ID beside every image. Filters by severity, subsystem and unresolved/resolved state are desirable.

**Local preservation:** history must be reviewable without a phone, app, cloud or internet. Warn when storage is nearing capacity. Never silently overwrite or automatically delete important incident evidence. Define a visible retention/capacity policy and user-controlled export/recovery before implementation. Protect records against accidental alteration and restrict access appropriately; do not claim tamper-proof storage unless verified.

**Product-specific evidence scope:** Configured home-environment anomalies and supported sensor events, such as moisture/leak signals, unusual heat/smoke indications where suitable sensors exist, or device faults. Define privacy zones and event-triggered capture; this is not a certified life-safety alarm.

**Evidence status:** design requirement only. Image capture, local storage, date-based search, voice replay, preservation, privacy controls and recovery remain **Unknown / Not Tested** until verified on the actual product.

### ภาษาไทย — หลักฐานเหตุการณ์และภาพย้อนหลัง

เมื่อระบบตรวจพบความผิดปกติ ให้สร้างบันทึกเหตุการณ์ไว้ภายในผลิตภัณฑ์ หากมีกล้องหรือเซนเซอร์ภาพที่เหมาะสมและใช้งานได้จริง ให้บันทึกภาพที่เกี่ยวข้องไว้ในพื้นที่จัดเก็บภายใน ห้ามกล่าวอ้างว่ามีภาพหลักฐานหากไม่มีการบันทึกจริง และต้องเชื่อมโยงภาพต้นฉบับกับเหตุการณ์นั้น

ข้อมูลควรมีเท่าที่ระบบบันทึกได้: รหัสเหตุการณ์; วันที่และเวลาพร้อมเขตเวลา; ผลิตภัณฑ์/ระบบย่อยและตำแหน่ง; ระดับความรุนแรง; หัวข้อและสรุปที่เข้าใจง่าย; ข้อความแจ้งเตือนฉบับเต็มและข้อความเสียง; เซนเซอร์ต้นทาง; ความไม่แน่นอนและคุณภาพข้อมูล; ภาพที่บันทึก; ประวัติการรับทราบ ตรวจสอบ และแก้ไข หากไม่มีภาพ เซนเซอร์ไม่พร้อม เวลาไม่แน่นอน หรือข้อมูลไม่ครบ ต้องแสดงให้ชัดเจน

**ผู้ใช้เรียกดูเองได้:** มีคำสั่ง **READ / VIEW HISTORY** บนหน้าจอผลิตภัณฑ์หรือคอนโซลในพื้นที่ เลือกดู ปี → เดือน → วัน เปิดสรุป กดอ่านข้อความฉบับเต็ม ดูภาพ เล่นเสียงแจ้งเตือนซ้ำเมื่อรองรับ และเลื่อนไปยังเหตุการณ์ก่อนหน้าหรือถัดไป ทุกภาพต้องแสดงวันที่ เวลา และรหัสเหตุการณ์ ควรกรองตามระดับความรุนแรง ระบบย่อย และสถานะเหตุการณ์ได้

**การเก็บรักษาภายใน:** ต้องเรียกดูประวัติได้โดยไม่ใช้โทรศัพท์ แอป คลาวด์ หรืออินเทอร์เน็ต แจ้งเตือนเมื่อพื้นที่ใกล้เต็ม ห้ามเขียนทับหรือลบหลักฐานสำคัญโดยอัตโนมัติ ต้องกำหนดนโยบายพื้นที่/ระยะเวลาเก็บรักษาที่ผู้ใช้มองเห็นได้ และการส่งออก/กู้คืนที่ผู้ใช้ควบคุมได้ ป้องกันการแก้ไขโดยไม่ตั้งใจและจำกัดสิทธิ์อย่างเหมาะสม ห้ามกล่าวอ้างว่าป้องกันการแก้ไขได้สมบูรณ์หากยังไม่ผ่านการตรวจสอบ

**ขอบเขตหลักฐานเฉพาะผลิตภัณฑ์:** Configured home-environment anomalies and supported sensor events, such as moisture/leak signals, unusual heat/smoke indications where suitable sensors exist, or device faults. Define privacy zones and event-triggered capture; this is not a certified life-safety alarm.

**สถานะหลักฐาน:** ข้อกำหนดการออกแบบเท่านั้น การบันทึกภาพ การจัดเก็บ การค้นหาตามวัน/เดือน การเล่นเสียงย้อนหลัง การรักษาหลักฐาน ความเป็นส่วนตัว และการกู้คืนยังเป็น **Unknown / Not Tested** จนกว่าจะพัฒนาและทดสอบกับผลิตภัณฑ์จริง

---

## Easy to Build. Easy to Repair. Built to Grow.

PUI89's engineering principle for this product is to start with the simplest useful configuration, make modules understandable and serviceable, and allow verified capabilities to grow without redesigning the entire system.

- **Easy to Build:** prefer simple, documented and available components; separate essential functions from optional upgrades.
- **Easy to Repair:** use accessible replaceable modules, labelled connections, diagnostics and documented service/recovery procedures.
- **Built to Grow:** use versioned interfaces and adapters so compatible sensors, compute and software modules can be added without breaking verified functions.
- **Graceful degradation:** identify missing, stale or failed modules, explain the lost capability and enter the product-specific safe state when a critical function is affected.
- **Product-specific engineering:** reuse shared software and proven interfaces where appropriate, but do not force identical hardware, mechanics, power or safety designs across different products.

**Shared design standard:** [PUI89 Build, Repair & Grow Design Principle v1.0](https://github.com/Pui89/Pui89.github.io/blob/main/docs/PUI89_BUILD_REPAIR_GROW_DESIGN_PRINCIPLE_V1.0.md). This is a design requirement, not a claim that modular hardware, repair procedures or product capabilities have already been implemented or validated.

### ภาษาไทย

**สร้างง่าย ซ่อมง่าย และต่อยอดได้** — เริ่มจากระบบที่เล็กที่สุดซึ่งพิสูจน์ประโยชน์ได้จริง ใช้โมดูลที่เข้าใจและเปลี่ยนได้ง่าย มีจุดเชื่อมต่อและขั้นตอนซ่อมบำรุงชัดเจน และเพิ่มความสามารถโดยไม่ต้องออกแบบระบบทั้งหมดใหม่ ต้องแจ้งเมื่ออุปกรณ์ขาดหายหรือขัดข้อง และเข้าสู่สถานะปลอดภัยเฉพาะผลิตภัณฑ์เมื่อกระทบฟังก์ชันสำคัญ สามารถใช้ซอฟต์แวร์หรือส่วนเชื่อมต่อร่วมกันได้เมื่อผ่านการตรวจสอบ แต่ไม่บังคับให้ทุกผลิตภัณฑ์ใช้ฮาร์ดแวร์ กลไก พลังงาน หรือระบบความปลอดภัยแบบเดียวกัน

**มาตรฐานกลาง:** [PUI89 Build, Repair & Grow Design Principle v1.0](https://github.com/Pui89/Pui89.github.io/blob/main/docs/PUI89_BUILD_REPAIR_GROW_DESIGN_PRINCIPLE_V1.0.md). เป็นข้อกำหนดการออกแบบ ไม่ใช่การยืนยันว่าฮาร์ดแวร์แบบโมดูล ขั้นตอนซ่อม หรือความสามารถของผลิตภัณฑ์ได้พัฒนาและตรวจสอบแล้ว


## AI HOME Household Network — multi-floor product standard

**Status: PROPOSED PRODUCT STANDARD / NOT IMPLEMENTED OR VALIDATED.**

- **One floor = one AI HOME robot + one dedicated charging dock.**
- **Three floors = three AI HOME robots + three dedicated charging docks.**
- Each robot is assigned to its designated floor/zone. The units coordinate as one logical **AI HOME Household Network**.

Each unit performs its own authorised local sensing, event assessment, on-device status, alerts and event history. The proposed Household Network coordinates device identity, floor assignment, battery/dock/health status, timestamped event summaries, severity, evidence references, uncertainty, acknowledgement, cross-floor event correlation and household-level status.

**Local operation and privacy**
- Essential local functions, alerts, status and recovery must not require a smartphone, app, cloud account or internet.
- Exchange minimum necessary event metadata by default. Raw audio/video is not shared between robots by default; any sharing requires explicit owner authorisation and privacy controls.
- If the network is unavailable, each unit continues only supported local functions and marks household-wide coordination unavailable. Offline floors must never appear monitored or safe.
- Robots are not assumed to climb stairs, use lifts or transfer between floors. Each unit remains assigned to its floor unless a separately designed and validated transfer method is introduced.
- Each unit has one dedicated charging dock. Dock compatibility, alignment, battery protection, electrical safety, clearance and recovery require separate verification.
- AI HOME is an additional awareness layer, not a replacement for certified smoke, fire, carbon-monoxide, gas or electrical protection. Consequential alerts require human verification.

**Package planning**

| Household configuration | AI HOME robots | Charging docks |
|---|---:|---:|
| One floor | 1 | 1 |
| Two floors | 2 | 2 |
| Three floors | 3 | 3 |
| N floors | N | N |

This is a quantity-planning rule, not a final retail price, installation quote, SKU or coverage guarantee. Final packages must account for floor layout, sensing needs, network coverage, dock placement, installation and support.

**Verification gates**

Before claiming a working network, verify device registration and floor assignment; local-network discovery and authentication; clock consistency; event delivery and acknowledgement; duplicate handling; stale/offline status; network partition and recovery; privacy boundaries; alert history; and safe charging/docking. Test one-, two- and three-unit configurations with repeatable synthetic tests, then controlled bench and supervised household trials.

**No multi-robot coordination, cross-floor coverage, charging reliability or household safety performance is claimed as implemented or tested by this specification.**

## มาตรฐาน AI HOME Household Network — ระบบบ้านหลายชั้น

**สถานะ: ข้อกำหนดผลิตภัณฑ์ที่เสนอ / ยังไม่ได้ติดตั้งหรือทดสอบยืนยัน**

- **1 ชั้น = AI HOME 1 ตัว + แท่นชาร์จเฉพาะ 1 จุด**
- **บ้าน 3 ชั้น = AI HOME 3 ตัว + แท่นชาร์จเฉพาะ 3 จุด**
- หุ่นยนต์แต่ละตัวรับผิดชอบชั้นและพื้นที่ที่กำหนด และประสานงานเป็นระบบเดียวชื่อ **AI HOME Household Network**

AI HOME แต่ละตัวทำหน้าที่รับข้อมูลจากเซนเซอร์ที่เจ้าของอนุญาต วิเคราะห์เหตุการณ์ แสดงสถานะ แจ้งเตือน และเก็บประวัติภายในเครื่อง ส่วนเครือข่ายส่วนกลางมีแนวทางประสานรหัสอุปกรณ์ ชั้นที่รับผิดชอบ สถานะแบตเตอรี่/แท่นชาร์จ/สุขภาพอุปกรณ์ สรุปเหตุการณ์พร้อมเวลา ระดับความรุนแรง หลักฐาน ความไม่แน่นอน การรับทราบ การเชื่อมโยงเหตุการณ์ข้ามชั้น และสถานะภาพรวมของบ้าน

**การทำงานภายในเครื่องและความเป็นส่วนตัว**
- การทำงานพื้นฐาน คำเตือน สถานะ และการกู้คืนต้องไม่บังคับใช้โทรศัพท์ แอป บัญชีคลาวด์ หรืออินเทอร์เน็ต
- ค่าเริ่มต้นให้แลกเปลี่ยนเฉพาะข้อมูลสรุปเหตุการณ์ที่จำเป็น ไม่ส่งภาพหรือเสียงดิบระหว่างหุ่นยนต์โดยอัตโนมัติ การแบ่งปันสื่อต้องได้รับอนุญาตจากเจ้าของและมีการควบคุมความเป็นส่วนตัว
- เมื่อเครือข่ายขัดข้อง แต่ละตัวทำงานได้เฉพาะความสามารถภายในเครื่องที่รองรับ และต้องแจ้งว่าการประสานงานทั้งบ้านไม่พร้อมใช้งาน ห้ามแสดงชั้นที่ออฟไลน์ว่าได้รับการดูแลหรือปลอดภัย
- ไม่ถือว่าหุ่นยนต์ขึ้นลงบันได ใช้ลิฟต์ หรือย้ายชั้นได้ หุ่นยนต์แต่ละตัวประจำชั้นที่กำหนด เว้นแต่จะออกแบบและทดสอบวิธีเคลื่อนย้ายแยกต่างหาก
- หุ่นยนต์แต่ละตัวมีแท่นชาร์จเฉพาะหนึ่งจุด ต้องตรวจสอบความเข้ากันได้ การจัดตำแหน่ง ระบบป้องกันแบตเตอรี่ ความปลอดภัยทางไฟฟ้า พื้นที่ว่าง และการกู้คืน
- AI HOME เป็นระบบช่วยสังเกตและแจ้งเตือนเพิ่มเติม ไม่ทดแทนอุปกรณ์ตรวจจับควัน ไฟไหม้ คาร์บอนมอนอกไซด์ ก๊าซ หรือระบบป้องกันไฟฟ้าที่ได้รับการรับรอง การแจ้งเตือนสำคัญต้องให้มนุษย์ตรวจสอบ

**แนวทางวางแผนแพ็กเกจ**

| รูปแบบบ้าน | จำนวน AI HOME | จำนวนแท่นชาร์จ |
|---|---:|---:|
| 1 ชั้น | 1 ตัว | 1 จุด |
| 2 ชั้น | 2 ตัว | 2 จุด |
| 3 ชั้น | 3 ตัว | 3 จุด |
| N ชั้น | N ตัว | N จุด |

เป็นหลักเกณฑ์วางแผนจำนวน ไม่ใช่ราคาจำหน่าย ใบเสนอราคาติดตั้ง SKU ขั้นสุดท้าย หรือคำรับประกันพื้นที่ครอบคลุม ต้องพิจารณาผังบ้าน ความต้องการเซนเซอร์ สัญญาณเครือข่าย ตำแหน่งแท่นชาร์จ การติดตั้ง และบริการหลังการขายก่อนกำหนดแพ็กเกจจริง

**ประตูการทดสอบก่อนกล่าวอ้างความสามารถ**

ต้องทดสอบการลงทะเบียนอุปกรณ์และกำหนดชั้น การค้นหาและยืนยันตัวตนในเครือข่าย เวลาให้ตรงกัน การส่งและรับทราบเหตุการณ์ การจัดการเหตุการณ์ซ้ำ สถานะออฟไลน์/ข้อมูลล้าสมัย การแยกเครือข่ายและการกลับมาเชื่อมต่อ ขอบเขตความเป็นส่วนตัว ประวัติการแจ้งเตือน และความปลอดภัยของการชาร์จ/แท่นจอด เริ่มจากการทดสอบจำลองแบบทำซ้ำได้สำหรับ 1, 2 และ 3 ตัว ก่อนทดสอบบนโต๊ะและในบ้านภายใต้การดูแล

**ข้อกำหนดนี้ยังไม่ใช่หลักฐานว่ามีการประสานงานหลายหุ่นยนต์ การครอบคลุมหลายชั้น ความน่าเชื่อถือของการชาร์จ หรือประสิทธิภาพความปลอดภัยภายในบ้านที่สร้างและทดสอบแล้ว**

## Robot Capabilities & Functional Capacity

**Scope boundary:** AI HOME is a proposed compact, four-wheel indoor assistant. The values below are design targets or requirements unless explicitly identified as measured; no completed physical robot or validated home-safety performance is established.

### 1. Physical capacity
- Four-wheel, low-profile indoor platform.
- Width: **25–28 cm target**; depth: **30–33 cm target**; height: **30–35 cm target**.
- Complete robot mass: **4–6 kg target; 10 kg maximum design ceiling**, including battery and installed hardware.
- Payload: **TBD**. Existing engineering notes identify a 1 kg initial evaluation and 2 kg stretch target for analysis/testing; neither is a validated payload rating.
- Define centre of gravity, tip resistance, wheel loading, enclosure strength and safe contact limits before design freeze.

### 2. Mobility capacity
- Intended for supervised indoor floor operation and navigation between accessible rooms.
- Define speed, turning radius, floor-transition capability, slope, obstacle clearance, stopping distance and docking tolerance through analysis and testing.
- Stairs, escalators, outdoor terrain and unvalidated wet-floor operation are not claimed.
- **Measured mobility envelope:** TBD.

### 3. Perception capacity
- Six sensor groups are architectural candidates: Vision; Audio; Chemical; Thermal; Tactile & Vibration; Environmental & Safety.
- Perceive permitted indoor scenes, people, pets, objects, selected sound events and supported sensor conditions.
- Support spatial awareness, obstacle detection, event tracking, sensor fusion, anomaly cues and sensor-health reporting.
- Do not infer identity, criminality, medical diagnosis or intent from appearance. Respect owner-defined privacy zones and permissions.
- Detection ranges, coverage, accuracy and false-alarm rates remain TBD until tested with selected sensors.

### 4. Computing capacity
- Prefer local edge processing, CPU-first operation and resource-aware model selection; use GPU/NPU only where justified by measured need.
- Define compute, memory, storage, thermal and startup budgets after component selection.
- Essential status, safety alerts and local controls should remain understandable offline.
- **Processor, RAM, storage and measured inference performance:** TBD.

### 5. Power capacity
- Define battery energy, runtime by operating mode, peak load, charging time, battery-management protection and thermal limits.
- Low-battery behaviour must preserve safe stopping and clear user alerts.
- **Battery specification and measured runtime:** TBD.

### 6. Communication capacity
- Local/offline operation is the default for essential functions.
- Define owner-authorised local network and notification interfaces, pairing, loss-of-connection behaviour and data minimisation.
- No always-on cloud dependency or unapproved remote access is required.
- **Wireless protocols and range:** TBD.

### 7. Safety capacity
- Include safe stop, manual recovery, obstacle-aware movement, fault reporting and an accessible emergency stop in the future hardware requirements.
- AI HOME is an additional awareness layer, not a replacement for certified smoke, fire, CO, gas, electrical or water-protection devices.
- Consequential alerts require human verification; no autonomous locking, unlocking, appliance control or physical intervention.

### 8. Maintenance capacity
- Plan for accessible sensor replacement, camera/microphone cleaning, calibration checks, wheel/motor inspection, battery service and local diagnostic history.
- Define service access and replaceable modules without exposing private home data.
- **Maintenance intervals and validated service procedures:** TBD.

### 9. Operating limits
- Indoor assistant concept only; actual supported floor types, room coverage, speed, payload and runtime remain unvalidated.
- No stair climbing, medical monitoring/diagnosis, certified hazard detection, physical security enforcement or guaranteed emergency response is claimed.
- Sensor faults, uncertainty, network loss and low battery must be visible to the user; the robot must not report an unobserved area as safe.

**Capacity evidence status:** Physical values are design targets or TBD; no physical robot or validated safety capability is established.


## Physical & Multimodal Sensor Privacy

PUI89 adopts the [Physical & Multimodal Sensor Privacy Standard v1.0](https://github.com/Pui89/PUI89-Shared-AI-Core/blob/main/docs/privacy/PUI89_PHYSICAL_MULTIMODAL_SENSOR_PRIVACY_STANDARD_V1.0.md) as a shared engineering requirement. All cameras and microphones require independent physical controls. Home maps, audio, images, occupancy and environmental histories are private by default. Independent certified household alarms are not replaced or disabled by robot privacy controls.

**Evidence status:** requirements/specification only. No product-level hardware implementation or verification is claimed by this README section.


## Long-Life Battery & Energy Intelligence

PUI89 adopts the [Long-Life Battery & Energy Intelligence Standard v1.0](https://github.com/Pui89/PUI89-Shared-AI-Core/blob/main/docs/energy/PUI89_LONG_LIFE_BATTERY_ENERGY_INTELLIGENCE_STANDARD_V1.0.md) as a shared engineering requirement. Prioritise long standby and efficient intermittent sensing, alerts and indoor mobility. Balance battery capacity against the 4–6 kg target / 10 kg maximum overall robot mass.

Battery runtime, chemistry, capacity, cycle life, charging performance and safety compliance remain **TBD until designed and evidenced**. No unverified runtime or battery-life claim is made. The design must include an energy budget, independent BMS protections, thermal/electrical safety, service strategy and representative runtime validation.


## Offline Independence & Connectivity Resilience

**The product must work without the app. Safety must work without connectivity.** Basic supported local operation, local status and safety controls must not require a smartphone, app, Wi-Fi, internet or cloud. The complete printed User Manual and printed Quick Start & Safety Guide are supplied inside the product box in the destination-market language. Both are readable without a smartphone, QR scan, account, app, Wi-Fi or internet. QR and short URL are optional supplements. QR and short URL are optional supplements. On link loss, remote commands are disabled and the product follows its own hazard-based safe state. See the [PUI89 Offline Independence & Connectivity Resilience Standard v1.0](https://github.com/Pui89/Pui89.github.io/blob/main/docs/PUI89_OFFLINE_INDEPENDENCE_CONNECTIVITY_RESILIENCE_STANDARD_V1.0.md) and the [product manual/Remote Companion specification](docs/PRODUCT_MANUAL_AND_REMOTE_COMPANION_STANDARD_V1.md).

**Product-specific offline baseline:** Local start/stop, physical stop, locally available safety sensing/control, local status and essential user interaction. A phone or home Wi-Fi outage must not disable the physical stop or create unpredictable motion. On communication loss, stop/hold mobility as defined by the indoor hazard analysis; preserve essential local sensing/alerts where supported. No movement into occupied or unsafe areas based only on remote commands.

These are development requirements, not claims of implemented, tested or validated capability.


## Latest engineering progress — 22 November 2026

**Maturity:** Implemented — early software foundation. **Evidence status:** PARTIAL. Implemented software and documented requirements do not establish a built robot or validated home-safety performance.

**Recent verified repository progress:**
- Merged offline-first controls, printed manual and remote-companion requirements (PR #101).
- Added explicit local-operation, connectivity-loss and verification requirements; essential local controls and safety functions are specified not to depend on an app or internet connection.
- The complete-mass design boundary remains a 4–6 kg target and 10 kg maximum, not a measured prototype result.

**Not established:** physical hardware, integrated sensors, validated mobility, certified household alarms, reliable hazard detection or real-home performance.

**Next evidence gate:** complete a narrow software-only home-awareness demonstrator using traceable mock sensor observations, explicit unknown/fault states and repeatable tests. Then assess selected sensors separately under controlled conditions before any physical integration claim.

**Last reviewed:** 22 November 2026. See [offline-first/manual PR #101](https://github.com/Pui89/AI-Home-Safety-Robot/pull/101).

## Global manufacturing engineering

The product-specific [PUI89 Global Manufacturing Design Brief v1.0](docs/PUI89_GLOBAL_MANUFACTURING_DESIGN_BRIEF_V1.0.md) defines the preliminary product envelope, candidate material families, component architecture, global human-factors requirements, extreme-environment design strategy, manufacturing transfer package, quality gates and unresolved specifications. It distinguishes proposed targets from tested or verified performance. Candidate materials and component types are not an approved BOM; exact grades, models, dimensions and tolerances remain open until engineering analysis and validation.

## Global engineering and manufacturing control

For international engineering, factory and worker handoff, use the controlled PUI89 documents:
- [PUI89 Global Engineering & Manufacturing Portal](https://pui89.github.io/global-engineering.html)
- [PUI89 Global Manufacturing Handoff System v1.0](https://github.com/Pui89/Pui89.github.io/blob/main/docs/PUI89_GLOBAL_MANUFACTURING_HANDOFF_SYSTEM_V1.0.md)

**Production rule:** Build, buy, substitute, inspect or release only against the exact approved product configuration, revision, drawing, BOM and work instruction. Missing or conflicting values are **STOP — DO NOT GUESS**; raise a Technical Query (TQ). The shared blank manufacturing templates are being reviewed in [PUI89 website PR #639](https://github.com/Pui89/Pui89.github.io/pull/639) and are not yet production authority.

## Future-Ready Technology Policy

This product follows the portfolio-wide [PUI89 Future-Ready Technology Policy v1.0](https://github.com/Pui89/PUI89-Shared-AI-Core/blob/main/docs/architecture/PUI89_FUTURE_READY_TECHNOLOGY_POLICY_V1.0.md). The policy requires upgradeable interfaces, evidence-based technology selection, provenance/licence review, local-first resource discipline, compatibility testing, safe fallback and controlled release scope. Technology candidates are reviewed monthly and architecture decisions quarterly. This link records policy adoption intent; it does **not** claim that model switching, hardware abstraction, sensor adapters, automated monitoring or product-level validation are already implemented.

## Product-Specific Technology Upgrade Plan

**Gartner 2026 alignment:** Physical AI, bounded Multiagent Systems, Domain-Specific Models and AI Security. See the [canonical portfolio policy](https://github.com/Pui89/PUI89-Shared-AI-Core/blob/main/docs/architecture/PUI89_FUTURE_READY_TECHNOLOGY_POLICY_V1.0.md).

| Upgrade area | Planned sequence (not yet a capability claim) |
|---|---|
| Vision-language interaction | Define supported commands, uncertainty/abstention and privacy boundaries; benchmark compact models on target compute before selection. |
| Human-robot interaction | Specify user intent confirmation, accessible feedback, emergency stop and human override; test failure and ambiguous-command cases. |
| Indoor mapping/navigation | Define mapping/localisation interfaces and safe operating zones; evaluate simulation and controlled indoor tests before claims. |
| Modular robotics & bounded agents | Separate replaceable perception/planning modules; any assistant agent must have least privilege, audit, human approval and no unrestricted motion authority. |

**First gate:** local privacy design, target-hardware resource budget and safe interaction requirements. **Status:** Planned roadmap only.


## Long-Term Technology Evolution & Anti-Obsolescence Strategy (2027–2030+)

This forward-looking roadmap extends the current P1–P4 development sequence beyond the 2026 trend baseline. It identifies evaluation horizons, not guaranteed future capabilities or fixed adoption dates. Each technology remains conditional on verified user value, provenance and licensing, target-hardware fit, safety, maintainability and reproducible evidence.

| Horizon | Product evolution focus |
|---|---|
| 2027 | Define privacy-first local data handling, supported-command contracts, human confirmation, emergency stop and replaceable compact-model interfaces. |
| 2028 | Evaluate vision-language interaction, indoor mapping and human-aware navigation on target hardware; test ambiguous commands and safe degraded behaviour. |
| 2029 | Explore context-aware assistance, modular manipulation/mobility options and bounded task agents with least privilege, audit and human approval. |
| 2030+ | Enable model/runtime and module upgrades while preserving privacy, predictable interaction, physical safety and compatibility with earlier data/interfaces. |

**Continuous anti-obsolescence rule:** review technology signals monthly, architecture quarterly and the full roadmap annually; trigger an out-of-cycle review when a critical dependency is unsupported, a security issue emerges, or measured performance/resource limits are breached. Keep a verified baseline, migration and rollback path, compatibility/regression tests and a documented decision for every upgrade. Do not adopt a trend solely because it is new. **Status:** Planned roadmap; no future capability is claimed as implemented or validated.


---

## Academic Research Direction — Q1-Targeted Study (Proposed)

**Research topic:** Context-Aware Multimodal AI for Indoor Assistance  
**Working manuscript title:** *Context-Grounded Multimodal Perception and Human-Aware Navigation for Reliable Indoor Mobile Assistance*

**Status:** Proposed academic study. Novelty, data access, ethics and physical feasibility require lecturer review. No home-assistance capability or safety performance is claimed as validated.

### 1. Problem and motivation

An indoor mobile assistant must interpret a user's request in the context of rooms, objects, people and changing household conditions. A visually plausible interpretation may still be wrong when an instruction is ambiguous, an object is occluded or a person moves unexpectedly. Navigation success alone does not establish that the robot behaved appropriately around people.

### 2. Research gap to verify

- Limited grounding of language-based intent in current visual/spatial evidence.
- Inadequate treatment of ambiguity, missing observations and changes to familiar indoor layouts.
- Trade-offs between task completion, collision/near-miss risk, human comfort and compute cost.
- Need to distinguish simulated navigation performance from physical household validation.

### 3. Research questions and hypotheses

- **RQ1:** Does context-grounded multimodal perception improve instruction and scene understanding over vision-only or language-only baselines?
- **RQ2:** Does uncertainty-aware planning improve safe task completion in dynamic indoor environments?
- **RQ3:** How do clarification and human-confirmation policies affect task success and intervention burden?
- **H1:** Combining visual/spatial context with language interpretation will improve task-grounding accuracy over single-source baselines.
- **H2:** A planner that pauses or requests clarification under uncertainty will reduce unsafe interactions, with a measurable trade-off in task time.

### 4. Proposed hybrid-AI method and workflow

1. Build a structured indoor scene representation from RGB-D observations and mapping.
2. Use specialist models for object/person detection, semantic segmentation and tracking.
3. Use a VLM or compact language model to interpret user instructions against observed objects and room context.
4. Convert interpretation into a bounded task proposal with explicit preconditions and confidence.
5. Use conventional localisation, path planning and collision checking for movement.
6. Apply human-aware constraints, uncertainty thresholds and clarification/confirmation rules.
7. Log observations, map version, task proposal, intervention, near-miss and failure evidence.

The AI must not infer medical conditions or make emergency/clinical decisions. Any physical movement remains subject to product-specific hardware safety and human override.

### 5. Candidate datasets and data collection

- **Habitat 3.0 / Habitat** and **Gibson** may support simulation and navigation studies.
- **Matterport3D** may support indoor scene understanding, subject to access and licence conditions.
- **THUD++** or other appropriately licensed RGB-D human-scene datasets may support dynamic human-context experiments.
- **Original controlled trials** should cover rooms, corridors, doorways, furniture layouts, lighting, moving people and ambiguous instructions. Obtain informed consent, minimise capture of identifiable household information and separate simulation from physical trial results.

Dataset suitability and licences must be confirmed before use; public benchmark data do not establish real-home performance.

### 6. Experimental design

- **Baselines:** conventional geometric navigation; vision-only scene model; language-only instruction parser; fixed-threshold planner; proposed context-grounded and uncertainty-aware pipeline.
- **E1:** language grounding with and without visual/spatial context.
- **E2:** static versus dynamic people and obstacles.
- **E3:** familiar versus changed layouts, moved furniture and partial occlusion.
- **E4:** ambiguous instructions, missing objects and conflicting observations; measure clarification and abstention.
- **E5:** simulation-to-physical transfer only if a physical platform and approved trial environment exist.
- **E6:** latency, peak RAM, model size and energy on declared target hardware.

**Primary outcomes:** task success and intervention rate under a predeclared scenario protocol.  
**Secondary outcomes:** collision/contact and near-miss counts, minimum clearance, path efficiency, time-to-goal, localisation error, recovery rate, instruction-grounding accuracy, clarification rate and compute cost.

### 7. Expected scientific contribution

A reproducible evaluation framework for context-grounded indoor assistance and a hybrid perception/planning method that connects language intent to observed spatial evidence, while explicitly handling uncertainty and human confirmation.

### 8. Safety, privacy and publication gates

The HOME concept is an indoor four-wheel assistant; its complete-robot mass target is 4–6 kg with a 10 kg maximum design limit; payload capacity is separate and TBD, not a validated carrying rating. Do not claim safe physical operation without hazard analysis and tests. Use privacy-preserving data collection, informed consent and retention controls. Report simulation and physical results separately. Q1 suitability depends on verified novelty, ethical approval and reproducible evidence.

## 360° Intelligence

The [360° Intelligence Profile v1.0](docs/PUI89_360_DEGREE_INTELLIGENCE_PROFILE_V1.0.md) defines room-level surround awareness with privacy zones, blind-spot mapping and sensor-health reporting. **Status: Proposed**; no physical robot or validated 360° sensor suite is established.


## Environmental, Material & Safety Qualification

This product follows the [PUI89 Six-Product Environmental, Material & Safety Qualification Framework](https://github.com/Pui89/PUI89-Shared-AI-Core/blob/main/docs/standards/PUI89_SIX_PRODUCT_ENVIRONMENTAL_MATERIAL_SAFETY_QUALIFICATION_V1.0.md). AI HOME-specific candidate requirements cover indoor dust/spill zones, cleanable low-odour surfaces, rounded impact-safe panels, compliant bumpers, low-noise isolation, battery/fire safety and cleaning-agent compatibility. Any IP target applies only to the relevant enclosure. All requirements remain proposed; no product-level ingress or fire qualification is claimed.


## Vibration Detection & Console Classification

**Status: Proposed / Not implemented / Not tested.** Live vibration monitoring requires physical sensing hardware plus embedded acquisition and software/AI analysis; it is not AI-only. Candidate hardware: chassis-mounted IMU/accelerometer, with optional wheel-motor sensing after design review. Candidate analysis: wheel wear/imbalance, drivetrain vibration, collisions and abnormal movement, distinguishing floor texture.

The console must separate **Hardware** (sensor presence/type/location/connection/calibration), **Embedded & Signal Processing** (acquisition, RMS/peak/FFT and data quality), **AI/Analytics** (anomaly/trend model and confidence), **Integration** (module mapping and maintenance workflow), and **Overall capability** (Hardware required / AI-Software only / Hardware + AI / Not available). Show Not installed, No live data, Not tested and TBD explicitly. Do not invent live metrics or show healthy status without sensor data. Sensor selection, mounting, calibration, baseline, thresholds, false alarms and detection latency require evidence. AI diagnosis is advisory; independent safety controls retain stop authority. See the [shared vibration and console framework](https://github.com/Pui89/PUI89-Shared-AI-Core/blob/feature/vibration-detection-console-v1/docs/standards/PUI89_SIX_PRODUCT_ENVIRONMENTAL_MATERIAL_SAFETY_QUALIFICATION_V1.0.md).


## Local Product Console — Proposed

**Status: Proposed / Not implemented / Not tested.** No physical AI HOME console, selected display hardware or live device-console integration is established.

The intended indoor console provides local home/room status, monitoring availability, movement and docking/charging state, alerts, privacy state, diagnostics and orderly shutdown. Its interface and controls must be designed for indoor use and household members, not copied from another product.

- Essential local functions must work without a phone app, remote access, cloud account or internet.
- Make camera/microphone activity and privacy mode visible; preserve manual physical privacy controls where specified.
- Distinguish measured sensor state from AI inference, uncertain results and unavailable/stale data.
- A console shutdown action does not replace independent motor power isolation, physical stop controls or hardware safety behavior. Define obstacle response, movement stop and manual recovery before deployment.
- Use POWER OFF → POWER ON/SELF-CHECK → NOT READY/READY → OPERATING → STOPPING → SHUTDOWN, with FAULT/RECOVERY handling.

See the [PUI89 Universal Local Console Architecture v1.0 — Draft PR](https://github.com/Pui89/PUI89-Shared-AI-Core/pull/210). The console remains a proposed requirement; no working screen or robot is claimed.


## Simple Local Intelligence for Offline and Uncertain Conditions

**Design requirement — not implemented or field-validated.** Keep essential functions on-device; no mandatory cloud, internet, phone app or remote control. Use energy conservatively: warn at a validated low-power threshold, shed nonessential workloads first, and preserve energy for a safe stop. Do not assume self-charging or unlimited runtime.

AI HOME is designed for indoor use, not wilderness deployment. Prioritize predictable room navigation, privacy, obstacle response and safe docking. Offline operation is limited to implemented onboard functions and available battery.

When inputs are missing, stale, conflicting or unreliable, show the reason and abstain from the affected action. Use only verified local data and capabilities. If safety, route confidence or energy reserve is insufficient, enter SAFE STOP / NEED HELP rather than guessing. “Offline capable” does not mean guaranteed operation in every remote, wild, underground or deep-field environment.


## Portfolio alignment update — 28 November 2026

The current proposed complete-robot mass target is **4–6 kg**, with a **10 kg maximum design limit**, including battery and all installed hardware. This is a design target, not measured prototype mass. Payload capacity is a separate requirement and remains TBD; do not confuse payload with complete-system mass. The six-product BOM framework records verified prototype cost as TBD until configuration, exact parts, origin evidence and dated quotations exist.

See the [six-product BOM and cost framework](https://github.com/Pui89/PUI89-Research/blob/main/docs/PROTOTYPE_BOM_AND_COST_FRAMEWORK.md).

## PUI89 Product Excellence Standard

**Easy to Engineer. Easy to Use. Loved by Customers.**

AI HOME should feel calm, intuitive, quiet and premium in a home, while remaining straightforward for engineers and service technicians to build, diagnose and maintain.
- **Engineerability:** documented modular architecture, standardized interfaces, clear wiring/assembly records, accessible service parts, diagnostics and revision-controlled BOM/drawings.
- **Ease of use:** simple onboarding, clear physical controls, understandable alerts and essential local operation without requiring an app or internet.
- **Premium experience:** quiet, unobtrusive operation, refined finish, comfortable interaction and materials suitable for regular household cleaning.
- **Performance:** validate navigation, obstacle response, stopping distance, noise, runtime, charging, thermal behaviour and recovery in representative homes. Do not present targets as measured results.
- **Safety and privacy:** human-reviewed assistance, safe-stop, fault recovery, privacy-by-design and transparent data controls. AI HOME is not a certified alarm or medical device and does not replace emergency systems.
- **Commercial objective:** validate household needs, first-time usability, willingness to pay, support burden, repair cost and positive unit economics. Profitability and best-seller status are goals, not established results.

**Customer experience goal:** a first-time resident can understand essential functions quickly, know what the robot is doing and stop or operate essential functions without depending on a phone.

**Mass-production gate:** require design/prototype verification, representative-home testing, safety/privacy review, manufacturing quality controls, applicable approvals and accepted pilot production before authorization.

## Reinforcement Learning & Research Links

**Status: proposed simulation research direction only.** RL may be investigated for indoor route selection, obstacle avoidance, doorway/lift interaction and recovery to a safe stop. Research must remain privacy-preserving and restricted to authorised indoor common-area use; RL does not authorise identity recognition, enforcement or autonomous safety-critical intervention.

- [Hugging Face — PhysicalSI 2D Navigation Simulation](https://huggingface.co/datasets/PhysicalSI/2D_Navigation_Sim) — navigation research lead only; exact licence, source provenance, origin and commercial-use rights remain **HOLD**.
- [PUI89-Research — six-project Q1 publication programme](https://github.com/Pui89/PUI89-Research/tree/main/docs/q1-publication)
- [Six-project study blueprints](https://github.com/Pui89/PUI89-Research/blob/main/docs/q1-publication/PROJECT_STUDY_BLUEPRINTS.md)
- [End-to-end research plans](https://github.com/Pui89/PUI89-Research/tree/main/docs/q1-publication/end-to-end)

**Resource rule:** free access is not commercial permission. Verify exact files, upstream source authority, licence, commercial ML rights, non-China origin/control and dependencies before use. Free local compute only; no paid API, subscription or hosted GPU.

## Canonical Q1 Research Topics & Academic Collaboration

The two candidate studies for AI HOME are maintained in the central PUI89-Research register. Scope is privacy-preserving indoor common-area assistance; no face recognition, resident profiling or enforcement. These are proposed topics, not confirmed novelty or completed experiments.

1. **H01 — Privacy-Preserving, Identity-Free Perception for Shared Residential Common Areas**
2. **H02 — Uncertainty-Aware Human-Aware Indoor Navigation and Safe-Hold Decisions**

- [Canonical 12-topic Q1 portfolio and lecturer collaboration framework](https://github.com/Pui89/PUI89-Research/blob/main/docs/q1-publication/PUI89_12_TOPIC_Q1_RESEARCH_AND_COLLABORATION_FRAMEWORK_2026-12-05.md)
- [AI HOME end-to-end research plan](https://github.com/Pui89/PUI89-Research/blob/main/docs/q1-publication/end-to-end/03-ai-home.md)
- [Six-project study blueprints](https://github.com/Pui89/PUI89-Research/blob/main/docs/q1-publication/PROJECT_STUDY_BLUEPRINTS.md)

Topic IDs and titles above follow the central register. Lecturer participation and authorship remain unconfirmed until explicitly agreed.


## Dataset Annotation & Evidence

- [Product-specific Annotation Handbook v1.0](docs/evidence/PUI89_ANNOTATION_HANDBOOK_v1.md)
- [Thai Annotation Handbook v1.0](docs/evidence/PUI89_ANNOTATION_HANDBOOK_v1.th.md)

Handbook status is SPECIFIED. It defines labels and review rules; it does not mean data has been acquired, annotated, tested or validated.

## 2027–2028 engineering upgrade direction

AI HOME is a compact indoor safety and assistance robot for residential environments, with an initial focus on **condominium common areas such as lobbies and corridors**. The product direction combines privacy-preserving RGB/depth/thermal perception, environmental hazard awareness, obstacle-aware indoor navigation, evidence-linked alerts and local notification/display. Face identification, resident scoring, enforcement and intrusive surveillance are not product objectives. No remote camera activation; privacy controls and clear sensor-state indicators are required design considerations.

Priorities: sensor-fusion evaluation; safe navigation around doors, lifts and corridor obstacles; false-alarm and missed-event analysis; local/offline operation; privacy threat modelling; and controlled indoor trials when hardware exists. Fall-risk or emergency-related outputs must be carefully scoped as decision support, not medical diagnosis or guaranteed emergency detection. No physical robot or integrated sensor performance is claimed.

## 2027–2028 engineering upgrade direction

AI HOME is a compact indoor safety and assistance robot for residential environments, initially focused on **condominium common areas such as lobbies and corridors**. The product direction combines privacy-preserving RGB/depth/thermal perception, environmental hazard awareness, obstacle-aware indoor navigation, evidence-linked alerts and local notification/display. Face identification, resident scoring, enforcement and intrusive surveillance are not objectives. Remote camera activation is not permitted; privacy controls and clear sensor-state indicators are required design considerations.

Priorities: sensor-fusion evaluation; safe navigation around doors, lifts and corridor obstacles; false-alarm and missed-event analysis; local/offline operation; privacy threat modelling; and controlled indoor trials when hardware exists. Fall-risk or emergency-related outputs are decision support, not medical diagnosis or guaranteed emergency detection. No physical robot or integrated sensor performance is claimed.


## 4D Product Visualization — Concept Sequence

![PUI89 AI HOME 4D time-sequenced concept visualization](docs/images/pui89-home-4d-concept-sequence.svg)

This 4D visual is a **concept storyboard**: a product/system concept shown across four ordered states (3D concept + time dimension). It is not a literal fourth spatial dimension, animated simulation, measured trajectory, physical prototype or verified performance result. The sequence communicates the intended workflow only; hardware geometry, timing, sensor behaviour and performance remain subject to engineering design and validation. See the labels in the image: **CONCEPT VISUALIZATION — NOT VALIDATED TEST EVIDENCE**.


## 4D Product Visualization — Concept Sequence

![PUI89 AI HOME 4D time-sequenced concept visualization](docs/images/pui89-home-4d-concept-sequence.svg)

This 4D visual is a **concept storyboard**: a product/system concept shown across four ordered states (3D concept + time dimension). It is not a literal fourth spatial dimension, animated simulation, measured trajectory, physical prototype or verified performance result. The sequence communicates the intended workflow only; hardware geometry, timing, sensor behaviour and performance remain subject to engineering design and validation. **CONCEPT VISUALIZATION — NOT VALIDATED TEST EVIDENCE.**


## Recommended next milestone — privacy-first indoor awareness

Keep the first AI HOME use case narrow: owner-authorised awareness in a defined indoor area, not a general-purpose emergency or surveillance system.

- Define an explicit event list, user permissions, retention limits, local processing boundary and camera privacy-shutter behaviour.
- Choose each sensor for a named hazard; distinguish AI-derived cues from certified smoke, fire, carbon-monoxide, gas and water alarms.
- Specify calibration, coverage, false-alert/ missed-event measures, timestamping, local notification behaviour and human confirmation.
- Test with consented, privacy-protected data; avoid face identification, public-space monitoring or enforcement.
- Document safe behaviour when sensors are unavailable, disconnected, stale or uncertain.

**Next deliverable:** privacy and threat model, sensor/event matrix, consented test protocol and alert-verification report. Physical integration and alert reliability remain NOT YET VERIFIED.


## Wave 35 — Multi-model perception & real-media integration

- [AI HOME model/perception and real-media plan](docs/PUI89_MODEL_PERCEPTION_AND_REAL_MEDIA_WAVE35.md) — task-mapped candidate stack, real still/video capture requirements, evidence splits and rights/safety gates. Candidate models remain HOLD/DISCOVERY_ONLY; no media or training is claimed.

- [Project real-media intake template](data/REAL_MEDIA_INTAKE_REGISTER_WAVE35_TEMPLATE.csv) — P03/P04 placeholders; privacy, rights and provenance gates required; no media acquired.

## Wave 37 — First-party real-media capture

- [P03/P04 first-party capture plan](docs/PUI89_WAVE37_FIRST_PARTY_CAPTURE_P03_04.md)


## Preliminary global product dimensions — design targets only

- **External envelope:** 250–280 W × 300–330 D × 300–350 H mm.
- **Complete mass target:** 4–6 kg; maximum design ceiling 10 kg including battery and installed hardware.
- **Form factor:** compact, low-profile, four-wheel indoor platform; final wheelbase, turning radius, sensor height and docking clearance require CAD and user-environment checks.

AI HOME is designed for indoor circulation and common-area awareness, not outdoor heavy-duty terrain. Durability should come from a stable chassis, impact protection, replaceable bumpers and serviceable modules. Dimensions remain design targets, not prototype measurements.

## Owner-operated physical camera privacy shutter

Every image-capturing camera lens must have a physical plastic privacy cover that the owner can close directly by hand. This is a hardware privacy boundary, not an app-only setting.

- **CLOSED:** the cover physically blocks the lens. The corresponding camera stream must be unavailable to visual AI/perception, recording, storage, transmission and remote viewing.
- **OPEN:** only the owner can reopen the cover by direct physical action at the device. AI, automation, voice commands, apps, remote operators and network services must never open it.
- Every image-capturing lens must be covered; OPEN/CLOSED state must be visually obvious.
- If shutter state is uncertain or a state sensor fails, visual capture and processing remain disabled until the owner physically confirms OPEN.
- Non-imaging sensors may continue only when separately permitted by the owner; a camera shutter does not disable or imply control over those sensors.

**Owner privacy principle:** If the owner has not physically opened the lens, AI HOME must not open it or capture images through it.

**Evidence status:** Requirement documented; mechanical design, firmware integration and verification remain NOT YET IMPLEMENTED / NOT YET VERIFIED. See [AI HOME Physical Privacy Shutter Requirement](docs/requirements/AI_HOME_PHYSICAL_PRIVACY_SHUTTER_V1.md).


## Natural Rubber × AI & Robotics Integration

- [Natural Rubber Integration — AI HOME](docs/materials/PUI89_NATURAL_RUBBER_INTEGRATION_HOME_20261219.md) — proposed material applications, existing research-topic mapping, physical/AI interfaces, test metrics, evidence gates and validation boundaries. **DOCUMENTED / PROPOSED; no material tests or product validation are claimed.**


## Cybersecurity and Secure-by-Design

- [Repository security policy](SECURITY.md) — product-specific cybersecurity requirements, evidence gates, zero-cost constraints and incident-response baseline.

## Post-Patch Compromise Recovery

[Post-Patch Compromise Assessment & Persistence Recovery](POST_PATCH_COMPROMISE_ASSESSMENT.md) — privileged-identity review, persistence hunting, secret rotation, downstream investigation, integrity restoration and evidence-based recovery. Documentation baseline; operational verification is separate.

## Manufacturing partner and supply-chain eligibility

All manufacturing partners, suppliers, components, materials, equipment, and production inputs for this product must comply with the [PUI89 Non-Chinese Ownership & China-Free Supply Chain Policy](https://github.com/Pui89/PUI89-MOS/blob/main/docs/PUI89_NON_CHINESE_OWNERSHIP_AND_CHINA_FREE_SUPPLY_CHAIN_POLICY_V1_2026-12-25.md). Thai and non-Chinese foreign ownership are permitted subject to due diligence. Chinese direct/indirect ownership or control, Chinese-company joint ventures or strategic/manufacturing partnerships, and China-origin inputs are prohibited. Every supplier and BOM line requires origin and ownership evidence; missing evidence is **HOLD / NOT VERIFIED**, not approval. This policy does not imply that any supplier has already passed screening.


## Engineering CAD Standard

The product adopts the [PUI89 Free CAD Master Standard](docs/PUI89_FREE_CAD_MASTER_STANDARD_V1.0.md) for mechanical CAD, electronics CAD, robotics description, simulation, file authority, BOM completeness and engineering evidence gates. This is a tooling/design policy, not a claim of a released or validated product model.


## Sensor, Signal, Camera & Power Engineering — 28 Dec 2026

- [AI HOME Sensor/Signal ICD & Camera Placement Baseline](docs/AI_HOME_SENSOR_SIGNAL_ICD_AND_CAMERA_PLACEMENT_V1.0.md) — 28 candidate device/function records; all exact devices and provenance remain HOLD.
- Machine-readable registers: `config/ai_home_sensor_signal_icd_v1.json`, `config/ai_home_camera_sensor_placement_v1.json`, and `config/ai_home_power_thermal_budget_v1.json`.
- Preflight/calculation tools: `tools/validate_ai_home_interfaces.py` and `tools/calc_ai_home_power_thermal.py`.
- Regression tests added: 18 new test methods. Repository tests have not been executed; five isolated power/thermal calculation checks passed only. Camera FOV, blind zones, physical sensor integration, runtime, thermal and EU conformity remain NOT VERIFIED / HOLD.


## Autonomy implementation status — 28 Dec 2026

- [AI HOME Autonomy Software Stack](docs/AI_HOME_AUTONOMY_SOFTWARE_STACK_V1.0.md) — anonymous ephemeral tracking, occupancy mapping backend, conservative A* path planning, constant-velocity prediction, patrol scheduling, diagnostics logic, docking proposal state machine, rolling performance metrics, idealized azimuth analysis and 150 m² route scenario.
- Code: `src/pui89_home/autonomy.py`; tests authored: `tests/test_ai_home_autonomy.py` (24 methods).
- Important boundary: mapping is not SLAM; no camera/range/IMU/odometry drivers, ROS 2 runtime, motor or charger integration, safety-rated interlocks, physical FOV sweep or measured floor-coverage result. Test suite has not been run. Production release, EU/CE, physical 360°, 150 m² per-floor verification and non-China BOM remain HOLD / NOT TESTED / NOT VERIFIED.


## AI HOME physical qualification plan

- [AI HOME Physical & End-to-End Qualification Plan](docs/AI_HOME_PHYSICAL_END_TO_END_QUALIFICATION_PLAN_V1.0.md) — actual robot 360° sweep, surveyed 150 m² floor mission, SLAM ground-truth, privacy-safe tracking, dynamic prediction, hardware fault injection, docking, performance, battery, thermal and endurance test procedures. **Procedure only; no physical test results claimed.**


### Mission orchestration (software reference)
- [AI HOME Mission Orchestration V1.0](docs/AI_HOME_MISSION_ORCHESTRATION_V1.0.md)
- Implementation: `src/pui89_home/mission.py`
- Tests: `tests/test_ai_home_mission.py` (12 test methods authored; NOT RUN)
- Scope: patrol/zone-watch state, interrupt/resume, waypoint bookkeeping, return-to-dock intent and latched SAFE_HOLD. It has no actuator authority.
- Qualification: repository-wide tests, software simulation, HIL and physical tests remain NOT RUN / NOT TESTED; production and EU release remain HOLD.


## Sensor event contracts — 29 Dec 2026

- [AI HOME Sensor Event Contracts V1.0](docs/AI_HOME_SENSOR_EVENT_CONTRACTS_V1.0.md) — source/frame allow-lists, strict schema and numeric validation, freshness, timestamp/sequence ordering, replay rejection and fail-closed HOLD.
- Implementation: `src/pui89_home/sensor_contracts.py`; tests authored: `tests/test_ai_home_sensor_contracts.py` (17 methods; NOT RUN).
- Contract validation is not device authentication, clock synchronisation, calibration, sensor fusion, HIL or physical qualification. Product sensor integration and release remain HOLD.


## 12-domain qualification and release gates — 29 Dec 2026

- [AI HOME 12-Domain Qualification & Release Gate Matrix V1.0](docs/AI_HOME_12_DOMAIN_QUALIFICATION_RELEASE_MATRIX_V1.0.md) records all 12 current statuses, evidence needed to close each gate, stop-test rules and release definitions.
- Drive system / collision distance remains FAIL; stability/CG and manufacturing/QC await data; the other domains remain untested or pending assessment as recorded. No calendar hardware-release date is assigned until evidence gates close.
- Engineering Preview (software/docs only) is not EVT, product qualification, production release or market authorisation.


## Mission checkpoint and restart recovery — 29 Dec 2026

- [AI HOME Mission Checkpoint & Restart Recovery V1.0](docs/AI_HOME_MISSION_CHECKPOINT_RECOVERY_V1.0.md) — versioned checkpoint, plan fingerprint, integrity/schema validation and fail-closed SAFE_HOLD after restart.
- Implementation: `src/pui89_home/mission_checkpoint.py`; tests authored: `tests/test_ai_home_mission_checkpoint.py` (14 methods; NOT RUN).
- Restore never auto-resumes a mission. Checkpoint hashing detects accidental corruption but does not authenticate the state. Storage durability, HIL and physical restart tests remain NOT TESTED.
- Previous static test inventory: 116 methods across 12 Python test files. After the gateway, time-alignment, diagnostics and fusion-review additions, the source inventory at that point was 237 methods across 20 test files after adding 121 methods in eight new test files; none is a pass count.


## Canonical sensor gateway (29 December 2026)

The deterministic sensor gateway adds a typed event envelope, source/frame/clock-domain checks, calibration and synchronization metadata gates, receive-latency checks and explicit driver-health states. It delegates freshness, sequence and numeric validation to the sensor contract. This is a software scaffold only: device drivers, measured clock synchronization, physical calibration, ROS 2 integration, fusion and hardware safety interlocks remain unimplemented or unverified. Seventeen test methods are authored but not executed. See [gateway specification](docs/AI_HOME_CANONICAL_SENSOR_GATEWAY_V1.0.md). Product integration and release remain HOLD.


## Parallel engineering implementation wave — 29 December 2026

Added independent software scaffolds:
- `src/pui89_home/time_alignment.py`: externally calibrated clock-offset records, explicit clock-domain/sync identity, freshness/skew rejection, semantic-key grouping, conflict preservation and UNKNOWN abstention. Numeric values within tolerance are not averaged.
- `src/pui89_home/fusion_safety_bridge.py`: fail-closed bridge to human review; requires two source IDs per key, exact agreement and no rejected evidence. Only REVIEW_REQUIRED can result; no execution authority.
- `src/pui89_home/diagnostics.py`: CPU/RAM/GPU/temperature/heartbeat sample evaluator, stale-sample rejection and latched critical fault requiring explicit inspection acknowledgement.
- Specs: [time-aligned evidence fusion](docs/AI_HOME_TIME_ALIGNED_EVIDENCE_FUSION_V1.0.md), [fusion safety review bridge](docs/AI_HOME_FUSION_SAFETY_REVIEW_BRIDGE_V1.0.md), [resource diagnostics](docs/AI_HOME_RESOURCE_DIAGNOSTICS_V1.0.md).

This wave adds 43 test methods to the earlier 17 gateway tests (60 new methods total). They are authored, not executed. Previous repository inventory + this wave = 176 authored test methods across 16 files by source count. No GitHub Actions workflow was run. No sensor drivers, measured clock sync, calibrated uncertainty, ROS 2, OS telemetry collector, hardware watchdog, HIL or physical test is delivered. All software outputs remain non-actuating; factory and product release remain HOLD.


## Parallel implementation wave extension — provenance, synthetic GT and coverage

- [Model artifact provenance gate](docs/AI_HOME_MODEL_ARTIFACT_PROVENANCE_GATE_V1.0.md): local SHA-256 check; explicit commercial/modification/deployment licence gates; origin/developer/owner-control/hosting fields; CN rejected and unknown held. No weights downloaded or loaded.
- [Synthetic ground-truth contract](docs/AI_HOME_SYNTHETIC_GROUND_TRUTH_CONTRACT_V1.0.md): simulator/version/seed/config hashes, payload SHA-256, coordinate frame and asset rights; rejects human labels, pseudo-labels and manual correction; validates object geometry metadata. Does not generate images.
- [Floor coverage accounting](docs/AI_HOME_FLOOR_COVERAGE_ACCOUNTING_V1.0.md): area-weighted, mission-scoped surveyed-cell coverage; only qualified pose visits count; historical visits within the same mission are retained. Not SLAM or route execution.
- New test methods: 15 model provenance + 15 synthetic GT + 16 coverage = 46. Total added across the two waves: 105; previous source inventory 116 + 105 = 221 methods across 19 test files. Tests NOT RUN.
- No Actions, paid services, model downloads, simulation or physical tests used. Procurement, EVT and manufacturing release remain HOLD.


## Offline verification without GitHub Actions

- Run local standard-library unit tests: `python tools/run_ai_home_offline_tests.py`.
- Count authored test methods without executing: `python tools/count_ai_home_test_inventory.py`.
- See [offline verification instructions](docs/AI_HOME_OFFLINE_VERIFICATION_TOOLS_V1.0.md).
- These tools consume no GitHub Actions minutes. The local runner has been committed but not executed in this session; test execution status remains NOT RUN.


## Sensor calibration and frame transforms

[Sensor calibration/frame transform specification](docs/AI_HOME_SENSOR_CALIBRATION_FRAME_TRANSFORMS_V1.0.md) and `src/pui89_home/calibration.py` add direct rigid-transform record validation, right-handed orthonormal rotation checks, residual/time validity gates and forward/inverse point transforms. This does not estimate calibration, perform camera intrinsics/lens correction or create a ROS TF tree. Fifteen test methods are authored but not executed.


## End-to-end evidence pipeline — 29 Dec 2026

- [AI HOME End-to-End Evidence Pipeline V1.0](docs/AI_HOME_END_TO_END_EVIDENCE_PIPELINE_V1.0.md) composes canonical sensor gateway validation, exact event/evidence source-set matching, gateway-to-evidence calibration/clock-domain binding, externally clock-aligned evidence, conflict assessment and the human-review safety bridge.
- Implementation: `src/pui89_home/evidence_pipeline.py`; tests: `tests/test_ai_home_evidence_pipeline.py` (16 methods authored; 16/16 passed in an isolated GPT-side source-readback harness).
- Any gateway rejection stops the batch before alignment. Missing/extra evidence sources, duplicate source events, calibration/clock-domain mismatch, stale or invalid evidence, clock problems, conflicts and restricted action categories fail closed. Only a corroborated software evidence path can return `REVIEW_REQUIRED`; actuator authority remains false.
- Updated static source inventory: 253 authored test methods across 21 Python test files (250 prior + 3 new regression tests). This is a source count, not an execution or pass count.
- Verification scope: exact branch source/test files were fetched and reconstructed in an isolated GPT-side harness; this was not a byte-for-byte repository checkout or the full 21-file suite. Python compileall passed for the harness. Full repository test execution, ROS 2, sensor drivers, hardware, HIL, simulation and physical tests remain NOT RUN. Product qualification and release remain HOLD.


## Controlled delivery records — 29 December 2026
- [Founder Package Consistency Validator](tools/validate_ai_home_founder_package.py) and [tests](tests/test_ai_home_founder_package.py) — dependency-free structural gate for source files, 32 requirement IDs, 12 qualification domains, retained drive/stop FAIL and unverified power inputs.
- [Founder Package Structural Validation Record](docs/AI_HOME_FOUNDER_PACKAGE_STRUCTURAL_VALIDATION_2026-12-29.md) — read-back structural result and explicit test-execution limitations.
- [Founder Product Requirements Specification — Rev A](docs/AI_HOME_FOUNDER_PRODUCT_REQUIREMENTS_SPEC_REV_A.md) — consolidated product, safety and cybersecurity requirements; all remain proposed until verified.
- [Founder Engineering Input Package — Prototype Rev A](docs/AI_HOME_FOUNDER_ENGINEERING_INPUT_PACKAGE_REV_A.md) — Founder-side work boundary, current known baseline, open engineering inputs, cost-down rules and Main Contractor review/acceptance controls. Companion to the existing RFQ; not a duplicate RFQ or production release.


- [First Prototype Factory RFQ & Turnkey Build Package Rev A](docs/AI_HOME_FIRST_PROTOTYPE_FACTORY_RFQ_AND_BUILD_PACKAGE_REV_A.md) — one accountable prime contractor, one complete prototype, cost-optimised without safety or quality downgrades; RFQ only, not production release.
- [Six-Product GPT Test & Validation Report](docs/PUI89_SIX_PRODUCT_GPT_TEST_VALIDATION_REPORT_2026-12-29.md) — pinned repository refs, test inventory, focused execution evidence and explicit unrun/blocked scope.
- [Six-Product Test Inventory CSV](docs/PUI89_SIX_PRODUCT_TEST_INVENTORY_2026-12-29.csv) — all 195 matched test-named files/assets with repository/ref/commit and current execution status.
