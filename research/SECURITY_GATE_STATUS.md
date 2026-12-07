# SABNAM Cryptographic Security Gate Status

**Revalidation complete (2026-12-07):** The old quaternion orientation encoded twice the declared Euler angle. It has been replaced by an exact rational SO(3) matrix. The corrected 12-field/288-byte endpoint passed all 271 tests on Python 3.10–3.13 and the full attack campaign. See [orientation endpoint correction and revalidation](ORIENTATION_ENDPOINT_CORRECTION_AND_REVALIDATION.md).


**Controlled branch:** `Publication/Cryptographic-Capabilities/v0.1.1`  
**Assessment date:** 2026-12-07  
**Overall decision:** **NO-GO for a cryptographic primitive or post-quantum claim**  
**Stage 1:** COMPLETE — internal NO-GO after corrected endpoint revalidation  
**Stage 2:** BLOCKED — no justified candidate  
**Stage 3:** ON HOLD — user-directed continuation / publication decision pending

## 1. Current decision

The corrected endpoint now faithfully encodes the declared Euler rotation, but the current finite candidate still admits equivalent-preimage reconstruction on the tested families. No naturally derived scalable cryptographic problem has been justified.

This branch does not establish a secure encryption scheme, KEM, signature, secure hash, one-way function, formal security reduction, defensible average-case hardness assumption or post-quantum security claim.

This remains a bounded internal assessment, not a universal impossibility theorem. External mathematical and cryptographic review remains outstanding.

## 2. Stage 1 — mathematical opportunity decision

The full candidate-by-candidate analysis is [STAGE_1_MATHEMATICAL_OPPORTUNITY_AUDIT.md](STAGE_1_MATHEMATICAL_OPPORTUNITY_AUDIT.md).

| Candidate | Mathematical result | Cryptographic decision |
|---|---|---|
| Standard SU(2) conjugation | Standard unitary similarity; reversible when propagator known; closed orientation loop has trivial conjugation holonomy | NO-GO |
| Contact-axis winding | Standard degree of (S^1\to S^1); published one-cycle branch has zero winding; other physical reachability open | NO-GO as crypto |
| Local rolling holonomy | Nonzero local curvature/path dependence; corrected finite endpoint attacks still reconstruct equivalent preimages on tested families | NO-GO for current finite map |
| New SU(2) connection | Geometry/contact constraints alone do not select a unique connection | NOT DEFINED |
| Larger matrix/state dimensions | Standard mathematical extensions; no mechanics-derived hardness scaling | NOT JUSTIFIED |
| Hybrid point/segment path family | Exact segment orbit and translation, local grazing switches, and a Z2 spinor path-class collision derived; global multi-switch classification and force-driven dynamics remain open; no hard security game | NOT A CRYPTO CANDIDATE |

**Stage 1 outcome:** COMPLETE — internal NO-GO for candidate promotion after corrected endpoint validation. No candidate is promoted to Stage 2. External mathematical and cryptographic review remains outstanding. The internal audit must not be represented as external peer review.

## 2B. Hybrid spinor path-class result

The hybrid path family admits a closed point-contact 2pi spin loop with identity SE(3) endpoint and fundamental spinor lift -I. Composing it with a local grazing excursion produces identical SE(3) endpoints with opposite spinor signs. The direct SU(2) lift API can retain the sign, but adjoint matrix conjugation erases it; the contact-pose set has fundamental group Z2 with both classes represented by admissible hybrid loops; this is not a cryptographic hardness basis. This does not change Stage 1's NO-GO or unblock Stage 2. See [HYBRID_SPINOR_PATH_CLASS_AUDIT.md](HYBRID_SPINOR_PATH_CLASS_AUDIT.md).

## 2C. Continuous SU(2) lift across hybrid switches

