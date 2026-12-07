# SABNAM Cryptographic Capabilities Research Index

 > **Current decision:** mathematical foundation preserved; Stage 1 is complete as an internal NO-GO for the examined finite candidate, Stage 2 is blocked, and Stage 3 is on hold. The pairwise winding-1/3 hybrid homotopy theorem is a positive mechanics/topology result, not a cryptographic primitive.

**Controlled branch:** `Publication/Cryptographic-Capabilities/v0.1.1`  
**SABNAM expansion:** Spatial Algebra and Bidirectional Nonlinear Analytical Mechanics  
**Active roadmap:** [Three-stage remaining plan](THREE_STAGE_REMAINING_PLAN.md)

## Current authority

0. [Foundation status and document control](FOUNDATION_STATUS_AND_DOCUMENT_CONTROL.md) — exact scope of the latest pairwise homotopy theorem and document hierarchy.

1. [Stage 1 mathematical opportunity audit](STAGE_1_MATHEMATICAL_OPPORTUNITY_AUDIT.md) — candidate-by-candidate decision.
2. [Three-stage remaining plan](THREE_STAGE_REMAINING_PLAN.md) — sole forward roadmap.
3. [Security gate status](SECURITY_GATE_STATUS.md) — current decision and evidence ledger.
4. [Mathematical assumptions and security claims](CRYPTOGRAPHIC_ASSUMPTIONS_AND_SECURITY_CLAIMS.md) — controlling claim wording.
5. [Cryptographic documentation map](CRYPTOGRAPHIC_DOCUMENTATION_MAP.md) — complete evidence navigation.
6. [Stage 5 adversarial cryptanalysis](STAGE_5_ADVERSARIAL_CRYPTANALYSIS.md) — finite attack assessment.

## Mathematical foundations

The pairwise full-hybrid homotopy result is recorded in [FULL_HYBRID_CONSTRAINED_HOMOTOPY_CLASSIFICATION.md](FULL_HYBRID_CONSTRAINED_HOMOTOPY_CLASSIFICATION.md). It applies only to the specified winding-1/3 pair under the Stage 2 piecewise-C1 isolated-transversal-switch convention; positive-duration segment intervals are not classified.

| Topic | Main records / implementation |
|---|---|
| Oloid geometry and support | `SABNAM_COMPLETE_MATHEMATICAL_REFERENCE.md`, `src/sabnam/geometry.py` |
| Rigid-body state and kinematics | `STAGE_2_GLOBAL_CONTACT_PATH_MODEL.md`, `src/sabnam/rolling.py` |
| Mechanics and dynamics | `SABNAM_M1_M5_MATHEMATICAL_RESOLUTION.md`, `SABNAM_OLOID_REDUCED_LAGRANGIAN.md`, `src/sabnam/dynamics.py` |
| Internal matrix transport | `MATHEMATICAL_STEP_2_ALGEBRA_AND_ACTION.md`, `src/sabnam/algebra.py`, `src/sabnam/transport.py` |
| Local rolling connection | `INDEPENDENT_ROLLING_CONNECTION_VERIFICATION_2026-12-07.md`, `src/sabnam/rolling_holonomy.py` |
| Contact-axis winding | `SABNAM_CONTACT_REDUCED_THEORY.md`, `src/sabnam/rolling.py`; standard degree descriptor, published branch has zero winding |
| Hybrid point/segment path topology | `HYBRID_SEGMENT_STRATUM_ORBIT_AUDIT.md`, `HYBRID_SEGMENT_TRANSLATION_HOLONOMY_AUDIT.md`, `HYBRID_POINT_SEGMENT_SWITCHING_AUDIT.md`, `HYBRID_SPINOR_PATH_CLASS_AUDIT.md`; exact orbit, translation, local switches and Z2 spinor path class |

## Stage 1 candidate findings

- **SU(2) conjugation:** explicit inverse when the propagator is known; closed orientation loops have trivial conjugation holonomy.
- **Contact-axis winding:** standard degree of (S^1\to S^1), not a secret or hardness assumption; published one-cycle branch has zero winding.
- **Local rolling holonomy:** genuine local path dependence, but the gauge-reduced signature remains; corrected-endpoint equivalent-preimage reconstruction succeeds on the documented tested families.
- **New SU(2) connection:** geometry/contact constraints alone do not uniquely select a connection.
- **Larger matrix/state spaces:** no mechanics-derived hardness scaling law is established.
- **Hybrid point/segment paths:** exact segment orbit and translational holonomy, local grazing-switch geometry and a Z2 spinor path-class collision are derived. The fixed-plane contact-pose set is homeomorphic to SO(3) x R2, so its fundamental group is Z2 and both classes have admissible hybrid no-slip representatives. Force-driven global well-posedness remains open; the path bit is elementary and not a cryptographic search problem.

