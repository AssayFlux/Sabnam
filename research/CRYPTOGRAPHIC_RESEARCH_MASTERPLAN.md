# SABNAM Cryptographic Research Master Plan

**Controlled branch:** `Publication/Cryptographic-Capabilities/v0.1.1`  
**Repository:** `AssayFlux/Sabnam`  
**Plan revision:** 2026-12-07  
**Stage 2 code/test baseline:** `453064dced0ba9d3a6d7d100525d6669e6a056f1`  
**Execution policy:** this branch only; no pull request, merge, branch creation, or edits to Alpha / Mathematics Foundation.

## 1. Current decision

**NO-GO for deployment or publication as a cryptographic primitive.** The branch is a mathematical and cryptanalytic research programme. No encryption scheme, KEM, signature scheme, security reduction, defensible average-case hardness assumption, or post-quantum security claim is established.

The current results justify continuing mathematical investigation, not relabelling the existing finite map as secure. Stage 4 is complete as a negative feasibility assessment: no justified asymptotic hard family emerges from the current finite map.

## 2. What is established, and what is not

| Area | Evidence-backed status | Boundary |
|---|---|---|
| Oloid geometry, SE(3), no-slip constraints | Mathematical reference and implementations exist | Model assumptions and global contact transitions still need a unified audit |
| SU(2) matrix transport | Standard unitary conjugation is implemented | If propagator (U) is known, (X_0=U^\dagger X_1U); this is reversible |
| Local rolling connection | Nonzero curvature and local path-dependent translation are derived for a smooth point-contact chart | Local holonomy is not a hardness assumption or a global hybrid-contact theorem |
| Finite rolling-path map | Bounded approximate endpoint encoding and exact integer-tuple equality are specified | Quantization, finite bounds and collisions are part of the map |
| Fixed finite rational alphabets | Gauge-based and generic state-aware DP reconstruction attacks succeed on reported cases | These constructions are not preimage resistant; fixed-alphabet formal state growth is polynomial in path length |
| Wider fixed alphabets | CI benchmarks recover tested targets for 12- and 18-control examples | Does not settle every growing-parameter family |
| Classical / quantum security | Not established | No candidate-specific security reduction or quantum resource analysis |

### Reproducible negative evidence

- Six-control census: 6, 36, 216 and 1,296 words at lengths 1–4 produce 6, 22, 46 and 70 distinct finite endpoints.
- Gauge reconstruction: all 70 distinct length-four endpoints and deterministic samples through length eight were reconstructed with same-length witnesses (88/88 reported targets).
- Generic fixed-alphabet DP: reported exact reconstructions include 12 controls at length five (248,832 possible words; 2,988 final DP states) and 18 controls at length four (104,976 possible words; 4,914 final DP states).
- These results falsify preimage-resistance claims for the tested constructions. They do not prove every conceivable SABNAM-derived construction insecure.

## 3. Ordered execution plan

Tasks are intentionally sequential. A later stage cannot be marked complete merely because its document exists.

### Stage 0 — Branch governance and documentation consolidation
**Status: COMPLETE for documentation consolidation; README-baseline CI passed.**

