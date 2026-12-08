# Historical cryptanalysis baselines

**Destination:** `Publication/Novel-Theorem/v0.1.2`  
**Source snapshot:** Alpha at `26d10410c1a5a51f8ca1a58b8d2a1ba42921ed1f` — [historical source](https://github.com/AssayFlux/Sabnam/blob/Alpha/research/CRYPTOGRAPHY_ATTACK_BASELINES_ALPHA.md)  
**Status:** freshly reconciled control note; historical source is unchanged

## Purpose

This note indexes attack experiments against bounded finite encodings. Such experiments provide negative evidence about the tested families, not a security assessment of an accepted primitive.

## Current interpretation

Endpoint serialization changed during the historical work. Earlier 168-byte/seven-field results must not be reused for the corrected 12-field/288-byte representation without rerunning every attack against the exact commit.

## Controlling records

- [Theorem research plan](../THEOREM_RESEARCH_PLAN.md)
- [Formula ledger](theorem/FORMULA_LEDGER.md)
- [Pending work register](theorem/PENDING_WORK_REGISTER.md)
- [Three-branch audit](../docs/BRANCH_AUDIT_2026-12-08.md)

This note supersedes inherited branch-governance wording on the theorem branch. The frozen Alpha source remains available at the link above.