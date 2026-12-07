# Cryptographic Documentation Map

**Controlled branch:** `Publication/Cryptographic-Capabilities/v0.1.1`  
**Last reviewed:** 2026-12-07  
**Current decision:** Stage 1 complete as an internal NO-GO after corrected endpoint revalidation; Stage 2 blocked; Stage 3 on hold  
**Preservation rule:** consolidate navigation but retain unique derivations, attacks, tests and provenance.

## Read these first

| Order | Document | Authority |
|---:|---|---|
| 1 | [Stage 1 mathematical opportunity audit](STAGE_1_MATHEMATICAL_OPPORTUNITY_AUDIT.md) | Six candidate directions; corrected endpoint and attack revalidation complete |
| 2 | [Three-stage remaining plan](THREE_STAGE_REMAINING_PLAN.md) | Sole active roadmap and publication tracks |
| 3 | [Security gate status](SECURITY_GATE_STATUS.md) | Current decision and gate ledger |
| 4 | [Mathematical assumptions and security claims](CRYPTOGRAPHIC_ASSUMPTIONS_AND_SECURITY_CLAIMS.md) | Claim boundaries and permitted wording |
| 5 | [Cryptographic research master plan](CRYPTOGRAPHIC_RESEARCH_MASTERPLAN.md) | Completed foundation and current research decision |
| 6 | [Stage 5 adversarial cryptanalysis](STAGE_5_ADVERSARIAL_CRYPTANALYSIS.md) | Demonstrated attacks and limitations |
| 7 | [Complete mathematical reference](SABNAM_COMPLETE_MATHEMATICAL_REFERENCE.md) | Mathematical definitions and conventions |
| 8 | [Branch guide](../docs/CRYPTOGRAPHIC_CAPABILITIES_BRANCH_GUIDE.md) | Branch isolation and repository layout |

## Stage 1 opportunity findings

The finite endpoint's orientation encoding has been corrected and all bounded attacks rerun. Stage 1 is complete internally with no candidate promoted; external review remains open.

The current internal audit examined:
- SU(2) conjugation: standard and reversible when the propagator is known.
- Contact-axis winding: standard degree descriptor; published one-cycle branch has zero winding; other physical reachability is open.
- Local translational holonomy: path-dependent, but gauge reduction and the demonstrated finite reconstruction attacks prevent promotion of the current finite map.
- New SU(2) connection: not uniquely selected by geometry/contact constraints alone.
- State-space/matrix extensions: standard mathematics with no derived hardness scaling.
- Full hybrid contact dynamics: the prescribed-control global path model is specified; local point/segment switching geometry is derived, while arbitrary switching reachability and force-driven frictional dynamics remain open and are not a defined cryptographic relation.

See [Stage 1 opportunity audit](STAGE_1_MATHEMATICAL_OPPORTUNITY_AUDIT.md). Stage 1 is complete internally; external specialist review remains open.

## Corrected finite endpoint

- [Orientation endpoint correction and revalidation](ORIENTATION_ENDPOINT_CORRECTION_AND_REVALIDATION.md) — exact SO(3) encoding, exact-head CI, collision census and complete corrected attack results.

## Completed foundation records

Historical former-stage numbers identify completed evidence reports. They are not additional remaining roadmap milestones.

| Historical investigation | Primary document |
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

Files named `*_ALPHA.md`, older dated audits, former programme plans and provenance snapshots are retained when they record distinct source history, assumptions, implementation traces or attack evidence. They are not active roadmap authorities. Source snapshots are provenance/evidence material, not instructions to edit those source branches.

The eight-gate completion dossier is historical and relates to a different mechanics programme. It is not part of the three-stage cryptographic roadmap.

## Repository cleanup decision

No unique mathematical derivation, attack report, test, figure source, historical source snapshot or provenance record is designated for deletion. Removing these would erase auditability. Active roadmap navigation is consolidated into one three-stage plan, one master-plan summary, one security status, one candidate audit and this map. Avoid creating further overlapping indexes.


## New exploratory hybrid result

[Hybrid segment-stratum orbit and geometric-phase audit](HYBRID_SEGMENT_STRATUM_ORBIT_AUDIT.md) records the exact tie-curve parameterization, segment vector field, quartic speed identity, equal-area argument, and SU(2) central sign. The pure-Python full-pose and spinor benchmarks are in `benchmarks/hybrid_segment_orbit_holonomy.py` and `benchmarks/hybrid_segment_spinor_holonomy.py`; regression tests are in `tests/test_hybrid_segment_stratum.py`.

