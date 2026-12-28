# PUI89 Six-Product Portfolio Contract Smoke — Rev 1.0

**Date:** 29 December 2026  
**Scope:** six active products only; Shared AI Core remains shared infrastructure, not a seventh product.

## Purpose and boundary

This is a lightweight, dependency-free policy smoke harness. It checks that the portfolio has an explicit bounded authority statement for each product and that an incomplete/unverified evidence record cannot advance beyond HOLD. It does **not** import, execute, or qualify each product's firmware, perception model, CAD, simulator, ROS 2 stack, vehicle controller, or harvesting mechanism. It is not product-level integration, AI accuracy, cybersecurity, physical safety, or regulatory validation.

## Product authority boundaries represented

| Product | Bounded authority | Explicit exclusions |
|---|---|---|
| AI HOME | Human review only | Actuator control; replacing certified alarms; face identification |
| AI NOMAD | User-directed supervised assistance | Autonomous-follow claim; unsupervised mobility; airline approval claim |
| Sentinel | Human-supervised inspection | Hazardous-atmosphere entry; autonomous enforcement; universal all-terrain guarantee |
| AI Global SUV | Driver advisory only | Automatic braking; steering control; propulsion control |
| AI Step-Through Scooter | Rider advisory only | Throttle; steering; braking control |
| Coconut Harvest AI | Human-reviewed decision support | Biological-maturity claim from appearance alone; human-label dependency; unverified cut command |

These are portfolio policy guardrails, not proof that every repository implementation enforces them.

## Evidence-record smoke contract

Required fields: `source_id`, `timestamp`, `provenance`, `quality`, and `human_authority`.

- Missing/non-dictionary record: HOLD.
- Missing or blank identity/provenance: HOLD.
- Quality other than exact `verified`: HOLD.
- Human authority other than literal boolean `true`: HOLD.
- Complete record: `REVIEW_ONLY`, never execution authorization.

The smoke contract uses fixture strings and does not establish that a real sensor, timestamp, hash, calibration, or source is authentic.

## GPT-side execution evidence

- Test file: `tests/test_portfolio_contract_smoke.py`
- Harness: `tools/pui89_portfolio_contract_smoke.py`
- Result: **9 tests passed, 0 failures, 0 errors** in an isolated Python workspace using the same authored harness/test contents.
- No GitHub Actions were run.
- This is a portfolio policy smoke result only. It does not count as a pass for any of the six product repositories or the 12 research topics.

## Remaining execution gates

1. Run each product repository's own tests from an exact checkout, recording commit SHA and raw output.
2. Add repository-specific tests for AI NOMAD and AI Step-Through Scooter where no test inventory was found in this readback.
3. Run Sentinel and Coconut test suites with all source/tool dependencies present; do not infer pass from search excerpts.
4. Run SUV tests from an exact checkout; synthetic HEV/thermal/ride results remain simulations, not vehicle validation.
5. Run AI HOME's complete 21-file Python suite from an exact checkout; the 16/16 evidence pipeline result remains focused-only.
6. Execute all 12 research topic reproducibility, provenance, leakage, synthetic-GT and evaluation gates.
7. Physical tests (E-stop, stopping distance, stability, ingress, battery/electrical, durability, field harvesting and vehicle tests) remain blocked until controlled hardware and safe test facilities exist.

**Release decision:** HOLD. This document does not authorize prototype motion, procurement, manufacturing, field deployment, road use, or customer claims.