Full reasoning and scope: [Stage 1 mathematical opportunity audit](STAGE_1_MATHEMATICAL_OPPORTUNITY_AUDIT.md).

## Finite endpoint and attack evidence

The finite rolling-path experiment is a bounded approximate computational encoding, not exact-real mechanics equality. The six-control exhaustive census reports:
- length 1: 6 words, 6 distinct endpoints;
- length 2: 36 words, 22 distinct endpoints;
- length 3: 216 words, 46 distinct endpoints;
- length 4: 1,296 words, 70 distinct endpoints, maximum multiplicity 56.

Gauge-signature reconstruction recovered all 70 distinct length-four endpoints and 88/88 reported longer-path deterministic targets. Generic fixed-alphabet DP recovered the documented 12-control length-five and 18-control length-four targets. See the [Stage 5 adversarial cryptanalysis report](STAGE_5_ADVERSARIAL_CRYPTANALYSIS.md) and [Stage 4 feasibility report](STAGE_4_PARAMETERIZED_PROBLEM_FEASIBILITY.md).

These bounded results defeat preimage-resistance claims for the tested finite candidates. They do not prove every future SABNAM-derived family insecure.

## Completed foundation records

The former Stages 1–5 are closed evidence records, not remaining roadmap stages:
- [Local independent equation verification](INDEPENDENT_ROLLING_CONNECTION_VERIFICATION_2026-12-07.md)
- [Former Stage 2 — global contact/path model](STAGE_2_GLOBAL_CONTACT_PATH_MODEL.md)
- [Former Stage 3 — information surviving gauge reduction](STAGE_3_INFORMATION_SURVIVING_GAUGE_REDUCTION.md)
- [Former Stage 4 — parameterized finite-problem feasibility](STAGE_4_PARAMETERIZED_PROBLEM_FEASIBILITY.md)
- [Former Stage 5 — adversarial cryptanalysis](STAGE_5_ADVERSARIAL_CRYPTANALYSIS.md)
- [Hybrid segment-stratum orbit and geometric phase](HYBRID_SEGMENT_STRATUM_ORBIT_AUDIT.md)
- [Exact hybrid translational holonomy](HYBRID_SEGMENT_TRANSLATION_HOLONOMY_AUDIT.md)
- [Exact point/segment switching geometry](HYBRID_POINT_SEGMENT_SWITCHING_AUDIT.md)
- [Hybrid fundamental spinor path class](HYBRID_SPINOR_PATH_CLASS_AUDIT.md)

## Required conditions before any future primitive

A future candidate must define an exact public interface, any legitimate secret witness, a sampling distribution, a precise security game, success event, security parameter, scaling family, leakage model, correctness/failure behaviour, and classical/quantum resource costs. It must survive complete-map attacks and independent cryptanalysis, and have a defensible reduction or explicitly stated assumption.

A larger alphabet, longer word, bigger state space, chaotic appearance, floating-point instability or expensive simulation is not a hardness argument.

## Implementation and reproducibility

| Component | Location |
|---|---|
| Finite endpoint definition | `src/sabnam/rolling_path_words.py` |
| Classical reconstruction | `src/sabnam/rolling_path_attacks.py`, `src/sabnam/rolling_path_reconstruction.py` |
| Attack baselines | `src/sabnam/crypto_attacks.py`, `src/sabnam/crypto_research.py` |
| Tests | `tests/` |
| Benchmarks | `benchmarks/` |
| CI | `.github/workflows/` |

CI establishes only the software behaviours exercised at the exact commit. It does not establish mathematical correctness, novelty or cryptographic security.

## Decision

**Current result: Stage 1 complete, internal NO-GO; no primitive claim.** The correction is a positive mathematical/implementation result, not evidence of cryptographic hardness. Stage 3 remains on hold. Any later positive attempt must be a separate research effort and must not rewrite this evidence.


## New mechanics-derived hybrid result

The [hybrid segment-stratum audit](HYBRID_SEGMENT_STRATUM_ORBIT_AUDIT.md) establishes a closed one-dimensional tie orbit and a 2π parallel-transport holonomy. The SO(3) endpoint is identity while the continuous SU(2) lift is -I. This is a predictable Z2 geometric phase, not a secret or hardness assumption; it is invisible to the current adjoint matrix-conjugation action. Numerical full-pose and spinor benchmarks and independent tests are linked from the audit.

This result is outside the existing finite point-contact cryptographic candidate. Stage 1 remains NO-GO for that candidate, Stage 2 remains blocked, and Stage 3 remains on hold.
