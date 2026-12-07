**Current research specification:** [Mathematical assumptions and security claims](CRYPTOGRAPHIC_ASSUMPTIONS_AND_SECURITY_CLAIMS.md). The local equation verification checklist is [here](ROLLING_CONNECTION_EQUATION_AUDIT_2026-12-07.md); it is pending independent symbolic rerun.

> **Current authority (2026-12-07):** [Master plan](CRYPTOGRAPHIC_RESEARCH_MASTERPLAN.md) · [Documentation map](CRYPTOGRAPHIC_DOCUMENTATION_MAP.md) · [Security gate status](SECURITY_GATE_STATUS.md). Overall decision: **NO-GO for a cryptographic primitive or post-quantum claim**. The current fixed finite candidates are defeated by equivalent-preimage reconstruction; the broader mechanics-derived research question remains open.

# Cryptographic Capabilities Research Index

**Branch:** `Publication/Cryptographic-Capabilities/v0.1.1`  
**Assessment:** exploratory; no cryptographic primitive or post-quantum security established.

## Mathematical foundations

1. **Oloid geometry and support:** `research/SABNAM_COMPLETE_MATHEMATICAL_REFERENCE.md`, `src/sabnam/geometry.py`.
2. **Rigid-body state and kinematics:** pose (T=(R,p)\in SE(3)), spatial twist, point/segment no-slip constraints; see the three mathematical step documents and `src/sabnam/rolling.py`.
3. **Mechanics and dynamics:** reduced Lagrangian models, Newton–Euler balance, compliant contact and frictionless impact; see `research/SABNAM_M1_M5_MATHEMATICAL_RESOLUTION.md`, `research/SABNAM_OLOID_REDUCED_LAGRANGIAN.md`, `src/sabnam/dynamics.py`.
4. **Internal matrix transport:** Pauli decomposition and SU(2) lift/transport; see `src/sabnam/algebra.py`, `src/sabnam/transport.py`.
5. **Topology:** contact-axis winding/degree for a closed, continuous, nondegenerate planar loop; it is a descriptor, not a secret or hardness assumption.

## Cryptographic research findings

### Reversible transport boundary

For (U\in SU(2)), (X_1=UX_0U^\dagger) implies (X_0=U^\dagger X_1U). This is an efficient inverse when (U) is known. It is not one-way under that information model.

### Mechanics-derived local path dependence

The no-slip rolling connection on the specified smooth point-contact chart has nonzero local curvature (F_{ac}=(-\cos c,-\sin c)^T). This establishes local translational holonomy for that chart and assumptions. It does not establish computational hardness, secrecy, or a cryptographic primitive. The (a=0) subchart is a flat negative control with an endpoint potential.

### Finite endpoint encoding and attacks

The finite map uses a bounded rational half-angle control domain, a fixed polynomial approximation, and fixed-point endpoint encoding. It is a finite approximate computational map, not exact-real mechanics equality. Consult `research/FINITE_ROLLING_PATH_ENCODING_ALPHA.md`.

The exhaustive mixed-axis census in `research/STEP_1_ATTACK_CAMPAIGN_REPORT.md` and `research/FINITE_ENDPOINT_ATTACK_REPORT_ALPHA.md` reports:
- length 1: 6 words, 6 distinct endpoints;
- length 2: 36 words, 22 distinct finite endpoint tuples;
- length 3: 216 words, 46 distinct finite endpoint tuples;
- length 4: 1,296 words, 70 distinct finite endpoint tuples, 510 adjacent-axis normal forms and maximum multiplicity 56.

These are finite-instance observations for the specified six-control alphabet and (t=1/5000), not an asymptotic attack or proof that every path family is easy. They are negative evidence against treating this current encoding as a secure one-way map without further work.

## Parameterized finite-problem feasibility

Stage 4's [parameterized problem feasibility report](STAGE_4_PARAMETERIZED_PROBLEM_FEASIBILITY.md) defines the current equivalent-preimage relation, required security-parameter scaling fields and the fixed-alphabet formal-DP upper bound. It concludes that the current fixed finite endpoint is not an asymptotic family and that growing alphabet dimension alone does not establish hardness. The candidate remains NO-GO.

## Stage 5 adversarial cryptanalysis\n\nThe [Stage 5 report](STAGE_5_ADVERSARIAL_CRYPTANALYSIS.md) consolidates the existing attack campaign. It records exact finite collision counts; gauge-signature reconstruction; state-aware DP and wider fixed-alphabet recovery; the distinction between quaternion-only MITM and the full state-dependent rolling endpoint; the unimplemented status of lattice/SAT/SMT attacks; and the generic Grover query baseline. The reported finite candidates are reconstructible on the documented test sets. No candidate-specific quantum resource estimate, average-case sampler or independent external cryptanalysis is available. Stage 5 is complete as a negative assessment, but its security exit gate is not passed and Stage 6 remains blocked.\n\n## Formal requirements before any primitive