The covering-space path-lifting theorem guarantees a unique continuous SU(2) lift for every continuous orientation path once its initial lift is fixed; point/segment switches do not create a sign reset. The existing adjoint-only output quotients by the centre {+I,-I}, hence factors through SO(3). For unrestricted continuous paths in the contact-pose manifold, the complete pose endpoints plus the spinor sheet classify the two ordinary homotopy classes; finer no-slip-constrained homotopy remains open. This is a mathematical representation boundary, not a security mechanism. See [HYBRID_CONTINUOUS_SPINOR_LIFT_AUDIT.md](HYBRID_CONTINUOUS_SPINOR_LIFT_AUDIT.md). Stage gates remain unchanged.

## 2D. Restricted point-mode winding result

Within the strict \(C_1\) point-mode orientation domain, the path space has an integer \(SO(2)\)-fibre winding invariant. One- and three-turn no-slip loops have the same pose endpoint and SU(2) endpoint but distinct winding if homotopies are confined to that mode. Whether this invariant survives full hybrid tie-crossing no-slip homotopy is unresolved. It is public/topological and not a hardness basis; security gates remain unchanged. See [RESTRICTED_HYBRID_HOMOTOPY_AUDIT.md](RESTRICTED_HYBRID_HOMOTOPY_AUDIT.md).

## 2A. Later positive mechanics result

The segment-contact tie stratum has a periodic no-slip orbit with exact normalized period \(2\sqrt2 K(-1/8)\). Its translational holonomy is phase-invariant along the same horizontal lift and scales linearly with radius. This is a positive kinematic result only; the translation vector has an exact closed form, and the displacement is already a component of the complete SE(3) endpoint. It does not change the Stage 1 NO-GO or unblock Stage 2. See [hybrid translational holonomy audit](HYBRID_SEGMENT_TRANSLATION_HOLONOMY_AUDIT.md).

## 3. Three-stage ledger

| Stage | Status | Decision |
|---|---|---|
| **1 — Mathematical Opportunity and Independent Review** | **COMPLETE — internal NO-GO** | Corrected endpoint and attack campaign passed; external review open |
| **2 — Cryptographic Feasibility and Go/No-Go** | **BLOCKED** | No Stage 1 candidate to formalize or attack |
| **3 — Final Research Validation and Publication** | **ON HOLD** | Await further research direction or publication decision; primitive release not authorized |

The sole active plan is [THREE_STAGE_REMAINING_PLAN.md](THREE_STAGE_REMAINING_PLAN.md).

## 4. Evidence anchors

- [Stage 1 mathematical opportunity audit](STAGE_1_MATHEMATICAL_OPPORTUNITY_AUDIT.md) — six candidate directions and the internal negative decision.
- [Orientation endpoint correction and revalidation](ORIENTATION_ENDPOINT_CORRECTION_AND_REVALIDATION.md) — corrected exact SO(3) endpoint and successful exact-head attack reruns.
- [Three-stage remaining plan](THREE_STAGE_REMAINING_PLAN.md) — current dependencies and publication tracks.
- [Mathematical assumptions and security claims](CRYPTOGRAPHIC_ASSUMPTIONS_AND_SECURITY_CLAIMS.md) — claim boundaries.
- [Stage 2 global contact/path model](STAGE_2_GLOBAL_CONTACT_PATH_MODEL.md) — prescribed-control kinematic model and limitations.
- [Stage 3 information audit](STAGE_3_INFORMATION_SURVIVING_GAUGE_REDUCTION.md) — information factorization and public leakage.
- [Stage 4 feasibility audit](STAGE_4_PARAMETERIZED_PROBLEM_FEASIBILITY.md) — finite relation, scaling requirements and fixed-alphabet DP bound.
- [Stage 5 adversarial cryptanalysis](STAGE_5_ADVERSARIAL_CRYPTANALYSIS.md) — demonstrated attacks, untested methods and negative decision.
- [Independent rolling-connection verification](INDEPENDENT_ROLLING_CONNECTION_VERIFICATION_2026-12-07.md) — scoped independent derivation and regression evidence.
- [Hybrid contact and coupling completion](HYBRID_CONTACT_AND_COUPLING_COMPLETION.md) — connection underdetermination theorem and mechanics limitations.

