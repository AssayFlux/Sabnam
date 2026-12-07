# Cryptographic Documentation Map

**Controlled branch:** `Publication/Cryptographic-Capabilities/v0.1.1`  
**Last reviewed:** 2026-12-07  
**Rule:** this map reorganizes navigation; historical evidence and provenance remain preserved.

## Read these first

| 0 | [Mathematical assumptions and security claims](CRYPTOGRAPHIC_ASSUMPTIONS_AND_SECURITY_CLAIMS.md) | Controlling statement of assumptions, known weaknesses and prohibited security claims |
| 0.25 | [Stage 2 global contact and admissible path model](STAGE_2_GLOBAL_CONTACT_PATH_MODEL.md) | Passed prescribed-control kinematic path model, support-mode transitions, covariance and test evidence |
| 0.5 | [Independent rolling-connection verification](INDEPENDENT_ROLLING_CONNECTION_VERIFICATION_2026-12-07.md) | Completed local support-branch, coefficient, gauge, curvature, holonomy and coordinate-edge derivation |
| 0.9 | [Stage 3 information surviving gauge reduction](STAGE_3_INFORMATION_SURVIVING_GAUGE_REDUCTION.md) | Exact local endpoint information map, equivalence classes, rank bound and leakage inventory |
| 1.0 | [Stage 4 parameterized finite-problem feasibility](STAGE_4_PARAMETERIZED_PROBLEM_FEASIBILITY.md) | Current finite inversion relation, parameterization requirements, fixed-alphabet DP upper bound and NO-GO decision |\n| 1.1 | [Stage 5 adversarial cryptanalysis](STAGE_5_ADVERSARIAL_CRYPTANALYSIS.md) | Consolidated classical attacks, MITM scope boundary, generic Grover baseline, untested methods and negative exit decision |
| 0.75 | [Rolling-connection equation audit](ROLLING_CONNECTION_EQUATION_AUDIT_2026-12-07.md) | Scope, verification record and remaining external-review boundary |

| Order | Document | Purpose |
|---:|---|---|
| 1 | [Master plan](CRYPTOGRAPHIC_RESEARCH_MASTERPLAN.md) | Ordered work, exit gates and execution log |
| 2 | [Security gate status](SECURITY_GATE_STATUS.md) | Current GO/NO-GO decision and evidence |
| 3 | [Capabilities index](CRYPTOGRAPHIC_CAPABILITIES_INDEX.md) | Claim-to-source map |
| 4 | [Mathematical reference](SABNAM_COMPLETE_MATHEMATICAL_REFERENCE.md) | Controlling mathematical definitions |
| 5 | [Branch guide](../docs/CRYPTOGRAPHIC_CAPABILITIES_BRANCH_GUIDE.md) | Branch boundaries and navigation |

## Canonical research areas

