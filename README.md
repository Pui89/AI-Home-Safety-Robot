# PUI89 AI HOME — Condo Common-Area Safety Awareness Robot

**ภาษาไทย:** [อ่าน README ภาษาไทย](README.th.md)

**A privacy-first four-wheel indoor awareness robot for authorised condominium common areas, with human-reviewed local alerts.**

[English project page](https://pui89.github.io/home.html) · [ภาษาไทย](https://pui89.github.io/home-th.html) · [PUI89 portfolio](https://pui89.github.io/)

![PUI89 AI HOME compact indoor assistant robot concept](docs/images/ai-home-compact-four-wheel.svg)

*Concept illustration only. It is not evidence of a built or validated robot.*

## Image, data and licensing evidence\n\nReal-world reference images, concept artwork, datasets, models and sensor resources must be distinguished. For every asset, preserve the exact source page, creator, file URL, licence version, commercial-use and ML/derivative permissions, attribution, access date and modification history. Public availability or free download does not establish commercial ML rights. If any right is unclear, do not ingest, train on or publish the asset.\n\n## What this product is

PUI89 AI HOME is designed **only for authorised shared condominium spaces**, such as lobbies, corridors, entrances, lift lobbies and other building common areas approved by the property owner or manager. It supports awareness of selected environmental and mobility hazards and presents understandable information for human review. It is not a household-surveillance robot, a security-enforcement system or an emergency-response replacement.

**Intended users:** authorised building operators, property managers, residents and on-site staff using approved common-area services.

## Product-specific functions

- Compact four-wheel indoor form for approved condominium common areas.
- Observe only approved common-area scenes and selected, appropriately instrumented environmental conditions.
- Detect and report configured obstacles or environmental events only within the validated sensor scope.
- Present local status and human-reviewed alerts; preserve minimal event context for authorised review.
- Respect site permission, privacy notices, retention limits and the limits of each installed and calibrated sensor.

## Privacy and operating boundaries

- **No operation inside private condominium units or private rooms.**
- **No face recognition, identity matching, resident profiling, emotion inference or behavioural scoring.**
- **No resident tracking, access-code capture, security enforcement or automated action against people.**
- No remote camera activation; camera operation must remain locally visible and subject to the approved physical privacy controls.
- Capture and retention require property-owner approval, appropriate notice and a documented privacy/retention process.

## Physical design constraints

- Complete robot mass target: **TBD pending an approved component-level mass budget**.
- Do not infer a prototype mass or payload; include battery and all installed hardware when the target is formally approved.

## What is not established

- No physical robot or integrated live sensor suite is established.
- No validated obstacle/hazard detection accuracy, continuous monitoring reliability or emergency-response guarantee is claimed.
- AI HOME does **not** replace certified smoke, fire, carbon-monoxide, gas, electrical or water-protection devices. Those remain independent and primary.
- AI observations are advisory and require human interpretation for consequential decisions.

## Current development status

**Implemented — early software foundations.** This does not mean a complete robot or validated common-area safety system exists.

**Next evidence gate:** obtain written permission for a specific condominium common-area pilot; approve the privacy notice, camera placement, retention/deletion rules and safety requirements; then test software and selected sensors separately under controlled conditions.

## Product documentation\n\n- [Product-specific requirements](docs/PRODUCT_REQUIREMENTS.md)\n- [MVP specification](docs/MVP_PRODUCT_SPECIFICATION.md)\n- [Internal layout and mass budget](docs/AI_HOME_INTERNAL_LAYOUT_AND_MASS_BUDGET.md)\n- [Sensor integration specification](docs/SENSOR_INTEGRATION_SPECIFICATION.md)\n- [Test and validation plan](docs/TEST_AND_VALIDATION_PLAN.md)

- [Product requirements](docs/PRODUCT_REQUIREMENTS.md)
- [MVP product specification](docs/MVP_PRODUCT_SPECIFICATION.md)
- [Internal layout and mass budget](docs/AI_HOME_INTERNAL_LAYOUT_AND_MASS_BUDGET.md)
- [Sensor integration specification](docs/SENSOR_INTEGRATION_SPECIFICATION.md)
- [Test and validation plan](docs/TEST_AND_VALIDATION_PLAN.md)

## Shared PUI89 engineering

Cross-product architecture, evidence contracts, safety, privacy, security, recovery, device interaction and localization requirements are maintained in the [PUI89 Shared AI Core](https://github.com/Pui89/PUI89-Shared-AI-Core). This README defines AI HOME's specific authorised common-area scope.

Current maturity labels follow the [PUI89 Portfolio Alignment Register](https://github.com/Pui89/Pui89.github.io/blob/main/docs/PUI89_PORTFOLIO_ALIGNMENT_REGISTER_2026-11-18.md) and [Evidence-Based Development Maturity Standard](https://github.com/Pui89/Pui89.github.io/blob/main/docs/PUI89_DEVELOPMENT_STAGE_STANDARD.md).
