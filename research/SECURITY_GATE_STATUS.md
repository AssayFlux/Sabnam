# SABNAM Cryptographic Security Gate Status

**Branch:** `Publication/Cryptographic-Capabilities/v0.1.1`  
**Assessment date:** 2026-12-07  
**Overall decision:** **NO-GO for a cryptographic primitive or post-quantum claim**  
**Scope:** current local rolling-connection model, SU(2) transport and finite rolling-path endpoint constructions

## Latest exact-head software validation

Stage 2 code/test commit `453064dced0ba9d3a6d7d100525d6669e6a056f1` passed the complete test suite and worked examples on Python 3.10, 3.11, 3.12 and 3.13 in GitHub Actions run [47765320681](https://github.com/AssayFlux/Sabnam/actions/runs/47765320681). The designated Python 3.12 research campaign, SVG generation, distribution build and distribution validation in that same run also completed successfully. The earlier README baseline run [47763721449](https://github.com/AssayFlux/Sabnam/actions/runs/47763721449) remains the evidence for the prior documentation snapshot. CI validates tested software workflows only; it does not establish mathematical correctness or cryptographic security.

The independent local rolling-connection oracle and all 271 tests / worked examples also passed on Python 3.10–3.13 at code/test commit `afaca607a4d436ff7b3e00685ae392cbb13622f5`, workflow [47773865782](https://github.com/AssayFlux/Sabnam/actions/runs/47773865782). This is scoped equation-consistency and software evidence, not external peer review or a formal proof certificate. It does not pass G1–G6 and does not change the NO-GO decision.

## Controlling assumptions and verification records

- [Mathematical assumptions and security claims](CRYPTOGRAPHIC_ASSUMPTIONS_AND_SECURITY_CLAIMS.md) is the current statement of mathematical scope, threat-model requirements and allowed/prohibited claims.
- [Stage 2 global contact and admissible path model](STAGE_2_GLOBAL_CONTACT_PATH_MODEL.md) records the passed kinematic path model and its scope limits.
- [Stage 3 information-survival audit](STAGE_3_INFORMATION_SURVIVING_GAUGE_REDUCTION.md) records the exact local information factorization, equivalence relations, rank bound and public leakage inventory.
- [Stage 4 parameterized finite-problem feasibility](STAGE_4_PARAMETERIZED_PROBLEM_FEASIBILITY.md) defines the current finite inversion relation, required scaling functions and fixed-alphabet DP upper bound; its candidate decision is NO-GO.\n- [Stage 5 adversarial cryptanalysis](STAGE_5_ADVERSARIAL_CRYPTANALYSIS.md) consolidates exact finite reconstruction evidence, attack-model boundaries, the generic quantum-query baseline and the uncompleted independent-review/resource-estimate work.
- [Stage 4 parameterized finite-problem feasibility](STAGE_4_PARAMETERIZED_PROBLEM_FEASIBILITY.md) defines the current finite inversion relation, required scaling functions and fixed-alphabet DP upper bound; its candidate decision is NO-GO.
- [Independent rolling-connection verification](INDEPENDENT_ROLLING_CONNECTION_VERIFICATION_2026-12-07.md) records the completed local derivation and regression oracle checks. External expert review remains open. The [equation audit](ROLLING_CONNECTION_EQUATION_AUDIT_2026-12-07.md) retains the scoped assumptions and remaining boundaries.

## Gate ledger

| Gate | Requirement | Evidence so far | Status |
|---|---|---|---|
| G1 — Mechanics | Reproduce the oloid contact geometry and admissible rolling law across relevant contact modes | Global prescribed-control kinematic path model now specifies point/segment support modes, tie transitions, no-slip compatibility, continuity and covariance; tests pass on Python 3.10–3.13. Force-driven Coulomb hybrid dynamics remain outside the model. | Partial; kinematic Stage 2 passed, force-driven dynamics not passed |
| G2 — Geometric/internal coupling | Derive a non-arbitrary, frame-consistent coupling to the internal matrix state | SU(2) conjugation remains reversible; no new physically justified internal coupling is established | Not passed |
| G3 — Mathematics | Prove well-posedness, invariants, reversibility and global assumptions | Local support branch, no-slip coefficients, gauge potential, curvature and closed-loop displacement independently re-derived; Stage 2 kinematic path model and Stage 3 local information/equivalence analysis are documented. External expert review and force-driven hybrid dynamics remain open | Partial; scoped Stages 1–3 passed, broader mechanics/review open |
| G4 — Finite computational model | Specify exact finite domains, encoding, parameters, algorithms and failure behavior | Current bounded 168-byte/64-edge endpoint is specified; Stage 4 defines the equivalent-preimage abstraction, sampler requirements, scaling variables and asymptotic limitations. No justified parameterized implementation family exists. | Partial; current finite relation specified, asymptotic family not established |
| G5 — Hardness | Establish a defensible hard problem and resist classical/quantum reconstruction | Stage 5 confirms exact equivalent-preimage reconstruction on the reported six-control, 12-control and 18-control targets; fixed-alphabet formal DP has a polynomial-in-length state upper bound. Generic Grover query baseline is recorded, but no candidate-specific quantum circuit/resource estimate or growing-dimension hardness basis exists. | Failed for current candidates; Stage 5 negative assessment complete, security exit gate not passed |
| G6 — Cryptographic security | Define and justify a primitive-specific security notion; obtain independent cryptanalysis | No encryption/KEM/signature scheme, reduction, IND-CCA argument, implementation review or independent audit | Not started |

## Measured attack evidence

- Six controls ((axis,pm1/5000)): all 70 distinct length-four endpoints were reconstructed with same-length witnesses; deterministic samples at lengths five through eight also all succeeded (88/88 total).
- Generic state-aware DP: one target was reconstructed and exactly verified for a 12-control length-five alphabet (248,832 possible words; 2,988 final DP states) and an 18-control length-four alphabet (104,976 possible words; 4,914 final DP states).
- The gauge identity reduces the path-dependent translation to weighted net a-angle changes grouped by c-level; the exact rank/leakage and equivalence analysis is in [Stage 3](STAGE_3_INFORMATION_SURVIVING_GAUGE_REDUCTION.md).
- For every fixed finite rational alphabet, the exact-formal DP state space is polynomially bounded in path length; the degree grows with the number of independent formal parameters.

These are attacks against the currently specified finite path constructions. They do not prove that every possible future mechanics-derived construction is insecure.

## What must change before a security gate can pass

1. **Do not patch the current fixed-alphabet map and relabel it secure.** Its path history factors through a low-dimensional exact signature.
2. Define a new parameterized family in which the public parameters, alphabet, output size, path length and security parameter grow under an explicit rule. A fixed 168-byte output and maximum length 64 are not a cryptographic asymptotic family.
3. State the exact key/public-parameter generation, input distribution, equivalent-preimage relation, and adversary interface.
4. Re-run gauge, DP, algebraic, lattice, optimization, classical and quantum attacks against that new family.
5. Only if it survives, define a primitive-specific security notion and obtain independent cryptographic review.

A growing alphabet is not itself a hardness assumption. It merely avoids the fixed-dimension argument; it does not establish one-wayness.

## Stage 5 adversarial cryptanalysis decision

Stage 5 is complete as a negative assessment of the current finite candidates. The report distinguishes demonstrated full-map attacks (gauge reconstruction and state-aware DP) from the separate quaternion-only MITM baseline, and does not claim unrun lattice, optimization, SAT/SMT or full-map MITM attacks as successful. It records a generic Grover query bound but no candidate-specific quantum circuit or resource estimate. The absence of a declared sampler prevents average-case or multi-target success estimates.

The reported reconstruction results defeat preimage-resistance claims for the tested finite constructions. They do not prove every possible future mechanics-derived family insecure. External independent cryptanalysis remains open. **Stage 5 security exit gate is NOT PASSED; Stage 6 remains BLOCKED.**

## Publication decision

The current branch is suitable for publishing a reproducible **mathematical and cryptanalytic research report**, including negative results and limitations. It is **not** ready to be published as a new cryptographic primitive, encryption method, key exchange or post-quantum system. A Zenodo deposit must describe the current work accurately and must not claim security that has not been established.

## Next research direction

Stages 4 and 5 are complete as negative feasibility/cryptanalysis assessments. The current fixed finite candidates are not preimage resistant on the reported attack sets; no defensible asymptotic hard family or post-quantum claim is established. Stage 5's security exit gate is not passed. Reopen candidate selection only if the original mechanics independently justifies a parameterized growth rule and independent cryptanalysis is obtained; do not treat growing alphabet size or DP state growth as hardness.