| Area | Primary documents | Implementation / evidence |
|---|---|---|
| Geometry and contact mechanics | `STAGE_2_GLOBAL_CONTACT_PATH_MODEL.md`, `SABNAM_COMPLETE_MATHEMATICAL_REFERENCE.md`, `MATHEMATICAL_FOUNDATION_CONTACT_CLOSURE.md`, `REGULARIZED_CONTACT_MODEL_AND_WELLPOSEDNESS.md` | `src/sabnam/geometry.py`, contact and dynamics tests |
| Algebra and transport | `MATHEMATICAL_STEP_2_ALGEBRA_AND_ACTION.md`, `MATHEMATICAL_STEP_3_DYNAMICS_REVERSIBILITY_INVARIANTS.md` | `src/sabnam/algebra.py`, `src/sabnam/transport.py`, `tests/test_algebra_transport.py` |
| Local rolling connection | `INDEPENDENT_ROLLING_CONNECTION_VERIFICATION_2026-12-07.md`, `ROLLING_CONNECTION_EQUATION_AUDIT_2026-12-07.md`, `MECHANICS_DERIVED_ROLLING_CONNECTION_ALPHA.md` | `src/sabnam/rolling_holonomy.py`, `tests/test_rolling_connection_independent.py` |
| Parameterized problem and scaling | `STAGE_4_PARAMETERIZED_PROBLEM_FEASIBILITY.md`, `STAGE_5_ADVERSARIAL_CRYPTANALYSIS.md`, `FINITE_ROLLING_PATH_ENCODING_ALPHA.md`, `STEP_8_GENERIC_DP_PREIMAGE_ATTACK.md` | `src/sabnam/rolling_path_words.py`, `src/sabnam/rolling_path_attacks.py` |
| Gauge reduction and information leakage | `STAGE_3_INFORMATION_SURVIVING_GAUGE_REDUCTION.md`, `STEP_5_GAUGE_REDUCTION.md` | `src/sabnam/rolling_path_words.py`, `src/sabnam/rolling_path_attacks.py`, `tests/test_rolling_path_words.py` |
| Finite endpoint definition | `FINITE_ROLLING_PATH_ENCODING_ALPHA.md`, `QUATERNION_WORD_EXPERIMENT_ALPHA.md` | `src/sabnam/rolling_path_words.py` |
| Attack baselines | `CRYPTOGRAPHY_ATTACK_BASELINES_ALPHA.md`, `FINITE_ENDPOINT_ATTACK_REPORT_ALPHA.md`, `STEP_1_ATTACK_CAMPAIGN_REPORT.md` | `src/sabnam/crypto_attacks.py`, `src/sabnam/crypto_research.py` |
| Reconstruction attacks | `STEP_2_STATE_AWARE_ATTACK.md` through `STEP_8_GENERIC_DP_PREIMAGE_ATTACK.md` | `src/sabnam/rolling_path_attacks.py`, `benchmarks/rolling_path_*attack.py` |
| Proof and claim control | `MATHEMATICAL_PROOF_AUDIT.md`, `PROOF_AND_CLAIM_REGISTER_v0.1.0.md`, `LITERATURE_AND_NOVELTY_AUDIT.md` | `tests/`, proof/claim traceability |
| Reproducibility | `COMPUTATIONAL_REPRODUCIBILITY.md`, `TEST_EXECUTION_REPORT.md`, `EXPERIMENTAL_VALIDATION_PROTOCOL.md` | `benchmarks/`, `.github/workflows/` |
| Publication / archive | `PUBLICATION_FOUNDATION_v0.1.0.md`, `PUBLICATION_READINESS_ASSESSMENT.md` | `paper/`, `provenance/`, `docs/ZENODO_RELEASE_CHECKLIST.md` |

## Stage 5 synthesis\n\nThe [Stage 5 adversarial cryptanalysis report](STAGE_5_ADVERSARIAL_CRYPTANALYSIS.md) is the current synthesis across the eight historical attack reports. It does not replace or delete those reports; it records what is demonstrated, what is not implemented, the quantum-query boundary and why the security exit gate remains failed.\n\n## Step reports: preserve as immutable research history

The eight step reports are not obsolete duplicates. They record successive attack designs, assumptions, benchmark bounds and measured results. Read them in order:

1. [Step 1 — Attack campaign](STEP_1_ATTACK_CAMPAIGN_REPORT.md)
2. [Step 2 — State-aware reconstruction](STEP_2_STATE_AWARE_ATTACK.md)
3. [Step 3 — DP scaling](STEP_3_DP_SCALING.md)
4. [Step 4 — Flat-direction reduction](STEP_4_FLAT_DIRECTION_REDUCTION.md)
5. [Step 5 — Gauge reduction](STEP_5_GAUGE_REDUCTION.md)
6. [Step 6 — Gauge-signature reconstruction](STEP_6_GAUGE_SIGNATURE_RECONSTRUCTION.md)
7. [Step 7 — Reconstruction scaling](STEP_7_RECONSTRUCTION_SCALING.md)
8. [Step 8 — Generic fixed-alphabet DP attack](STEP_8_GENERIC_DP_PREIMAGE_ATTACK.md)

## Historical and source-provenance material

- `provenance/source-alpha/` preserves source versions from Alpha.
- `provenance/source-publication-v0.1.0/` preserves Publication-only or differing source versions.
- `THREE_BRANCH_DEEP_AUDIT_v0.1.1.md` and `SOURCE_BRANCH_RECONCILIATION.md` record consolidation provenance.
- Dated repository audits, release audits and prior test reports are historical snapshots. They must not be silently rewritten to appear current.
- Alpha roadmap/programme copies inside this branch are source snapshots, not authority for work outside this branch.

## Superseded / duplicate policy

No mathematical derivation, attack report, test evidence, source snapshot or release-provenance file is designated for deletion in this pass. Similar-looking files often have different dates, assumptions or source provenance. Where a newer document supersedes an older status statement, this map and the master plan identify the current authority; the older file remains historical evidence.

A file may be deleted only after confirming that it is an exact duplicate, has no unique evidence or provenance, is not referenced by code/CI/manuscripts, and its removal is recorded. No such deletion is justified by filename similarity alone.
