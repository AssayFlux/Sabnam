# Cryptographic Capabilities Branch Guide

**Branch:** `Publication/Cryptographic-Capabilities/v0.1.1`  
**Purpose:** isolated research snapshot for SABNAM mathematics, finite endpoint experiments and cryptanalytic feasibility.  
**Decision:** foundation preserved; NO-GO for a cryptographic primitive or post-quantum claim.

## 1. Branch boundaries

This is the only writable branch for this task. Alpha and Mathematics Foundation are read-only. No PR, merge or new branch. See [source reconciliation](../research/SOURCE_BRANCH_RECONCILIATION.md) and [source snapshot manifest](../provenance/SOURCE_SNAPSHOT_MANIFEST.json). Provenance snapshots are immutable historical evidence.

## 2. Current result

The mathematical foundation is preserved. The latest positive result proves the specified winding-1 and winding-3 strict point-mode loops homotopic with complete SE(3) endpoint fixed, under the Stage 2 prescribed-control, piecewise-C1, isolated-transversal-switch convention. One-sided translational-velocity corners are permitted; no positive-duration segment interval is used.

This theorem does not classify arbitrary paths containing positive-duration segment intervals, establish globally C1 twist continuity or model force-driven frictional dynamics. The earlier arbitrary-tie segment-flow construction was withdrawn as unjustified. Read the [corrected proof](../research/FULL_HYBRID_CONSTRAINED_HOMOTOPY_CLASSIFICATION.md) and [foundation status](../research/FOUNDATION_STATUS_AND_DOCUMENT_CONTROL.md).

The finite cryptographic candidate remains NO-GO. No one-wayness, scalable hardness, security reduction or PQ capability is established.

## 3. Read order

1. [Root README](../README.md)
2. [Foundation status](../research/FOUNDATION_STATUS_AND_DOCUMENT_CONTROL.md)
3. [Security gate](../research/SECURITY_GATE_STATUS.md)
4. [Three-stage plan](../research/THREE_STAGE_REMAINING_PLAN.md)
5. [Security assumptions](../research/CRYPTOGRAPHIC_ASSUMPTIONS_AND_SECURITY_CLAIMS.md)
6. [Complete mathematical reference](../research/SABNAM_COMPLETE_MATHEMATICAL_REFERENCE.md)
7. [Pairwise homotopy proof](../research/FULL_HYBRID_CONSTRAINED_HOMOTOPY_CLASSIFICATION.md)
8. [Stage 1 audit](../research/STAGE_1_MATHEMATICAL_OPPORTUNITY_AUDIT.md)
9. [Stage 5 cryptanalysis](../research/STAGE_5_ADVERSARIAL_CRYPTANALYSIS.md)
10. [Documentation map](../research/CRYPTOGRAPHIC_DOCUMENTATION_MAP.md)

## 4. Repository layout

| Path | Purpose |
|---|---|
| `research/` | Mathematics, proof audits, security gates, attacks and reproducibility |
| `src/sabnam/` | Mathematical/computational implementation |
| `tests/` | Regression and numerical checks |
| `benchmarks/`, `examples/`, `scripts/` | Experiments and reproduction |
| `docs/` | Branch guide, release checklists and vector figures |
| `paper/` | Manuscript workspace |
| `provenance/` | Historical snapshots and reconciliation |

## 5. Evidence policy

A proof/derivation, implementation test, numerical observation, internal review and open question are different evidence classes. A CI pass does not prove a theorem, novelty, security or post-quantum resistance. Internal independent derivation is not external specialist review.

## 6. Working rules

Preserve the original formula, variables, domains and assumptions. Do not invent replacement equations, arbitrary couplings, hidden keys or unsupported parameters. Keep cryptographic experiments separate from mechanics unless a derivation proves the coupling. Preserve unique derivations, attacks, tests and provenance. Consolidate navigation without rewriting historical reports. No Zenodo deposit or primitive release without explicit authorization.