- [x] Reconfirm the target branch and baseline commit.
- [x] Preserve the no-other-branch / no-new-branch / no-PR boundary.
- [x] Retain original derivations, attack reports, test reports and source provenance.
- [x] Establish one master plan and one documentation map.
- [x] Make README, index, branch guide and security gate status point to the same current plan.
- [x] Verify the updated documents and confirm the push triggered branch CI.
- [x] Create a single mathematical assumptions and security-claims specification.
- [x] Add an explicit equation-audit scope and verification checklist without overstating completion.
- [x] Expand README into the branch's complete research-status and navigation entry point.
- [x] Confirm README-baseline CI result: run [47763721449](https://github.com/AssayFlux/Sabnam/actions/runs/47763721449) passed on `4b265811c5a1d02708a34d921055e1a0c4b49446` across Python 3.10–3.13. Research-specific conditional jobs were run on the designated research matrix job in the earlier campaign; skipped steps in other matrix jobs are not failures.

### Stage 1 — Equation-by-equation mathematical audit
**Status: PASS for the local smooth point-contact connection derivation; external expert review remains open.**

The independent derivation and evidence are recorded in [Independent Rolling-Connection Verification](INDEPENDENT_ROLLING_CONNECTION_VERIFICATION_2026-12-07.md). The support branch is proven throughout |a|,|b|<0.1; the three coefficients follow from the spatial Euler generators and no-slip; the explicit potential differentiates to the gauge identity; curvature and its sign follow from F_ij = partial_i A_j - partial_j A_i; the closed (a,c)-rectangle has the stated exact displacement; coordinate-edge integrals agree with independent quadrature and the exact symbolic implementation. The flat a=0 subchart is the restriction of the same potential up to an irrelevant additive constant. Stage 2 separately supplies the point/segment mode model and transition scope.

- [x] Freeze notation, frame conventions, sign conventions, units and domains for the local chart.
- [x] Re-derive the rolling one-form from the stated no-slip equation without using the coefficient implementation as the oracle.
- [x] Independently verify curvature components and closed-loop displacement, including orientation/sign.
- [x] Re-derive the gauge decomposition and state its support branch and chart domain.
- [x] Audit the flat subchart as the a=0 restriction of the exact potential; the additive constant does not affect the one-form.
- [x] Separate local smooth point contact from segment contact, support-mode boundaries and singular charts; Stage 2 is the global prescribed-control kinematic model.
- [x] Record results as derived identities / propositions, numerical regression checks, or explicitly open claims.
- [ ] Obtain external expert review and, if useful, a proof-assistant formalization.

**Exit gate: PASSED for the stated local point-contact equations and reproducible implementation checks.** This does not prove global force-driven mechanics, a geometry-derived SU(2) coupling, or cryptographic hardness. External peer review remains open.
### Stage 2 — Global contact and path model
**Status: PASSED for the prescribed-control kinematic path model and software regression gate.**

The controlled kinematic model, contact-mode discriminator, transition/continuity semantics, conditional ODE well-posedness scope, frame covariance, invariants and explicit non-claims are recorded in [Stage 2 Global Contact and Admissible Path Model](STAGE_2_GLOBAL_CONTACT_PATH_MODEL.md). This deliberately closes the prescribed-path kinematic object only; it does not claim a general force-driven Coulomb hybrid solver. New regression tests cover frame covariance, point/segment support modes, segment-twist compatibility, point/segment no-slip residuals and first-order contact-gap preservation. On code/test commit `453064dced0ba9d3a6d7d100525d6669e6a056f1`, the complete test suite and worked examples passed on Python 3.10, 3.11, 3.12 and 3.13 in workflow run [47765320681](https://github.com/AssayFlux/Sabnam/actions/runs/47765320681). The same workflow subsequently completed successfully overall, including its designated research campaign, SVG generation and distribution validation. Stage 2 passes only for this explicitly scoped kinematic path model. It does not pass a force-driven Coulomb hybrid solver or external peer review of the Stage 1 local derivation.

- [x] Define the state space and admissible control/path domain.
- [x] Define transitions between smooth point-contact and segment-contact modes.
- [x] Specify the support-tie guard, identity pose reset, continuity rule, admissibility conditions and path termination.
- [x] State conditional existence, uniqueness and continuous-dependence results for prescribed controls, with force-driven hybrid dynamics explicitly excluded.
- [x] Derive frame covariance and distinguish global observables from chart/gauge-dependent quantities.
- [x] Establish the domain of the contact-axis winding observable and its failure at point contact.
- [x] Pass the new Stage 2 regression tests and worked examples on Python 3.10–3.13; inspect the test and example steps in exact-commit CI run [47765320681](https://github.com/AssayFlux/Sabnam/actions/runs/47765320681).

**Exit gate: PASSED for the prescribed-control kinematic path model.** The model has an explicit domain, transition semantics, testable invariants and passing exact-commit regression/example jobs. Independent review and the separate Stage 1 local-equation audit remain open; no force-driven global dynamics theorem is claimed.

### Stage 3 — Determine what information survives
**Status: PASS for the declared smooth point-contact path family and current finite endpoint interface.**

The complete information map, endpoint kernel/equivalence relation, rank/leakage analysis and scope boundaries are recorded in [Stage 3 — Information Surviving Gauge Reduction](STAGE_3_INFORMATION_SURVIVING_GAUGE_REDUCTION.md).

- [x] Characterize the ideal endpoint kernel and the operational finite-output equivalence relation.
- [x] Derive the exact factorization through final chart state and level-wise net a-increments.
- [x] Determine which path details disappear under gauge reduction and which weighted sums survive.
- [x] Establish the three-row leakage matrix rank bound and the exact nonsingular determinant for the tested three-level family.
- [x] Inventory orientation, translation, contact-height, mode metadata, encoding and separate SU(2) conjugation leakage.
- [x] Interpret the existing 74-target exhaustive small census, 88/88 longer-path reconstructions and wider fixed-alphabet DP results against the information map.
- [x] State realizability, quantization, formal-arctangent and global/hybrid boundaries without overclaiming.

**Exit gate: PASSED within the declared local path family and finite endpoint interface.** This characterizes information and equivalence classes; it does not establish hardness. Current fixed-alphabet candidates remain NO-GO.

### Stage 4 — Parameterized finite problem definition
**Status: PASS as a negative feasibility assessment; no cryptographic candidate passes.**

The complete analysis is in [Stage 4 — Parameterized Finite Problem Definition and Feasibility](STAGE_4_PARAMETERIZED_PROBLEM_FEASIBILITY.md).

- [x] Record the current exact finite interface: 64-edge cap, bounded rational tokens, fixed 12-term arctangent approximation, 128 fractional bits and 168-byte canonical output.
- [x] Define the parameterized endpoint-inversion abstraction, public instance, sampling requirement and equivalent-preimage relation without claiming security.
- [x] Identify required scaling functions for alphabet size, independent rational dimension, path length, token bit length, precision and output size.
- [x] Derive the fixed-alphabet exact-formal DP state upper bound (O(L^{2d})), with degree dependent on the fixed alphabet.
- [x] Explain why growing dimension avoids only that fixed-dimension argument and does not establish a lower bound or hardness.
- [x] Evaluate length-only, precision-only, token-width, growing-alphabet and secret-instance variants.
- [x] Preserve measured gauge/DP attack evidence and explicitly retain the NO-GO decision.

**Exit gate: PASSED as a complete specification/feasibility audit with a negative candidate decision.** No justified asymptotic family or hardness basis emerges from the existing formula and interface. Stage 5 may continue as cryptanalysis; Stage 6 remains blocked.

### Stage 5 — Adversarial cryptanalysis
**Status: COMPLETE as a negative assessment of the current finite candidates; security exit gate NOT PASSED.** See [Stage 5 Adversarial Cryptanalysis](STAGE_5_ADVERSARIAL_CRYPTANALYSIS.md).

- [x] Reconcile the exhaustive six-control collision census and normal-form evidence with the exact finite endpoint definition.
- [x] Audit the gauge-signature algebraic attack and its exact same-length witness verification.
- [x] Audit the generic state-aware DP attack, including the 12-control and 18-control benchmark targets.
- [x] Audit longer-path reconstruction evidence (all 70 distinct length-four targets and 18 deterministic samples through length eight).
- [x] Evaluate the repository's quaternion-only MITM routine and explicitly separate it from the full state-dependent rolling endpoint; do not mislabel it as a full-map attack.
- [x] Evaluate the applicability and evidence status of lattice, optimization, SAT/SMT and hybrid methods; no validated full-map solver is claimed for these families.
- [x] Define the chosen-witness/chosen-target/multi-target boundary and record why no average-case probability is available without a sampler.
- [x] Record the generic Grover query baseline and the missing reversible-circuit/resource analysis.
- [x] Measure and preserve the reported attack time/state counts, exact verification outcomes and scope limits.
- [ ] Obtain independent cryptanalysis from reviewers who did not implement the candidate.
- [ ] Produce candidate-specific quantum circuit and resource estimates for a justified parameterized family; no such family currently exists.

**Exit gate: NOT PASSED.** The tested finite candidates are reconstructible, no defensible security parameter/family survives Stage 4, and external review plus candidate-specific quantum resources remain open. Stage 5 is complete as a negative research assessment only; it does not authorize Stage 6.

### Stage 6 — Primitive design (only if a defensible hard problem survives)
**Status: BLOCKED.**

- [ ] Choose one primitive type only after the problem is defined: hash, signature, KEM or another explicitly scoped primitive.
- [ ] Define formal security games and adversary capabilities.
- [ ] Provide a reduction to a defensible assumption or clearly isolate a new assumption.
- [ ] Specify domain separation, randomness, key lifecycle, constant-time requirements and failure behavior.
- [ ] Review side channels, fault attacks, implementation and protocol composition.
- [ ] Obtain external cryptographic review.

**Exit gate:** formal security argument plus independent review. Otherwise stop at a negative or inconclusive research result.

### Stage 7 — Publication and Zenodo
**Status: BLOCKED pending evidence gates.**

- [ ] Publish the mathematical model, attack methodology, negative results and reproducibility artifacts accurately.
- [ ] Separate research-software release from any primitive claim.
- [ ] Verify citations, licenses, manifests, checksums, figures and exact commit provenance.
- [ ] Deposit only a reviewed, reproducible snapshot; do not claim post-quantum security without evidence.

## 4. Research rules

1. Do not alter the original SABNAM mathematical formula merely to evade an attack.
2. Do not add arbitrary state variables, nonlinear terms or hidden secrets without a derivation and explicit threat model.
3. A new encoding is not automatically a new hard problem.
4. Nonlinearity, chaos, path dependence, large state spaces, floating-point instability and runtime are not hardness proofs.
5. Preserve negative results and failed attacks; never delete the only record of a superseded claim.
6. Tests establish tested software behavior, not theorem validity or cryptographic security.
7. Every new symbol must be defined; every equation must state its domain and assumptions.
8. No security claim until a primitive-specific formal definition, parameter analysis and independent cryptanalysis exist.

## 5. Execution log

| Date | Stage | Result |
|---|---|---|
| 2026-12-07 | Baseline inspection | Target branch HEAD reconfirmed as `88e689097f402e5a0639ac261248a793345cc4df`; existing attack and gate records reviewed |
| 2026-12-07 | Stage 5 adversarial cryptanalysis | Consolidated exhaustive collisions, gauge reconstruction, generic state-aware DP, wider-alphabet targets, full-map/MITM model boundary and generic Grover query baseline in [Stage 5 report](STAGE_5_ADVERSARIAL_CRYPTANALYSIS.md). Stage 5 is complete as a negative assessment; security exit gate NOT PASSED. Lattice/SAT/SMT, candidate-specific quantum resources and independent external review remain open; Stage 6 stays blocked. Exact-head software matrix [47775328665](https://github.com/AssayFlux/Sabnam/actions/runs/47775328665) passed Python 3.10–3.13 on `14724d5684722dd9dd7abee88c75f84ab34b8b36`. |\n| 2026-12-07 | Stage 4 parameterized finite-problem feasibility audit | Completed current interface specification, equivalent-preimage game, required scaling parameters and fixed-alphabet DP upper bound; no defensible asymptotic hard family emerged; cryptographic candidate remains NO-GO. |
| 2026-12-07 | Stage 3 information-survival audit | Completed local endpoint factorization, equivalence, rank and leakage analysis; scoped PASS, fixed-alphabet candidates remain NO-GO. |
| 2026-12-07 | Stage 2 model specification and verification | Prescribed-control global contact/path model passed its test and worked-example matrix on Python 3.10–3.13; code/test commit `453064dced0ba9d3a6d7d100525d6669e6a056f1`, workflow [47765320681](https://github.com/AssayFlux/Sabnam/actions/runs/47765320681). Ancillary research jobs were still running when recorded. |
| 2026-12-07 | Stage 3 information-survival audit | Exact gauge factorization, ideal and finite equivalence relations, rank bound, three-level determinant, public leakage inventory and scope limitations recorded in [Stage 3 report](STAGE_3_INFORMATION_SURVIVING_GAUGE_REDUCTION.md); current fixed-alphabet candidates remain NO-GO. |
| 2026-12-07 | Stage 1 local equation audit | Independent support-branch, no-slip coefficient, gauge-potential, curvature, rectangle-holonomy and coordinate-edge derivations recorded in [the verification report](INDEPENDENT_ROLLING_CONNECTION_VERIFICATION_2026-12-07.md); independent oracle tests added and finalized in code/test commit `afaca607a4d436ff7b3e00685ae392cbb13622f5`. GitHub Actions run [47773865782](https://github.com/AssayFlux/Sabnam/actions/runs/47773865782) passed all 271 tests and worked examples on Python 3.10, 3.11, 3.12 and 3.13. The run's ancillary research/build jobs are tracked separately; they do not alter the local-equation result. External expert review remains open. |
| 2026-12-07 | Documentation consolidation | README, assumptions/security-claims specification, equation-audit checklist, master plan, map, index and gate status committed; README reorganized at `4b265811c5a1d02708a34d921055e1a0c4b49446`; CI run [47763721449](https://github.com/AssayFlux/Sabnam/actions/runs/47763721449) passed on that exact commit across Python 3.10–3.13 |

## 6. Authoritative documents

- [Stage 2 global contact and admissible path model](STAGE_2_GLOBAL_CONTACT_PATH_MODEL.md)
- [Stage 3 information surviving gauge reduction](STAGE_3_INFORMATION_SURVIVING_GAUGE_REDUCTION.md)\n- [Stage 4 parameterized finite-problem feasibility](STAGE_4_PARAMETERIZED_PROBLEM_FEASIBILITY.md)\n- [Stage 5 adversarial cryptanalysis](STAGE_5_ADVERSARIAL_CRYPTANALYSIS.md)
- [Mathematical assumptions and security claims](CRYPTOGRAPHIC_ASSUMPTIONS_AND_SECURITY_CLAIMS.md)
- [Independent rolling-connection verification](INDEPENDENT_ROLLING_CONNECTION_VERIFICATION_2026-12-07.md)\n- [Rolling-connection equation audit](ROLLING_CONNECTION_EQUATION_AUDIT_2026-12-07.md)
- [Documentation map](CRYPTOGRAPHIC_DOCUMENTATION_MAP.md)
- [Cryptographic capabilities index](CRYPTOGRAPHIC_CAPABILITIES_INDEX.md)
- [Security gate status](SECURITY_GATE_STATUS.md)
- [Three-branch source reconciliation](SOURCE_BRANCH_RECONCILIATION.md)
- Attack reports, in order: [Step 1](STEP_1_ATTACK_CAMPAIGN_REPORT.md), [Step 2](STEP_2_STATE_AWARE_ATTACK.md), [Step 3](STEP_3_DP_SCALING.md), [Step 4](STEP_4_FLAT_DIRECTION_REDUCTION.md), [Step 5](STEP_5_GAUGE_REDUCTION.md), [Step 6](STEP_6_GAUGE_SIGNATURE_RECONSTRUCTION.md), [Step 7](STEP_7_RECONSTRUCTION_SCALING.md), [Step 8](STEP_8_GENERIC_DP_PREIMAGE_ATTACK.md)
- [Mathematical reference](SABNAM_COMPLETE_MATHEMATICAL_REFERENCE.md)