A candidate must specify a bit-level finite domain; public parameters and sampling distributions; secret witness distribution; deterministic or randomized evaluation; canonical encoding and malformed-input handling; accepted-preimage equivalence; correctness; security game; classical and quantum adversary model; resource bounds; leakage assumptions; and either a reduction to a defensible assumption or an explicitly isolated new assumption.

Primitive-specific targets are listed in `research/SECURITY_FOUNDATIONS_AND_MATHEMATICAL_GATES.md`. Use established cryptography for real-world protection until a candidate survives independent cryptanalysis and review.

## Main files

| Topic | Files |
|---|---|
| Mathematical definitions | `research/SABNAM_COMPLETE_MATHEMATICAL_REFERENCE.md`, `research/MATHEMATICAL_STEP_1_STATE_SPACE.md`, `research/MATHEMATICAL_STEP_2_ALGEBRA_AND_ACTION.md`, `research/MATHEMATICAL_STEP_3_DYNAMICS_REVERSIBILITY_INVARIANTS.md` |
| Proof status | `research/MATHEMATICAL_PROOF_AUDIT.md`, `research/PROOF_AND_CLAIM_REGISTER_v0.1.0.md` |
| Mechanics-derived connection | `research/MECHANICS_DERIVED_ROLLING_CONNECTION_ALPHA.md`, `src/sabnam/rolling_holonomy.py` |
| Finite path map | `research/FINITE_ROLLING_PATH_ENCODING_ALPHA.md`, `src/sabnam/rolling_path_words.py` |
| Attacks and baselines | `research/FINITE_ENDPOINT_ATTACK_REPORT_ALPHA.md`, `research/CRYPTOGRAPHY_ATTACK_BASELINES_ALPHA.md`, `src/sabnam/crypto_attacks.py` |
| Programme and security gates | `research/CRYPTOGRAPHY_RESEARCH_PROGRAM_ALPHA.md`, `research/SECURITY_FOUNDATIONS_AND_MATHEMATICAL_GATES.md` |
| Test evidence | `research/TEST_EXECUTION_REPORT.md`, `research/IMPLEMENTATION_TRACEABILITY.md`, `tests/`, `benchmarks/` |
| Step 1 attack campaign | `research/STEP_1_ATTACK_CAMPAIGN_REPORT.md` |

## Step 1 attack campaign

