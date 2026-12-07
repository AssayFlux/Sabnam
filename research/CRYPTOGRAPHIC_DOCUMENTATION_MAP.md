# Cryptographic Documentation Map

**Controlled branch:** `Publication/Cryptographic-Capabilities/v0.1.1`  
**Last reviewed:** 2026-12-07  
**Active roadmap:** three remaining stages only  
**Preservation rule:** navigation may be consolidated; unique derivations, attacks, tests and provenance are retained.

## Read these first

| Order | Document | Authority |
|---:|---|---|
| 1 | [Three-stage remaining plan](THREE_STAGE_REMAINING_PLAN.md) | Sole active forward roadmap |
| 2 | [Security gate status](SECURITY_GATE_STATUS.md) | Current NO-GO decision and evidence ledger |
| 3 | [Mathematical assumptions and security claims](CRYPTOGRAPHIC_ASSUMPTIONS_AND_SECURITY_CLAIMS.md) | Controlling assumptions, limitations and permitted claims |
| 4 | [Cryptographic research master plan](CRYPTOGRAPHIC_RESEARCH_MASTERPLAN.md) | Completed-foundation summary and pointer to the three-stage plan |
| 5 | [Cryptographic capabilities index](CRYPTOGRAPHIC_CAPABILITIES_INDEX.md) | Claim-to-evidence index |
| 6 | [Stage 5 adversarial cryptanalysis](STAGE_5_ADVERSARIAL_CRYPTANALYSIS.md) | Consolidated negative attack assessment |
| 7 | [Complete mathematical reference](SABNAM_COMPLETE_MATHEMATICAL_REFERENCE.md) | Mathematical definitions and conventions |
| 8 | [Branch guide](../docs/CRYPTOGRAPHIC_CAPABILITIES_BRANCH_GUIDE.md) | Branch isolation, provenance and repository layout |

## Completed foundation records

These historical stage numbers identify completed evidence reports. They are not additional remaining milestones.

| Historical record | Primary document |
|---|---|
| Local independent equation verification | [Independent rolling-connection verification](INDEPENDENT_ROLLING_CONNECTION_VERIFICATION_2026-12-07.md) |
| Prescribed-control global contact/path model | [Stage 2 global contact/path model](STAGE_2_GLOBAL_CONTACT_PATH_MODEL.md) |
| Gauge reduction and surviving endpoint information | [Stage 3 information audit](STAGE_3_INFORMATION_SURVIVING_GAUGE_REDUCTION.md) |
| Finite relation and parameterized feasibility | [Stage 4 feasibility audit](STAGE_4_PARAMETERIZED_PROBLEM_FEASIBILITY.md) |
| Adversarial cryptanalysis | [Stage 5 negative assessment](STAGE_5_ADVERSARIAL_CRYPTANALYSIS.md) |

## Canonical research areas

| Area | Primary evidence | Implementation / tests |
|---|---|---|
| Oloid geometry and contact | `SABNAM_COMPLETE_MATHEMATICAL_REFERENCE.md`, `STAGE_2_GLOBAL_CONTACT_PATH_MODEL.md`, `MATHEMATICAL_FOUNDATION_CONTACT_CLOSURE.md` | `src/sabnam/geometry.py`, `src/sabnam/rolling.py`, contact tests |
| Algebra and matrix transport | `MATHEMATICAL_STEP_2_ALGEBRA_AND_ACTION.md`, `MATHEMATICAL_STEP_3_DYNAMICS_REVERSIBILITY_INVARIANTS.md` | `src/sabnam/algebra.py`, `src/sabnam/transport.py`, `tests/test_algebra_transport.py` |
| Local rolling connection | `INDEPENDENT_ROLLING_CONNECTION_VERIFICATION_2026-12-07.md`, `ROLLING_CONNECTION_EQUATION_AUDIT_2026-12-07.md` | `src/sabnam/rolling_holonomy.py`, `tests/test_rolling_connection_independent.py` |
| Finite endpoint and scaling | `FINITE_ROLLING_PATH_ENCODING_ALPHA.md`, `STAGE_4_PARAMETERIZED_PROBLEM_FEASIBILITY.md` | `src/sabnam/rolling_path_words.py`, `tests/test_rolling_path_words.py` |
| Gauge reduction and leakage | `STAGE_3_INFORMATION_SURVIVING_GAUGE_REDUCTION.md`, `STEP_5_GAUGE_REDUCTION.md` | `src/sabnam/rolling_path_attacks.py` |
| Attack campaigns | `STAGE_5_ADVERSARIAL_CRYPTANALYSIS.md`, `STEP_1_ATTACK_CAMPAIGN_REPORT.md` through `STEP_8_GENERIC_DP_PREIMAGE_ATTACK.md` | `src/sabnam/crypto_attacks.py`, `src/sabnam/crypto_research.py`, `benchmarks/rolling_path_*` |
| Proofs and claim control | `MATHEMATICAL_PROOF_AUDIT.md`, `PROOF_AND_CLAIM_REGISTER_v0.1.0.md`, `LITERATURE_AND_NOVELTY_AUDIT.md` | `tests/`, proof and claim records |
| Reproducibility | `COMPUTATIONAL_REPRODUCIBILITY.md`, `TEST_EXECUTION_REPORT.md`, `EXPERIMENTAL_VALIDATION_PROTOCOL.md` | `benchmarks/`, `scripts/`, `.github/workflows/` |
| Figures and visual assets | `docs/figures/cryptography/`, `docs/figures/oloid/` | SVG sources, GIFs and figure guides |

## Historical and inherited material

Files named `*_ALPHA.md`, older dated audits, former programme plans and provenance snapshots are retained when they record distinct source history, assumptions, implementation traces or attack evidence. They are not active roadmap authorities. The former Alpha research programme and source-publication snapshots are provenance/evidence material, not instructions to edit those branches.

The eight-gate completion dossier is explicitly historical and relates to a different mechanics programme. It is not part of the three-stage cryptographic roadmap.

## Repository cleanup decision

No unique mathematical derivation, attack report, test, figure source, historical source snapshot or provenance record is designated for deletion in this documentation pass. Removing these would erase auditability rather than improve clarity. Redundant forward-roadmap navigation has instead been consolidated into one three-stage plan, one master-plan summary, one security status and this map. Review this map before adding another index or summary document.
