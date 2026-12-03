# PUI89 AI Factory Integration — AI HOME

**Integration state:** Proposed integration contract; no dataset/model is approved by this file.

## Product workcell
Privacy-first safety perception for condominium common areas such as lobbies and corridors. No face identification, resident scoring, enforcement or remote camera activation.

## Required data contract
- RGB and depth; thermal only where the sensor and rights are explicitly documented.
- Objects/regions: doors, lifts, glass, reflective surfaces, furniture, temporary obstacles, mobility aids, free space and anonymous person-as-obstacle regions.
- Record building/site ID, camera height, sensor model, calibration, lighting, capture permission, privacy masks and recording session.
- Avoid unnecessary identifiable imagery. Apply privacy masking and access controls before annotation/sharing.

## AI Factory intake
Use PUI89-MOS factory/schemas/resource_manifest.schema.json and the central register at research/resource-acquisition/pui89-huggingface-resource-acquisition-register-2026-12-03.md.

Pipeline: origin/licence/privacy review → pinned local acquisition → hashes → RGB-D alignment and quality QA → privacy masking → object/free-space annotation QA → building/session grouped split → baseline → permitted-site tests.

## Candidate model roles
Detection/grounding for doors and obstacles; segmentation for free space and anonymous obstacle regions; depth estimation/fusion for distance. No face-recognition model or identity embedding is in scope.

## Acceptance evidence
Per-class detection/segmentation metrics; depth MAE and valid-pixel coverage; false alerts/hour; missed obstacle rate; privacy-mask audit; calibration/abstention; latency and offline operation on named hardware.

## PUI89 gates
Non-Chinese origin/control; explicit commercial ML rights; building/site permission and privacy review; free local access; hashes and version lineage. HOLD/REJECT cannot train. No paid services, Actions, deployment or face identification.