The consolidated attack findings, exact restricted-map failures, mixed-axis collision data, quantum threat boundary and C0–C6 gate decisions are recorded in [STEP_1_ATTACK_CAMPAIGN_REPORT.md](STEP_1_ATTACK_CAMPAIGN_REPORT.md). The current restricted maps fail the inverse audit; average-case hardness, a rolling-path state-aware meet-in-the-middle attack and candidate-specific quantum costs remain unestablished. The length-four benchmark extension passed exact-head CI run [47751933024](https://github.com/AssayFlux/Sabnam/actions/runs/47751933024); its length-four census is included in the measured Step 1 report.

## Step 2 state-aware reconstruction

The state-dependent reconstruction DP is implemented in `src/sabnam/rolling_path_attacks.py`, with a reproducible driver at `benchmarks/rolling_path_state_dp_attack.py` and regression coverage in `tests/test_rolling_path_words.py`. Its method and interpretation limits are documented in [STEP_2_STATE_AWARE_ATTACK.md](STEP_2_STATE_AWARE_ATTACK.md). It merges only prefixes with the same current Euler state and exact formal accumulated translation; it does not reuse the invalid state-independent quaternion/group MITM join. Exact-head CI run [47752436250](https://github.com/AssayFlux/Sabnam/actions/runs/47752436250) passed on `fb5921a6c1b55174beadc5fe2af2a691aef93c2c`; Python 3.12 reported 236 tests passed. At length four, 1,296 words compressed to 70 final DP states and 70 finite endpoints, with maximum preimage multiplicity 56. This is a bounded attack result, not a complexity or security proof.

## Step 3 DP scaling and parameter stress

The bounded scaling benchmark is `benchmarks/rolling_path_dp_scaling.py`; its design and measured results are documented in [STEP_3_DP_SCALING.md](STEP_3_DP_SCALING.md). Exact-head CI run [47753209894](https://github.com/AssayFlux/Sabnam/actions/runs/47753209894) passed on `6538f37a0a495e1c2fd48297a13874c324e76a6a`. The six-control alphabet reached length seven (279,936 words, 142 final DP states); the 12-control length-five run reached 2,988 states; the 18-control length-four run reached 4,914 states. Wider alphabets sharply increase runtime and state count. These finite experiments do not establish asymptotic complexity or security.

## Step 4 exact flat-direction reduction

The local curvature identities `F_ab = F_bc = 0` imply that a b-coordinate edge commutes with a/c edges on the declared smooth chart. The exact reducer `reduce_flat_b_coordinate_controls` moves b-axis history to the end, telescopes it, and reduces zero or consecutive same-axis edges while preserving the non-flat a/c order. Exhaustive exact-symbolic regression tests passed on exact-head CI run [47753736223](https://github.com/AssayFlux/Sabnam/actions/runs/47753736223); Python 3.12 reported 238 tests passed. The DP state cap is enforced during layer expansion. This exposes another structured equivalent-preimage relation; it is not a security proof. See [STEP_4_FLAT_DIRECTION_REDUCTION.md](STEP_4_FLAT_DIRECTION_REDUCTION.md). This exposes another structured equivalent-preimage relation; it is not a security proof.

## Step 5 exact gauge reduction

The local connection admits the exact decomposition `A = d(Phi) + (sin(c), -cos(c)) da`, with `Phi` given in [STEP_5_GAUGE_REDUCTION.md](STEP_5_GAUGE_REDUCTION.md). The implementation `rolling_path_gauge_signature` groups the exact net angular change in `a` by the current `c`-level. This factors the path integral through a compact weighted signature and motivates an algebraic reconstruction attack. Exact-head CI run [47754575003](https://github.com/AssayFlux/Sabnam/actions/runs/47754575003) passed across all four supported Python versions; Python 3.12 reported 240 tests passed. No security claim is made.

## Step 6 gauge-signature preimage reconstruction

A restricted reconstruction solver is implemented in `src/sabnam/rolling_path_reconstruction.py`. It decodes the final Euler state, solves the three rational gauge equations for the net a-angle counts at c-levels `{-t,0,+t}`, then uses bounded DP to construct a same-length witness and verifies the exact 168-byte endpoint. Preconditions and the intended security interpretation are documented in [STEP_6_GAUGE_SIGNATURE_RECONSTRUCTION.md](STEP_6_GAUGE_SIGNATURE_RECONSTRUCTION.md). Exact-head CI run [47755354986](https://github.com/AssayFlux/Sabnam/actions/runs/47755354986) passed across all four Python versions; Python 3.12 reported 241 tests passed. The solver reconstructed same-length preimages for all 74 distinct endpoints at lengths 1–3, with exact finite-endpoint verification.

## Step 7 longer-path reconstruction scaling

The reconstruction scaling driver `benchmarks/rolling_path_preimage_reconstruction.py` checks all distinct length-four endpoints and deterministic samples at lengths five through eight. It records same-length witness reconstruction, DP layer sizes and exact finite-endpoint verification, with a 500,000-state cap. The protocol and interpretation are documented in [STEP_7_RECONSTRUCTION_SCALING.md](STEP_7_RECONSTRUCTION_SCALING.md). Exact-head CI run [47755867679](https://github.com/AssayFlux/Sabnam/actions/runs/47755867679) passed. All 70 distinct length-four endpoints and all 18 deterministic samples at lengths five through eight were reconstructed and verified exactly (88/88 total), with no state-cap events.

## Step 8 generic fixed-alphabet DP preimage attack

`recover_equivalent_preimage_state_dp` is a generic same-length preimage search for a fixed finite rational alphabet, using the exact state-aware DP. A polynomial state bound in path length is derived for any fixed alphabet; the degree grows with the number of independent arctangent parameters. The 12- and 18-control CI benchmark is `benchmarks/rolling_path_generic_preimage_attack.py`. Method and scope: [STEP_8_GENERIC_DP_PREIMAGE_ATTACK.md](STEP_8_GENERIC_DP_PREIMAGE_ATTACK.md). Exact-head CI run [47756517370](https://github.com/AssayFlux/Sabnam/actions/runs/47756517370) passed across all four Python versions; Python 3.12 reported 242 tests passed. The generic DP attack recovered and exactly verified a target preimage for both the 12-control length-five and 18-control length-four experiments.

## Security gate ledger

The current candidate's gate-by-gate status, measured attack evidence, publication decision and required redesign conditions are consolidated in [SECURITY_GATE_STATUS.md](SECURITY_GATE_STATUS.md). The present fixed-alphabet constructions are no-go candidates; the branch remains research-only.

## Decision

**Current result: no-go for a cryptographic primitive; continue mathematical redesign and falsification research only.** Current evidence does not demonstrate one-wayness, average-case hardness, a cryptographic primitive, or post-quantum security.
