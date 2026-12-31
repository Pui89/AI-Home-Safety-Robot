# AI HOME controlled component-input package — internal Phase 1 template

**Status: INTERNAL ONLY / EMPTY TEMPLATE / HOLD.** This package is for zero-cost internal preparation and later evidence intake only. It is not a component selection, supplier approval, engineering PASS, RFQ, purchase authorization, prototype instruction, or manufacturing release.

## Phase 1 restrictions

- No factory, supplier, distributor, engineering-service or laboratory contact, including capability or price enquiries.
- No RFQ, NDA, CAD/BOM/source disclosure, quotation request, purchase, deposit, paid engineering, prototype fabrication, battery assembly, charging, energising, powered movement or EVT.
- Do not place guessed or inferred component data into the registers. Unknown, conflicting or unauthenticated origin/control remains HOLD.
- Exclude China-origin and China-controlled components, suppliers and relevant sub-tier dependencies. Unknown COO, actual manufacturing site, ownership/control or sub-tier provenance is HOLD.
- The template may be populated only from public primary-source research already available or evidence legitimately held by PUI89. No external request is authorised.

## Package structure

- `component_register.csv`: one row per physical component and exact manufacturer MPN/revision.
- `interface_register.csv`: one row per mating interface between two registered components.
- `evidence_register.csv`: one row per source document supporting a component or interface claim.
- `evidence/`: original source files, when lawfully available.
- `cad/native/`: native editable component CAD.
- `cad/neutral/`: matching STEP files.
- `manifest.json`: package identity, units and non-authorisation flag.

## Validation

Run using Python 3.11+ and the standard library only:

```bash
python cad/ai_home_v0_3_component_input/validate_component_package.py --package cad/ai_home_v0_3_component_input
python -m unittest discover -s tests -p "test_component_input_package.py" -v
```

Exit codes: `0` = structurally complete and ready for independent engineering review only; `2` = HOLD; `3` = malformed input/schema error.

The validator checks required fields, references, file paths, file existence, SHA-256 byte integrity, dimensions/tolerance schema, exact MPN duplication and declared COO/control assertions. It does **not** authenticate issuers, prove origin/ownership, inspect physical parts, validate CAD geometry, perform FEA, test electrical/safety performance, or authorise procurement or fabrication. A syntactically complete package is not an engineering PASS.