## 5. Stage 5 measured attack evidence

The six-control census and reconstruction figures in the Stage 5 report refer to the old, mechanically inconsistent orientation field. They are not current evidence until rerun against the corrected endpoint.

The quaternion-only meet-in-the-middle routine is not a full rolling-path endpoint attack. Lattice, integer-optimization and SAT/SMT attacks against the complete endpoint are not claimed as successful. Generic Grover query complexity is not a candidate-specific quantum resource estimate.

Do not make a current preimage-resistance decision from those historical counts; the corrected attack campaign is pending. They do not establish impossibility for every future mechanics-derived family.

## 6. Software validation boundary

The documentation consolidation exact-head CI run [47779054823](https://github.com/AssayFlux/Sabnam/actions/runs/47779054823) passed on commit `2557f2fe5d5b7b16d0ce69a376edede5c58aec40). This validates the configured software tests for that exact documentation commit, not the new Stage 1 report or any cryptographic claim. The current Stage 1 documentation commits require their own exact-head CI run.

Historical mathematical test records:
- Independent local rolling-connection regression: all 271 tests/worked examples on Python 3.10–3.13 at commit `afaca607a4d436ff7b3e00685ae392cbb13622f5`, workflow [47773865782](https://github.com/AssayFlux/Sabnam/actions/runs/47773865782).
- Stage 2 prescribed-control kinematic model: Python 3.10–3.13 at commit `453064dced0ba9d3a6d7d100525d6669e6a056f1`, workflow [47765320681](https://github.com/AssayFlux/Sabnam/actions/runs/47765320681).

CI is software evidence only. It does not prove mathematical correctness, security, novelty, external review or post-quantum resistance.

## 7. Publication decision

Keep Stage 3 on hold until the next research direction or publication decision is selected. If a negative publication is chosen, reassess readiness after:
1. freezing an exact source commit;
2. reproducing the bounded attack campaigns and tests;
3. checking the derivations, attack scope and unimplemented-attack disclosures;
4. obtaining external review where feasible;
5. auditing manuscript, references, figures, source provenance, metadata, rights and checksums.

The release must state that no secure primitive or post-quantum capability has been established. A later positive attempt must be a separate research effort and must not rewrite this negative record. Zenodo assigns a DOI only when a record is published; do not invent one.

## 8. Decision rule

Do not begin primitive design on this branch while Stage 2 is blocked. Reopen it only if a future, separately justified mathematical development supplies a scalable candidate that survives independent review. Otherwise the valid publication outcome is the negative mathematical/cryptanalytic result.


## 2E. Full-hybrid constrained homotopy endpoint closure

A deeper audit makes explicit that any proposed tie-stratum homotopy between the strict point-mode winding-1 and winding-3 loops must preserve the full translational endpoint for every intermediate path. The segment orbit has nonzero exact displacement, so orientation-space homotopy or local grazing alone is insufficient; point-interval contributions must cancel the full vector integral continuously. Neither a constructive family nor a global obstruction has been established. The full-hybrid classification remains open. This is a mechanics/topology question and does not change Stage 1 NO-GO or Stage 2 BLOCKED. See [endpoint-closure audit](FULL_HYBRID_CONSTRAINED_HOMOTOPY_ENDPOINT_CLOSURE_AUDIT.md).


## 2F. Full-hybrid homotopy resolved within the prescribed-control model

A constructive argument now joins strict point-mode winding 1 and 3 while preserving the complete pose endpoint throughout a two-parameter family. The proof combines a based 4pi contraction, admissible hybridization of tie crossings using the segment field and grazing folds, and exact two-direction translational holonomy correction by strict point-mode rectangles. Hence the integer is restricted-mode only; full hybrid constrained path classes are Z2 under the documented piecewise-C1 switch convention. See [the constructive classification](FULL_HYBRID_CONSTRAINED_HOMOTOPY_CLASSIFICATION.md). This does not change Stage 1 internal NO-GO or Stage 2 BLOCKED: the remaining parity is public/easy to compute and supplies no cryptographic hardness.
