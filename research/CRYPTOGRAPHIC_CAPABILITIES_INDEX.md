# SABNAM Cryptographic Capabilities Research Index

> **Current decision:** NO-GO for a cryptographic primitive or post-quantum claim. The current finite candidates are reconstructible on the documented attack sets. This branch remains mathematical and cryptanalytic research, not a cryptosystem.

**Controlled branch:** `Publication/Cryptographic-Capabilities/v0.1.1`  
**SABNAM expansion:** Spatial Algebra and Bidirectional Nonlinear Analytical Mechanics  
**Active roadmap:** [Three-stage remaining plan](THREE_STAGE_REMAINING_PLAN.md)

## Current authority

1. [Three-stage remaining plan](THREE_STAGE_REMAINING_PLAN.md) — sole forward roadmap.
2. [Security gate status](SECURITY_GATE_STATUS.md) — current decision and evidence ledger.
3. [Mathematical assumptions and security claims](CRYPTOGRAPHIC_ASSUMPTIONS_AND_SECURITY_CLAIMS.md) — controlling scope and claim wording.
4. [Cryptographic documentation map](CRYPTOGRAPHIC_DOCUMENTATION_MAP.md) — complete evidence navigation.
5. [Cryptographic research master plan](CRYPTOGRAPHIC_RESEARCH_MASTERPLAN.md) — completed foundation summary.
6. [Stage 5 adversarial cryptanalysis](STAGE_5_ADVERSARIAL_CRYPTANALYSIS.md) — negative assessment of tested finite candidates.

## Mathematical foundations

| Topic | Main records / implementation |
|---|---|
| Oloid geometry and support | `SABNAM_COMPLETE_MATHEMATICAL_REFERENCE.md`, `src/sabnam/geometry.py` |
| Rigid-body state and kinematics | `STAGE_2_GLOBAL_CONTACT_PATH_MODEL.md`, `src/sabnam/rolling.py` |
| Mechanics and dynamics | `SABNAM_M1_M5_MATHEMATICAL_RESOLUTION.md`, `SABNAM_OLOID_REDUCED_LAGRANGIAN.md`, `src/sabnam/dynamics.py` |
| Internal matrix transport | `MATHEMATICAL_STEP_2_ALGEBRA_AND_ACTION.md`, `src/sabnam/algebra.py`, `src/sabnam/transport.py` |
| Local rolling connection | `INDEPENDENT_ROLLING_CONNECTION_VERIFICATION_2026-12-07.md`, `src/sabnam/rolling_holonomy.py` |
| Topology | Contact-axis winding/degree for the stated nondegenerate closed-loop domain; descriptor only, not a secret or hardness assumption |

## Cryptographic findings

### Reversible transport

For (U\in SU(2)), (X_1=UX_0U^\dagger) implies (X_0=U^\dagger X_1U). If (U) is known, this is efficiently reversible and is not one-way under that information model.

### Local path dependence

The documented smooth point-contact chart has nonzero local curvature (F_{ac}=(-\cos c,-\sin c)^T). This establishes local translational holonomy under the stated assumptions. It does not establish computational hardness, secrecy or a cryptographic primitive.

### Finite endpoint and attack evidence

The finite rolling-path experiment is a bounded approximate computational encoding, not exact-real mechanics equality. The six-control exhaustive census reports:
- length 1: 6 words, 6 distinct endpoints;
- length 2: 36 words, 22 distinct endpoints;
- length 3: 216 words, 46 distinct endpoints;
- length 4: 1,296 words, 70 distinct endpoints, maximum multiplicity 56.

Gauge-signature reconstruction recovered all 70 distinct length-four endpoints and 88/88 reported longer-path deterministic targets. Generic fixed-alphabet DP recovered the documented 12-control length-five and 18-control length-four targets. See the [Stage 5 adversarial cryptanalysis report](STAGE_5_ADVERSARIAL_CRYPTANALYSIS.md) and [Stage 4 feasibility report](STAGE_4_PARAMETERIZED_PROBLEM_FEASIBILITY.md).

These are bounded, specified attack results. They defeat preimage-resistance claims for the tested finite candidates. They do not prove every future SABNAM-derived family insecure.

## Completed foundation records

The former Stages 1–5 are closed evidence records, not remaining roadmap stages:

- [Local independent equation verification](INDEPENDENT_ROLLING_CONNECTION_VERIFICATION_2026-12-07.md)
- [Stage 2 — global contact/path model](STAGE_2_GLOBAL_CONTACT_PATH_MODEL.md)
- [Stage 3 — information surviving gauge reduction](STAGE_3_INFORMATION_SURVIVING_GAUGE_REDUCTION.md)
- [Stage 4 — parameterized finite-problem feasibility](STAGE_4_PARAMETERIZED_PROBLEM_FEASIBILITY.md)
- [Stage 5 — adversarial cryptanalysis](STAGE_5_ADVERSARIAL_CRYPTANALYSIS.md)

## Required conditions before any primitive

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

CI establishes only the software behaviours actually exercised at the exact commit. It does not establish mathematical correctness, novelty or cryptographic security.

## Decision

**Current result: NO-GO for a cryptographic primitive.** Continue only with the three-stage plan, beginning with mathematical opportunity and independent review. Preserve the formula and negative evidence; do not introduce an arbitrary replacement construction.
