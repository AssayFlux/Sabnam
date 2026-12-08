# Cryptographic Documentation Map

**Branch:** `Publication/Cryptographic-Capabilities/v0.1.1` · **Updated:** 2026-12-07  
**Decision:** foundation preserved; NO-GO for a cryptographic primitive or PQ claim.

## 1. Read in this order

| Order | Document | Authority |
|---:|---|---|
| 1 | [Foundation status and document control](FOUNDATION_STATUS_AND_DOCUMENT_CONTROL.md) | Exact theorem scope, result classes and document hierarchy |
| 2 | [Security gate status](SECURITY_GATE_STATUS.md) | Current cryptographic decision |
| 3 | [Three-stage remaining plan](THREE_STAGE_REMAINING_PLAN.md) | Sole active forward plan |
| 4 | [Security assumptions and claims](CRYPTOGRAPHIC_ASSUMPTIONS_AND_SECURITY_CLAIMS.md) | Claim wording |
| 5 | [Full-hybrid constrained homotopy](FULL_HYBRID_CONSTRAINED_HOMOTOPY_CLASSIFICATION.md) | Pairwise winding-1/3 proof and exact endpoint closure |
| 6 | [Stage 2 global contact/path model](STAGE_2_GLOBAL_CONTACT_PATH_MODEL.md) | Admissible path category and switch conventions |
| 7 | [Complete mathematical reference](SABNAM_COMPLETE_MATHEMATICAL_REFERENCE.md) | Definitions and conventions |
| 8 | [Stage 1 opportunity audit](STAGE_1_MATHEMATICAL_OPPORTUNITY_AUDIT.md) | Candidate-by-candidate internal NO-GO |
| 9 | [Stage 5 adversarial cryptanalysis](STAGE_5_ADVERSARIAL_CRYPTANALYSIS.md) | Demonstrated attacks and unimplemented boundaries |
| 10 | [Branch guide](../docs/CRYPTOGRAPHIC_CAPABILITIES_BRANCH_GUIDE.md) | Branch isolation and provenance |

## 2. Primary evidence by topic

| Topic | Primary documents | Code/evidence |
|---|---|---|
| Oloid support geometry/contact | `SABNAM_COMPLETE_MATHEMATICAL_REFERENCE.md`; `MATHEMATICAL_FOUNDATION_CONTACT_CLOSURE.md` | `src/sabnam/geometry.py`; contact tests |
| Local rolling connection | `INDEPENDENT_ROLLING_CONNECTION_VERIFICATION_2026-12-07.md`; `ROLLING_CONNECTION_EQUATION_AUDIT_2026-12-07.md` | `src/sabnam/rolling_holonomy.py`; independent regression |
| Prescribed-control contact model | `STAGE_2_GLOBAL_CONTACT_PATH_MODEL.md` | `src/sabnam/rolling.py`; contact tests |
| Segment orbit/translation | `HYBRID_SEGMENT_STRATUM_ORBIT_AUDIT.md`; `HYBRID_SEGMENT_TRANSLATION_HOLONOMY_AUDIT.md` | `benchmarks/hybrid_segment_orbit_holonomy.py`; translation tests |
| Spinor topology | `HYBRID_CONTINUOUS_SPINOR_LIFT_AUDIT.md`; `HYBRID_SPINOR_PATH_CLASS_AUDIT.md`; `RESTRICTED_HYBRID_HOMOTOPY_AUDIT.md` | `tests/test_hybrid_segment_stratum.py` |
| Pairwise hybrid homotopy | `FULL_HYBRID_CONSTRAINED_HOMOTOPY_CLASSIFICATION.md` | Endpoint-closure audit; `tests/test_hybrid_homotopy_translation_correction.py` |
| Gauge reduction | `STAGE_3_INFORMATION_SURVIVING_GAUGE_REDUCTION.md` | `src/sabnam/rolling_path_attacks.py` |
| Finite encoding/scaling | `FINITE_ROLLING_PATH_ENCODING_ALPHA.md`; `STAGE_4_PARAMETERIZED_PROBLEM_FEASIBILITY.md` | `src/sabnam/rolling_path_words.py` |
| Adversarial reconstruction | `STAGE_5_ADVERSARIAL_CRYPTANALYSIS.md`; `STEP_1_...` through `STEP_8_...` | `src/sabnam/crypto_attacks.py`; `src/sabnam/crypto_research.py` |
| Proof/novelty control | `MATHEMATICAL_PROOF_AUDIT.md`; `PROOF_AND_CLAIM_REGISTER_v0.1.0.md`; `LITERATURE_AND_NOVELTY_AUDIT.md` | Tests and literature |
| Reproducibility | `COMPUTATIONAL_REPRODUCIBILITY.md`; `TEST_EXECUTION_REPORT.md`; `EXPERIMENTAL_VALIDATION_PROTOCOL.md` | benchmarks, scripts, CI |

## 3. Active authority and historical records

Active authorities: root README, foundation status, security gate, three-stage plan, assumptions/claims document and this map.

Primary evidence: mathematical references, proof audits, Stage 2 model, hybrid audits, finite encoding, attack reports, test reports and benchmarks.

Historical/provenance material: Alpha files, former stage reports, dated snapshots and `provenance/`. Preserve their original context. Do not treat them as current instructions or rewrite immutable source snapshots.

Former investigations numbered Stages 1–5 are evidence reports. The active forward plan has three remaining stages.

## 4. Supersession rules

- The pairwise full-hybrid proof supersedes the earlier open endpoint-translation question for this winding-1/3 comparison.
- The old arbitrary-tie positive-duration segment-flow construction was withdrawn as unjustified. The corrected proof uses isolated transversal point-to-point tie crossings and strict point-mode rectangle translation correction.
- Strict point-mode integer winding applies only to homotopies confined to that mode. The explicit full-hybrid pair shows it is not invariant in the documented piecewise-C1 category.
- No classification of paths with positive-duration segment intervals is claimed.
- Supersede only the claim explicitly addressed; preserve historical evidence.

## 5. Figures and branch safety

Retain explanatory vector sources under `docs/figures/` and `paper/figures/`; the root README is text-first. Figures are not proof. Decorative animations and duplicate raster exports are excluded from primary navigation.

All work stays on this branch. Alpha and Mathematics Foundation remain read-only. No PR, merge or new branch. Preserve unique mathematics, attacks, tests, source and provenance; consolidate navigation, not evidence.