This is mechanics/topology evidence, not a cryptographic candidate. It does not alter the Stage 1 NO-GO for the existing finite point-contact map or unblock Stage 2.


## Hybrid spinor path class
[Hybrid spinor path-class audit](HYBRID_SPINOR_PATH_CLASS_AUDIT.md) constructs a closed point-contact 2pi loop with identity SE(3) endpoint and negative fundamental SU(2) lift, then combines it with the segment orbit to obtain equal pose endpoints and opposite spinor signs; it also classifies the contact-pose set as having fundamental group Z2 with both classes represented by admissible hybrid loops. The existing direct SU(2) lift API retains the sign if the lift is kept as output; adjoint matrix conjugation erases it. Regression: tests/test_hybrid_segment_stratum.py.

## Restricted hybrid homotopy: integer winding

[Restricted hybrid homotopy audit](RESTRICTED_HYBRID_HOMOTOPY_AUDIT.md) proves that the strict \(C_1\) point-mode orientation domain is an open disk base with \(SO(2)\) fibre, hence has \(\pi_1\cong\mathbb Z\). It constructs no-slip closed loops with winding 1 and 3 that share complete pose endpoints and SU(2) endpoint \(-I\). This finer integer is invariant only for homotopies staying in the strict point mode. It does not survive full hybrid tie-crossing no-slip homotopy; see FULL_HYBRID_CONSTRAINED_HOMOTOPY_CLASSIFICATION.md. Regression: \`tests/test_hybrid_segment_stratum.py\`.

## Continuous SU(2) lift across hybrid switches

[Continuous SU(2) lifting audit](HYBRID_CONTINUOUS_SPINOR_LIFT_AUDIT.md) applies the standard path-lifting theorem to every continuous hybrid orientation path, explains why no spinor reset occurs at a point/segment switch, and records the chronological multiplication convention. It also proves that pose endpoints plus the spinor sheet classify the two unrestricted contact-pose path-homotopy classes. The full prescribed-control hybrid no-slip homotopy is now resolved as Z2 under the documented piecewise-C1 switch convention; see FULL_HYBRID_CONSTRAINED_HOMOTOPY_CLASSIFICATION.md. The adjoint-only quotient is \(SU(2)/\{\pm I\}\cong SO(3)\). Regressions check a noncommuting excursion/2pi-loop/reverse-excursion schedule and invariance under time partition.

## Hybrid point/segment switching
[Hybrid point/segment switching audit](HYBRID_POINT_SEGMENT_SWITCHING_AUDIT.md) derives the exact tie-set gradient, the directional derivative of the support discriminator, the necessary first-order condition for C1 switching, and the local second-order grazing-switch mechanism. Regression checks are in tests/test_hybrid_segment_stratum.py.

## Hybrid translational holonomy

[Hybrid segment translational holonomy audit](HYBRID_SEGMENT_TRANSLATION_HOLONOMY_AUDIT.md) records the exact complete-elliptic orbit period, starting-phase invariance, yaw covariance, radius scaling, traversal reversal and full-endpoint interpretation. The weighted translation vector integral is now evaluated exactly, with magnitude \(8\pi\sqrt3/9\) and frame-dependent direction. Tests: `tests/test_hybrid_segment_translation.py`; benchmark: `benchmarks/hybrid_segment_orbit_holonomy.py`.


## Full-hybrid constrained homotopy and endpoint closure

[Full-hybrid endpoint-closure audit](FULL_HYBRID_CONSTRAINED_HOMOTOPY_ENDPOINT_CLOSURE_AUDIT.md) is the interim record of the missing translation-closure obligation. Its open status is superseded by [the constructive classification](FULL_HYBRID_CONSTRAINED_HOMOTOPY_CLASSIFICATION.md), which proves exact translation correction and resolves the full-hybrid winding comparison under the stated switch convention.


## Full-hybrid constrained homotopy: constructive classification

[Full-hybrid constrained homotopy classification](FULL_HYBRID_CONSTRAINED_HOMOTOPY_CLASSIFICATION.md) proves the specific winding-1 versus winding-3 pair homotopic under the prescribed-control, piecewise-C1 convention. It supplies an explicit based 4pi contraction, a relative-transversality argument giving finitely many isolated tie crossings per slice, point no-slip integration with allowed one-sided translational-velocity corners, and an exact two-vector point-mode rectangle correction for the endpoint translation error. This does not classify arbitrary paths containing positive-duration segment intervals. Tests: tests/test_hybrid_homotopy_translation_correction.py. This is not a cryptographic candidate.
