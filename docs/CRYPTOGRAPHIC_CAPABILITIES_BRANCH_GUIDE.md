# Cryptographic Capabilities Branch Guide

**Branch:** `Publication/Cryptographic-Capabilities/v0.1.1`  
**Purpose:** independently organised consolidation of SABNAM's mathematical foundation and cryptography-oriented research.  
**Status:** research snapshot; no cryptographic primitive or post-quantum security claim is established.

## Branch boundaries

The branch starts from Alpha commit `9e2561458527710488b8fbc1913f43a93c7a6a08` and incorporates Publication snapshot `f723ed17b3bcf7cd723f46123cf642fbcc4b31e7`.

- Both source branches are read-only.
- No pull request, merge, or additional branch is part of this operation.
- File-level reconciliation is documented in [SOURCE_BRANCH_RECONCILIATION.md](../research/SOURCE_BRANCH_RECONCILIATION.md).
- Exact source commit and blob provenance is recorded in [SOURCE_SNAPSHOT_MANIFEST.json](../provenance/SOURCE_SNAPSHOT_MANIFEST.json).

## Current operating plan

- [Cryptographic research master plan](../research/CRYPTOGRAPHIC_RESEARCH_MASTERPLAN.md) is the single ordered execution plan.
- [Documentation map](../research/CRYPTOGRAPHIC_DOCUMENTATION_MAP.md) identifies canonical references, evidence and preserved history.
- [Security gate status](../research/SECURITY_GATE_STATUS.md) is the current security decision.
- The fixed finite candidates are not cryptographically secure; preserve their attack reports as negative evidence.

## Navigation

| Area | Main contents |
|---|---|
| Mathematical foundation | `research/SABNAM_COMPLETE_MATHEMATICAL_REFERENCE.md`, mathematical step documents, contact closure, reduced theory, M1–M5 resolution, proof register |
| Mechanics implementation | `src/sabnam/`, `tests/`, `examples/` |
| Mechanics-derived holonomy | `src/sabnam/rolling_holonomy.py`, `research/MECHANICS_DERIVED_ROLLING_CONNECTION_ALPHA.md` |
| Finite endpoint experiment | `src/sabnam/rolling_path_words.py`, `research/FINITE_ROLLING_PATH_ENCODING_ALPHA.md` |
| Cryptographic attack work | `src/sabnam/crypto_attacks.py`, `src/sabnam/crypto_research.py`, `benchmarks/rolling_path_endpoint_attack.py`, `research/FINITE_ENDPOINT_ATTACK_REPORT_ALPHA.md` |
| Security programme | `research/CRYPTOGRAPHY_RESEARCH_PROGRAM_ALPHA.md`, `research/CRYPTOGRAPHY_ATTACK_BASELINES_ALPHA.md`, `research/SECURITY_FOUNDATIONS_AND_MATHEMATICAL_GATES.md` |
| Publication materials | `paper/`, `research/PUBLICATION_FOUNDATION_v0.1.0.md`, plus Publication-only manuscripts and metadata |
| Reproducibility | `.github/workflows/`, `benchmarks/`, `scripts/`, `research/TEST_EXECUTION_REPORT.md` |

## Evidence and claim discipline

Use [CRYPTOGRAPHIC_CAPABILITIES_INDEX.md](../research/CRYPTOGRAPHIC_CAPABILITIES_INDEX.md) as the claim-status map.

- **Established under stated model assumptions:** mathematical identities with derivations and proof records.
- **Implemented/tested:** selected code behaviours verified by tests; not equivalent to a theorem.
- **Finite observation:** result for a specified finite alphabet, parameter and search bound.
- **Open:** unproved, not independently reviewed, or not yet attacked at meaningful scale.
- **Negative result:** an attack or structural weakness that must remain visible.

SU(2) conjugation is efficiently reversible when its propagator is known. The mechanics-derived rolling connection has local path dependence, but path dependence is not hardness. The finite endpoint experiment has observed many-to-one collisions in small exhaustive instances. There is no defined cryptosystem, security reduction, concrete parameter set, or demonstrated classical/quantum security.

## Working rules

1. Preserve equations and assumptions in the mathematical reference documents.
2. Define every symbol at first use and maintain consistent conventions.
3. Do not silently choose between conflicting source documents; preserve variants and record the working copy.
4. Keep cryptographic experiments separate from established mechanics unless a derivation proves the coupling.
5. Update tests, benchmarks, claim register, notebook, changelog and this index with every implementation or claim change.
6. Never label the project post-quantum secure without a precise security game, defensible assumption or reduction, parameter analysis, and independent cryptanalysis.
