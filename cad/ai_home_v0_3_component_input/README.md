# AI HOME controlled component-input package (Rev0.3)

**Purpose:** receive traceable, reviewable source inputs for a future native product assembly. This is an input contract and blank template set, not a component selection, CAD assembly, supplier approval, or manufacturing release.

## Related research and supplier-engagement records

- `COMPONENT_SELECTION_SCREENING.md` — initial sourced candidate screening and mass-based rejection.
- `COMPONENT_CANDIDATE_RESEARCH_ADDENDUM.md` — additional manufacturer-source candidates; all are research-only/HOLD.
- `FACTORY_PRIME_CONTRACTOR_EVIDENCE_REQUEST.md` — draft no-cost information request for a single accountable prime contractor, real MPN/CAD intake, Non-China provenance and engineering evidence. It is not an RFQ or authorization to purchase/fabricate.
- `FACTORY_PRIME_CONTRACTOR_SHORTLIST.md` — expanded Thailand qualification shortlist: Fullstack Robotics/GMR as robotics-prime candidates, Maxwell Innovation as manufacturing-prime candidate, with MMI/NKE/MHI/UniBot as secondary alternatives. China-linked routes are explicitly excluded. No candidate is approved or contacted.

## Required package structure

- `component_register.csv`: one row per physical part / unique manufacturer part number and revision.
- `interface_register.csv`: one row per mating/interface definition between two registered components.
- `evidence_register.csv`: one row per primary-source document supporting component, provenance, ownership, dimensions, or interface claims.
- `evidence/`: copy the original documents here without editing; preserve issuer, document number, revision, and date.
- `cad/native/`: native editable CAD source files (e.g. FreeCAD FCStd or supplier-native CAD).
- `cad/neutral/`: STEP files corresponding to the native sources.
- `manifest.json`: package identity and revision metadata.

## Submission rules

1. Use real manufacturer part numbers and actual selected physical parts. No subsystem placeholders, estimated dimensions, invented mass, or assumed country of origin.
2. Record component dimensions in millimetres and mass in grams, with source document references. Record datums and mating-interface dimensions/tolerances explicitly.
3. Include both native editable CAD and neutral STEP for each component. Keep each part file separate; assemblies are not substituted for per-part geometry.
4. Place all referenced files inside this package. Use relative paths; absolute paths and parent-directory traversal are rejected.
5. Compute SHA-256 from the exact submitted bytes. The validator recomputes hashes. Do not copy a hash from a datasheet or a previous revision.
6. Evidence must be original primary-source material from the manufacturer, legal registry, accredited test body, or other issuer appropriate to the claim. A URL or a field saying `NON_CHINA_VERIFIED` is not proof.
7. Unknown COO, ownership/control, manufacturing site, sub-tier origin, or material/process provenance remains HOLD. China-origin or China-controlled items are excluded by PUI89 sourcing policy.
8. Every mating interface needs both component IDs, interface type, datum definition, dimensions, tolerances, and supporting evidence.
9. Every evidence record's `subject_id` must resolve to exactly the component or interface it supports. A component may reference only evidence records whose `subject_id` equals its `component_id`; an interface may reference only records whose `subject_id` equals its `interface_id`. Cross-linking evidence between different parts/interfaces is blocked.
10. Increment package revision when any source file or record changes. Never overwrite evidence silently; retain the superseded revision with its own manifest and hashes.

## Validate

Run with Python 3.11+ and no third-party dependencies:

```bash
python cad/ai_home_v0_3_component_input/validate_component_package.py --package cad/ai_home_v0_3_component_input
python -m unittest tests.test_component_input_package -v
```

Exit codes: `0` = structurally complete input package ready for independent engineering review; `2` = incomplete package / HOLD; `3` = malformed input or schema error.

**Important limitation:** a structurally complete package is not a verified product assembly. The validator checks records, path containment, file existence, file hashes, and cross-references. It does not authenticate supplier documents, independently establish COO/ownership, inspect CAD geometry, verify dimensions against a physical part, perform exact-solid interference, FEA, electrical/safety testing, or authorize procurement/fabrication/energization/EVT. All engineering gates remain controlled by the integrated release-gate matrix.
