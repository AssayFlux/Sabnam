# Cryptographic Capabilities Branch Guide

**Branch:** `Publication/Cryptographic-Capabilities/v0.1.1`  
**Purpose:** isolated research snapshot for SABNAM mathematics, finite endpoint experiments and cryptanalytic feasibility.  
**Status:** research only; no cryptographic primitive or post-quantum security claim is established.

## Branch boundaries

The branch starts from Alpha commit `9e2561458527710488b8fbc1913f43a93c7a6a08` and incorporates Publication snapshot `f723ed17b3bcf7cd723f46123cf642fbcc4b31e7`.

- Source branches are read-only.
- No pull request, merge or additional branch is part of this work.
- File-level reconciliation is recorded in [source-branch reconciliation](../research/SOURCE_BRANCH_RECONCILIATION.md).
- Exact source commit and blob provenance is recorded in [the source snapshot manifest](../provenance/SOURCE_SNAPSHOT_MANIFEST.json).

## Current operating plan

There are exactly three remaining stages. The sole active roadmap is [THREE_STAGE_REMAINING_PLAN.md](../research/THREE_STAGE_REMAINING_PLAN.md).

1. **Mathematical Opportunity and Independent Review** — investigate only naturally derived structures in the unchanged SABNAM mathematics.
2. **Cryptographic Feasibility and Go/No-Go** — conditional on Stage 1 passing; formalize and attack a justified candidate.
3. **Final Research Validation and Publication** — publish a primitive only after a Stage 2 GO; otherwise publish the mathematical and negative results with explicit limitations.

The former Stages 1–5 are completed evidence records. Former Stage 5 is a negative cryptanalysis assessment, not a passed security gate.

## Navigation

| Area | Main contents |
|---|---|
| Active plan and status | `research/THREE_STAGE_REMAINING_PLAN.md`, `research/CRYPTOGRAPHIC_RESEARCH_MASTERPLAN.md`, `research/SECURITY_GATE_STATUS.md` |
| Mathematical foundation | `research/SABNAM_COMPLETE_MATHEMATICAL_REFERENCE.md`, mathematical step documents, contact closure and reduced theory |
| Mechanics implementation | `src/sabnam/`, `tests/`, `examples/` |
| Mechanics-derived holonomy | `src/sabnam/rolling_holonomy.py`, `research/INDEPENDENT_ROLLING_CONNECTION_VERIFICATION_2026-12-07.md` |
| Finite endpoint experiment | `src/sabnam/rolling_path_words.py`, `research/FINITE_ROLLING_PATH_ENCODING_ALPHA.md` |
| Cryptanalytic work | `src/sabnam/crypto_attacks.py`, `src/sabnam/crypto_research.py`, `benchmarks/`, `research/STAGE_5_ADVERSARIAL_CRYPTANALYSIS.md` |
| Publication materials | `paper/`, `docs/ZENODO_RELEASE_CHECKLIST.md` |
| Reproducibility | `.github/workflows/`, `benchmarks/`, `scripts/`, `research/TEST_EXECUTION_REPORT.md` |

## Evidence and claim discipline

Use [the capabilities index](../research/CRYPTOGRAPHIC_CAPABILITIES_INDEX.md), [the documentation map](../research/CRYPTOGRAPHIC_DOCUMENTATION_MAP.md) and [the assumptions/security-claims specification](../research/CRYPTOGRAPHIC_ASSUMPTIONS_AND_SECURITY_CLAIMS.md).

- **Derived:** mathematical identities under explicitly stated assumptions.
- **Implemented/tested:** selected code behaviours covered by tests; not equivalent to a theorem.
- **Finite observation:** result for a specified finite alphabet, parameter and search bound.
- **Open:** unproved, unreviewed or not yet tested at meaningful scale.
- **Negative result:** attack or structural weakness that must remain visible.

SU(2) conjugation is efficiently reversible when its propagator is known. Local path dependence is not hardness. The finite endpoint experiments have observed collisions and successful equivalent-preimage reconstruction on reported targets. There is no defined cryptosystem, security reduction, concrete security parameter set or demonstrated classical/quantum security.

## Working rules

1. Preserve the original formula, derivations and assumptions.
2. Define every symbol and maintain consistent frame/sign conventions.
3. Do not silently choose between conflicting source documents; retain variants and record the working scope.
4. Do not add arbitrary couplings, hidden secrets or replacement equations to evade attacks.
5. Keep cryptographic experiments separate from established mechanics unless a derivation proves the coupling.
6. Preserve unique reports and provenance; consolidate navigation rather than deleting research evidence.
7. Update the active three-stage plan, security status, README and documentation map when the decision changes.
8. Never claim post-quantum security without a precise security game, defensible assumption/reduction, parameter analysis and independent cryptanalysis.
