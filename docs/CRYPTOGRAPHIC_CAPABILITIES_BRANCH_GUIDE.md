# Cryptographic Capabilities Branch Guide

**Branch:** `Publication/Cryptographic-Capabilities/v0.1.1`  
**Purpose:** isolated research snapshot for SABNAM mathematics, finite endpoint experiments and cryptanalytic feasibility.  
**Current decision:** Stage 1 complete as an internal NO-GO after corrected endpoint revalidation; Stage 2 blocked; Stage 3 on hold.  
**Security status:** no cryptographic primitive or post-quantum security claim is established.

## Branch boundaries

The branch starts from Alpha commit `9e2561458527710488b8fbc1913f43a93c7a6a08` and incorporates Publication snapshot `f723ed17b3bcf7cd723f46123cf642fbcc4b31e7`.

- Source branches are read-only.
- No pull request, merge or additional branch is part of this work.
- File-level reconciliation is recorded in [source-branch reconciliation](../research/SOURCE_BRANCH_RECONCILIATION.md).
- Exact source commit and blob provenance is recorded in [the source snapshot manifest](../provenance/SOURCE_SNAPSHOT_MANIFEST.json).

## Current operating plan

There are exactly three remaining stages. The sole active roadmap is [THREE_STAGE_REMAINING_PLAN.md](../research/THREE_STAGE_REMAINING_PLAN.md).

1. **Stage 1 — Mathematical Opportunity and Independent Review: COMPLETE, internal NO-GO.** The finite endpoint orientation defect was corrected and the full test/attack campaign passed. External specialist review remains open. See [Stage 1 opportunity audit](../research/STAGE_1_MATHEMATICAL_OPPORTUNITY_AUDIT.md).
2. **Stage 2 — Cryptographic Feasibility and Go/No-Go: BLOCKED.** No candidate exists to formalize or attack. Do not design a primitive or modify the original formula to evade known attacks.
3. **Stage 3 — Final Research Validation and Publication: ON HOLD** pending the next research direction or publication decision. A cryptographic primitive release is not authorized.

The former Stages 1–5 are completed evidence records. Their historical numbers remain for traceability and are not the active remaining roadmap.

## Stage 1 finding

The completed internal audit found the following; the finite endpoint and attack evidence have been revalidated:
- standard SU(2) conjugation is reversible when its propagator is known;
- contact-axis winding is the standard degree of a circle map, and the published one-cycle branch has zero winding;
- local rolling holonomy is path-dependent; the corrected finite endpoint still admits equivalent-preimage reconstruction on the tested families;
- oloid geometry and contact constraints alone do not select a unique SU(2) connection;
- larger state spaces/matrix dimensions have no mechanics-derived hardness scaling law;
- full hybrid contact mechanics remains an open mechanics problem, not a defined cryptographic relation.

This is a bounded negative conclusion about the examined baseline, not a universal impossibility theorem. External specialist review remains outstanding.

## Navigation

| Area | Main contents |
|---|---|
| Active plan and status | `research/THREE_STAGE_REMAINING_PLAN.md`, `research/STAGE_1_MATHEMATICAL_OPPORTUNITY_AUDIT.md`, `research/SECURITY_GATE_STATUS.md` |
| Mathematical foundation | `research/SABNAM_COMPLETE_MATHEMATICAL_REFERENCE.md`, mathematical step documents, contact closure and reduced theory |
| Mechanics implementation | `src/sabnam/`, `tests/`, `examples/` |
| Mechanics-derived holonomy | `src/sabnam/rolling_holonomy.py`, `research/INDEPENDENT_ROLLING_CONNECTION_VERIFICATION_2026-12-07.md` |
| Finite endpoint experiment | `src/sabnam/rolling_path_words.py`, `research/FINITE_ROLLING_PATH_ENCODING_ALPHA.md` |
| Cryptanalytic work | `src/sabnam/crypto_attacks.py`, `src/sabnam/crypto_research.py`, `benchmarks/`, `research/STAGE_5_ADVERSARIAL_CRYPTANALYSIS.md` |
| Publication materials | `paper/`, `docs/ZENODO_RELEASE_CHECKLIST.md` |
| Reproducibility | `.github/workflows/`, `benchmarks/`, `scripts/`, `research/TEST_EXECUTION_REPORT.md` |

## Evidence and claim discipline

Use [the capabilities index](../research/CRYPTOGRAPHIC_CAPABILITIES_INDEX.md), [the documentation map](../research/CRYPTOGRAPHIC_DOCUMENTATION_MAP.md), [the Stage 1 opportunity audit](../research/STAGE_1_MATHEMATICAL_OPPORTUNITY_AUDIT.md) and [the assumptions/security-claims specification](../research/CRYPTOGRAPHIC_ASSUMPTIONS_AND_SECURITY_CLAIMS.md).

- **Derived:** mathematical identities under explicitly stated assumptions.
- **Implemented/tested:** selected code behaviours covered by tests; not equivalent to a theorem.
- **Finite observation:** result for a specified finite alphabet, parameter and search bound.
- **Open:** unproved, unreviewed or not yet tested at meaningful scale.
- **Negative result:** attack or structural weakness that must remain visible.

SU(2) conjugation is efficiently reversible when its propagator is known. Local path dependence is not hardness. The finite endpoint experiments have observed collisions and successful equivalent-preimage reconstruction on reported targets. No security reduction, defensible scalable hardness assumption or demonstrated classical/quantum security exists.

## Working rules

1. Preserve the original formula, derivations and assumptions.
2. Define every symbol and maintain consistent frame/sign conventions.
3. Do not silently choose between conflicting source documents; retain variants and record the working scope.
4. Do not add arbitrary couplings, hidden secrets or replacement equations to evade attacks.
5. Keep cryptographic experiments separate from established mechanics unless a derivation proves the coupling.
6. Preserve unique reports and provenance; consolidate navigation rather than deleting research evidence.
7. Update the active three-stage plan, security status, README and documentation map when the decision changes.
8. Never claim post-quantum security without a precise security game, defensible assumption/reduction, parameter analysis and independent cryptanalysis.
9. Freeze the negative publication record before any later positive research effort; do not rewrite its historical results.
