# SABNAM Cryptographic Security Gate Status

**Revalidation update (2026-12-07):** Stage 1 is reopened. The old finite endpoint orientation field used `(cos(theta), sin(theta))` as a quaternion for `theta=2 atan(t)`, encoding a rotation by `2 theta`. It has been replaced by an exact rational SO(3) matrix. Previous finite endpoint attacks and counts are historical pending rerun; do not rely on them as current evidence until the corrected endpoint campaign passes.


**Controlled branch:** `Publication/Cryptographic-Capabilities/v0.1.1`  
**Assessment date:** 2026-12-07  
**Overall decision:** **NO-GO for a cryptographic primitive or post-quantum claim**  
**Stage 1:** COMPLETE — internal negative opportunity assessment; external specialist review open  
**Stage 2:** BLOCKED — no justified candidate  
**Stage 3:** READY for negative-result publication preparation

## 1. Current decision

The current mathematical-opportunity review did not identify a naturally derived, scalable cryptographic problem in the examined SABNAM baseline. The tested finite endpoint candidates also admit equivalent-preimage reconstruction on the documented attack sets.

This branch does not establish a secure encryption scheme, KEM, signature, secure hash, one-way function, formal security reduction, defensible average-case hardness assumption or post-quantum security claim.

This is a bounded negative result about the examined baseline and interfaces. It is not a universal impossibility theorem for every possible future construction derived from SABNAM.

## 2. Stage 1 — mathematical opportunity decision

The full candidate-by-candidate analysis is [STAGE_1_MATHEMATICAL_OPPORTUNITY_AUDIT.md](STAGE_1_MATHEMATICAL_OPPORTUNITY_AUDIT.md).

| Candidate | Mathematical result | Cryptographic decision |
|---|---|---|
| Standard SU(2) conjugation | Standard unitary similarity; reversible when propagator known; closed orientation loop has trivial conjugation holonomy | NO-GO |
| Contact-axis winding | Standard degree of (S^1\to S^1); published one-cycle branch has zero winding; other physical reachability open | NO-GO as crypto |
| Local rolling holonomy | Nonzero local curvature/path dependence; gauge-reduced signature and finite reconstruction attacks documented | NO-GO for current finite map |
| New SU(2) connection | Geometry/contact constraints alone do not select a unique connection | NOT DEFINED |
| Larger matrix/state dimensions | Standard mathematical extensions; no mechanics-derived hardness scaling | NOT JUSTIFIED |
| Full hybrid contact mechanics | Global well-posedness remains open; not a defined cryptographic relation | OUT OF SCOPE |

**Stage 1 outcome:** internal NO-GO for candidate promotion. External mathematical and cryptographic review remains outstanding. The internal audit must not be represented as external peer review.

## 3. Three-stage ledger

| Stage | Status | Decision |
|---|---|---|
| **1 — Mathematical Opportunity and Independent Review** | **COMPLETE — internal negative assessment** | No candidate justified; external review open |
| **2 — Cryptographic Feasibility and Go/No-Go** | **BLOCKED** | No Stage 1 candidate to formalize or attack |
| **3 — Final Research Validation and Publication** | **READY — negative-result preparation** | Prepare mathematical/negative-cryptanalysis release; primitive release not authorized |

The sole active plan is [THREE_STAGE_REMAINING_PLAN.md](THREE_STAGE_REMAINING_PLAN.md).

## 4. Evidence anchors

- [Stage 1 mathematical opportunity audit](STAGE_1_MATHEMATICAL_OPPORTUNITY_AUDIT.md) — six candidate directions and the internal negative decision.
- [Three-stage remaining plan](THREE_STAGE_REMAINING_PLAN.md) — current dependencies and publication tracks.
- [Mathematical assumptions and security claims](CRYPTOGRAPHIC_ASSUMPTIONS_AND_SECURITY_CLAIMS.md) — claim boundaries.
- [Stage 2 global contact/path model](STAGE_2_GLOBAL_CONTACT_PATH_MODEL.md) — prescribed-control kinematic model and limitations.
- [Stage 3 information audit](STAGE_3_INFORMATION_SURVIVING_GAUGE_REDUCTION.md) — information factorization and public leakage.
- [Stage 4 feasibility audit](STAGE_4_PARAMETERIZED_PROBLEM_FEASIBILITY.md) — finite relation, scaling requirements and fixed-alphabet DP bound.
- [Stage 5 adversarial cryptanalysis](STAGE_5_ADVERSARIAL_CRYPTANALYSIS.md) — demonstrated attacks, untested methods and negative decision.
- [Independent rolling-connection verification](INDEPENDENT_ROLLING_CONNECTION_VERIFICATION_2026-12-07.md) — scoped independent derivation and regression evidence.
- [Hybrid contact and coupling completion](HYBRID_CONTACT_AND_COUPLING_COMPLETION.md) — connection underdetermination theorem and mechanics limitations.

## 5. Stage 5 measured attack evidence

The six-control census reports 6, 22, 46 and 70 distinct endpoints for lengths one through four, from 6, 36, 216 and 1,296 words. Gauge-signature reconstruction recovered all 70 distinct length-four endpoints and 88/88 reported longer-path deterministic targets. Generic fixed-alphabet DP reports exact reconstructions for the documented 12-control and 18-control cases.

The quaternion-only meet-in-the-middle routine is not a full rolling-path endpoint attack. Lattice, integer-optimization and SAT/SMT attacks against the complete endpoint are not claimed as successful. Generic Grover query complexity is not a candidate-specific quantum resource estimate.

These results defeat preimage-resistance claims for the tested finite candidates. They do not establish impossibility for every future mechanics-derived family.

## 6. Software validation boundary

The documentation consolidation exact-head CI run [47779054823](https://github.com/AssayFlux/Sabnam/actions/runs/47779054823) passed on commit `2557f2fe5d5b7b16d0ce69a376edede5c58aec40). This validates the configured software tests for that exact documentation commit, not the new Stage 1 report or any cryptographic claim. The current Stage 1 documentation commits require their own exact-head CI run.

Historical mathematical test records:
- Independent local rolling-connection regression: all 271 tests/worked examples on Python 3.10–3.13 at commit `afaca607a4d436ff7b3e00685ae392cbb13622f5`, workflow [47773865782](https://github.com/AssayFlux/Sabnam/actions/runs/47773865782).
- Stage 2 prescribed-control kinematic model: Python 3.10–3.13 at commit `453064dced0ba9d3a6d7d100525d6669e6a056f1`, workflow [47765320681](https://github.com/AssayFlux/Sabnam/actions/runs/47765320681).

CI is software evidence only. It does not prove mathematical correctness, security, novelty, external review or post-quantum resistance.

## 7. Publication decision

Proceed with Stage 3 as a negative-cryptanalysis / mathematical research publication after:
1. freezing an exact source commit;
2. reproducing the bounded attack campaigns and tests;
3. checking the derivations, attack scope and unimplemented-attack disclosures;
4. obtaining external review where feasible;
5. auditing manuscript, references, figures, source provenance, metadata, rights and checksums.

The release must state that no secure primitive or post-quantum capability has been established. A later positive attempt must be a separate research effort and must not rewrite this negative record. Zenodo assigns a DOI only when a record is published; do not invent one.

## 8. Decision rule

Do not begin primitive design on this branch while Stage 2 is blocked. Reopen it only if a future, separately justified mathematical development supplies a scalable candidate that survives independent review. Otherwise the valid publication outcome is the negative mathematical/cryptanalytic result.
