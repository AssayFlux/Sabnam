# SABNAM — Mathematical and Software Traceability

**Author:** Md Safarujjaman  
**Audit date:** 2026-12-06  
**Branch:** Alpha  
**Purpose:** Map the mathematical model to implementation, tests and unresolved assumptions.

## 1. Traceability matrix

| Mathematical item | Software | Tests | Status |
|---|---|---|---|
| Complex scalar flow \(\dot z=i\omega z\) | `complex_flow.py` | `test_complex_flow.py` | Implemented and tested |
| Inverse scalar flow | `complex_flow.py` | `test_complex_flow.py` | Implemented and tested |
| Complex 2×2 matrix construction and operations | `algebra.py` | `test_algebra_transport.py` | Implemented and tested |
| Pauli decomposition/reconstruction | `algebra.py` | `test_algebra_transport.py` | Implemented and tested |
| Pauli commutator identity | `algebra.py` | `test_algebra_transport.py` | Implemented and tested |
| SU(2) rotation lift | `transport.py` | `test_algebra_transport.py` | Implemented and tested |
| Unitary conjugation and inverse | `transport.py` | `test_algebra_transport.py` | Implemented and tested |
| Standard matrix invariant preservation | `transport.py` + `algebra.py` | `test_algebra_transport.py` | Implemented and tested |
| Oloid convex-hull support minimum | `geometry.py` | `test_oloid_geometry.py` | Implemented and tested |
| Signed support-plane gap | `geometry.py` | `test_oloid_geometry.py` | Implemented and tested |
| Active generating-circle minimizers | `geometry.py` | `test_oloid_geometry.py` | Implemented and tested |
| Point/segment exposed-face classification | `rolling.py` | `test_rolling_constraints.py` | Implemented and tested |
| Segment no-slip compatibility iff \(\omega_s\times(x_1-x_0)=0\) | `rolling.py` | `test_rolling_constraints.py` | Derived, proved and tested |
| Constant segment length \(\sqrt3\) for unit radius | `rolling.py` | `test_rolling_constraints.py` | Derived, proved and tested; known prior result |
| Point-contact instantaneous no-slip twist | `rolling.py` | `test_rolling_constraints.py` | Implemented and tested |
| Segment-contact twist reduction and tangent/normal decomposition | `rolling.py` | `test_rolling_constraints.py` | Derived, proved in contact-reduced theory, tested |
| Published contact-angle parameterization and constant contact spacing | `rolling.py` | `test_rolling_constraints.py` | Reproduced and tested against Kuleshov et al. (2011) |
| Published ground-plane contact trajectories \((x_A,y_A),(x_B,y_B)\) | `rolling.py` | `test_rolling_constraints.py` | Reproduced and tested for domain, scale and constant separation |
| Contact-axis winding number for closed planar loops | `rolling.py` | `test_contact_topology.py` | Implemented and tested; standard circle-map degree |
| Published oloid contact-axis direction and zero winding | `rolling.py` | `test_contact_topology.py` | Derived from published trajectories; proved/tested on one cycle |
| Instantaneous pose derivative for supplied angular velocity | `geometry.py`, `rolling.py` | `test_oloid_geometry.py`, `test_rolling_constraints.py` | Implemented and tested |
| Internal matrix transport along a prescribed angular path | `transport.py` | `test_algebra_transport.py` | Implemented; path is externally prescribed |
| Reduced one-coordinate gravity dynamics | dynamics.py | test_oloid_reduced_dynamics.py | Implemented for thin-lamina and homogeneous-solid inertia assumptions |
| Instantaneous two-contact reactions and Coulomb demand | dynamics.oloid_two_contact_reactions | test_oloid_reduced_dynamics.py | Implemented for the reduced two-contact branch; no impacts or mode transitions |
| New geometry-dependent internal-state law | None | None | Open research question |
| Segment-contact twist reduction | `rolling.py` | `test_rolling_constraints.py` | Proved for the stated rigid-body contact model; novelty not established |
| Endpoint factorization of orientation-only matrix transport | `transport.py` | `test_algebra_transport.py` | Proved; standard SU(2) conjugation consequence |
| Contact-axis winding integer and homotopy invariance | `rolling.py` | `test_contact_topology.py` | Proved as standard degree of a circle map |
| Zero winding on published Kuleshov one-cycle branch | `rolling.py` | `test_contact_topology.py` | Derived, proved and tested for that parameter interval only |
| New invariant or theorem beyond established structures | None | None | Not established |
| Cryptographic primitive/security reduction | None | None | Not implemented |

## 2. Mathematical assumptions

1. The solid is exactly \(B=\operatorname{conv}(C_1\cup C_2)\) for the two unit circles defined in the mathematical foundation.
2. The support plane is fixed and has a nonzero normal; the normal is normalized before computing the body-frame support direction.
3. The body is rigid and contact is ideal no-slip.
4. The spatial twist convention is \(\dot R=\widehat\omega_sR\), \(\dot p=\omega_s\times p+v_s\).
5. In the general instantaneous rolling-kinematics API, angular velocity is supplied by the caller. The separate reduced Lagrangians derive theta acceleration for the thin-lamina and homogeneous-solid mass models on the stated two-contact, gravity-only branch.
6. The internal matrix state follows standard unitary-conjugation transport along the prescribed orientation path.

## 3. What the tests establish

Automated tests check the listed numerical code paths and standard identities within floating-point tolerances. They do not constitute formal verification, prove every statement in the documentation, validate a physical rolling trajectory, establish mathematical novelty, or demonstrate cryptographic security.

The support-face and segment compatibility propositions have written mathematical proofs in `research/MATHEMATICAL_FOUNDATION_CONTACT_CLOSURE.md` and `research/SABNAM_CONTACT_REDUCED_THEORY.md`. The contact-axis winding proof and endpoint-factorization result are in the latter document. The code tests are numerical consistency checks, not formal verification.

## 4. Full 3D physical dynamics still required

Beyond the reduced one-coordinate equations and instantaneous reaction diagnostic, a full 3D force-driven rolling model requires, at minimum:
- a mass distribution or inertia tensor in body coordinates;
- a precise gravity vector and external forces/torques;
- a contact reaction model and friction assumptions;
- initial pose and angular/translational velocity;
- a derivation of the constrained equations of motion;
- existence/uniqueness conditions and a numerical integration method;
- validation against published oloid rolling results.

These are physical assumptions and measurements, not free mathematical choices. They must not be guessed to make the model appear complete.

## 5. Research novelty gate

The existing Pauli, SU(2), SE(3), unitary-conjugation, circle-map degree and rigid-body no-slip equations are standard. The contact-reduced propositions are derived for this model, but novelty is not established. A new contribution requires equivalence checks against known theories, a proof or counterexample, literature comparison and independent review.

## 6. Reproducibility record

The expanded mechanics implementation at commit d43fddb6d7db505f89c94fc71a7d615ecb6def91 passed 102 tests on Python 3.10–3.13. The Python 3.12 job also built source/wheel distributions and passed Twine validation; all eight worked examples passed. A passing workflow is software evidence, not a mathematical novelty certificate.



## Newton–Euler mechanics baseline (2026-12-05)

| Mathematical object | Implementation | Tests / scope |
|---|---|---|
| \(I_w=RI_bR^T\) | dynamics.newton_euler_acceleration | body-to-world inertia transformation |
| \(m a=F_a+mg\) | dynamics.newton_euler_acceleration | translational force and gravity test |
| \(\dot\omega=I_w^{-1}(\tau-\omega\times I_w\omega)\) | dynamics.newton_euler_acceleration | spherical and asymmetric inertia tests |
| \(\sum f_j,\sum(x_j-c)\times f_j\) | dynamics.contact_wrench | force and moment aggregation test |
| \(v+\omega\times(x-c)\) | dynamics.sticking_contact_residual | exact zero-residual test |

This layer evaluates accelerations only after an external wrench is supplied. It does not infer contact forces or solve complementarity/friction.


## Reduced oloid Lagrangians (two distinct mass models)

| Mathematical object | Implementation | Validation |
|---|---|---|
| \(I_b=MR^2\operatorname{diag}(5/8,1/4,5/8)\) | dynamics.oloid_two_lamina_inertia_tensor | parallel-axis result test |
| \(T=\frac12A(\theta)\dot\theta^2\) | dynamics.oloid_reduced_mass_coefficient | closed-form value and even symmetry |
| \(A'(\theta)\) | dynamics.oloid_reduced_mass_derivative | central finite-difference comparison |
| \(V(\theta)=MgR(2+\cos\theta)/(4\cos(\theta/2))\) | dynamics.oloid_reduced_potential_energy | normalized plane height and derivative regression |
| \(A\ddot\theta+\frac12A'\dot\theta^2+V'=0\) | dynamics.oloid_reduced_acceleration | Lagrange residual identity |

The reduced equation is restricted to the open Kuleshov parameter interval and the selected mass model on the ideal two-contact branch. Both thin-lamina and homogeneous-solid variants are implemented; neither has yet been validated against physical measurements.

| Fixed-step RK4 integration and energy drift | dynamics.integrate_oloid_reduced | trajectory sample count and decreasing maximum energy error under step refinement |


## Homogeneous solid convex-hull model

| Mathematical object | Implementation | Validation |
|---|---|---|
| Exact \(I_\parallel,I_\perp\) from elliptic integrals | dynamics.oloid_homogeneous_solid_inertia_tensor | published Huisman (2026) values |
| \(K(3/4),E(3/4)\) | dynamics._oloid_complete_elliptic_ke | principal-moment regression values |
| Solid-body \(A(\theta)\) and \(A'(\theta)\) | dynamics.oloid_solid_reduced_mass_coefficient / derivative | finite-difference derivative test |
| Solid-body reduced acceleration and RK4 | dynamics.oloid_solid_reduced_acceleration / integrate_oloid_solid_reduced | energy-drift refinement test |

The exact inertia is prior art, not a SABNAM result. The reduced equation remains conditional on the published one-coordinate ideal two-contact branch.


## Instantaneous contact reactions and Coulomb demand

| Mathematical object | Implementation | Validation |
|---|---|---|
| Reduced body angular velocity/acceleration | dynamics.oloid_two_contact_reactions | wrench compatibility residual |
| Net contact force and torque | dynamics.oloid_two_contact_reactions | recovered force/moment from returned point forces |
| One-dimensional self-stress split | scalar lambda minimization in dynamics.oloid_two_contact_reactions | finite outputs and force/torque closure |
| Minimum Coulomb coefficient | result.minimum_friction_coefficient | finite output and force/torque closure |

This is an instantaneous two-contact feasibility calculation, not a hybrid contact integrator. It assumes the reduced ideal rolling state and two active point contacts.


## Reconstructed 3D pose trajectory

| Mathematical object | Implementation | Validation |
|---|---|---|
| Quaternion body-to-world kinematics | dynamics.integrate_oloid_pose | support normal maps to world vertical |
| COM translation from no-slip twist | dynamics.integrate_oloid_pose | both contact points remain on the fixed plane |
| Instantaneous no-slip velocity | dynamics.integrate_oloid_pose | contact material-point velocity residual |
| Energy and reaction diagnostics along path | dynamics.integrate_oloid_pose | bounded short-run energy drift; positive normals |

This is a 3D pose reconstruction of the one-coordinate reduced branch. It is not an independently solved six-degree-of-freedom contact-complementarity system and does not handle impacts or contact-mode transitions.


## Signed endpoint continuation

| Mathematical object | Implementation | Validation |
|---|---|---|
| \(\sin(\theta/2)=(\sqrt3/2)\sin\chi\), all real \(\chi\) | dynamics.oloid_extended_contact_frame | contact geometry tests on both signed sheets |
| Signed support component \(q_3=\sqrt3\cos\chi\) | dynamics.oloid_extended_contact_frame | unit normal and exposed-face equality |
| Contact segment \(\|r_B-r_A\|=\sqrt3R\) | dynamics.oloid_extended_contact_frame | constant length over both sheets |
| Positive metric \(g=\sqrt{A}|\theta_\chi|\) | dynamics.oloid_endpoint_regularized_metric | finite endpoint and periodicity tests |
| \(\dot\chi=u/g,\ \dot u=-V_\theta\theta_\chi/g\) | dynamics.oloid_endpoint_regularized_rhs | finite RHS and reduced energy tests |
| Finite body angular velocity | dynamics.oloid_extended_angular_velocity_body | two-sided continuity at both endpoints |
| Reduced continuation through chart edge | dynamics.integrate_oloid_extended_reduced | both mass models, energy and refinement |
| 3D pose continuation | dynamics.integrate_oloid_extended_pose | both contact gaps/no-slip residuals, sampled normal reactions/friction demand, quaternion and pose refinement |
| Closed-form signed metric derivative \(g_\chi\) | dynamics.oloid_endpoint_regularized_metric_derivative | centered finite-difference comparison for both mass models |
| Square-root mass scaling of \(g\) and \(g_\chi\) | dynamics.oloid_endpoint_regularized_metric / derivative | mass 1 versus mass 4 scaling regression |
| Signed-branch angular acceleration | dynamics.oloid_extended_two_contact_reactions | analytic derivative of \(K\dot\chi\hat d\) and wrench compatibility |
| Extended two-contact reactions | dynamics.oloid_extended_two_contact_reactions | force and moment closure at interior and endpoint states |
| Extended Coulomb self-stress minimizer | dynamics.oloid_extended_two_contact_reactions | independent 1001-point grid comparison for both mass models |
| Unilateral normal-load coefficients and speed interval | dynamics.oloid_extended_unilateral_speed_interval | affine gravity/quadratic-speed reconstruction and below/above-threshold reaction checks |
| Full signed contact-axis turning density and zero winding | dynamics.oloid_extended_contact_axis_turning_density | finite-difference derivative check and full-cycle quadrature

The extended coordinate continues the same two-segment support face across the signed sheets. It does not switch to point contact and does not solve unilateral complementarity, impacts, stick-slip or reaction feasibility on the extended path.


## Published kinematics and reconstructed pose validation update

| Claim / equation | Source or implementation | Automated evidence |
|---|---|---|
| Published contact segment length \(AB=\sqrt3R\) | Kuleshov et al. (2011), rolling.oloid_contact_parameterization | test_published_contact_parameterization_has_constant_segment_length |
| Ground-plane A/B contact trajectories | Kuleshov et al. (2011), rolling.oloid_contact_trajectories | test_published_ground_contact_curves_match_their_analytic_relations |
| Two simultaneous point-contact no-slip constraints | dynamics.integrate_oloid_pose | test_3d_pose_integrator_preserves_support_plane_and_no_slip; test_3d_pose_has_both_contact_points_fixed_and_energy_converges |
| Quaternion normalization and 3D integration refinement | dynamics.integrate_oloid_pose | test_3d_pose_quaternion_and_trajectory_errors_converge_under_refinement |
| Reproducible command-line diagnostics | examples/published_kinematics_validation.py | executed in Alpha CI |

The pose model remains a reconstruction on one reduced branch. These tests do not validate the post-boundary contact transition, a full complementarity solver, or a real specimen. The independent benchmark and experiment gates are documented in research/VALIDATION_AND_MILESTONE_GATES.md.


The instantaneous two-contact self-stress minimizer is additionally checked against an independent 1001-point grid over its admissible cancellation interval for both mass models (`test_contact_self_stress_friction_minimum_beats_independent_grid`). This validates the scalar minimizer against a numerical oracle on tested states; it does not validate a distributed contact traction or a time-dependent hybrid contact law.


The signed-branch reaction diagnostic is instantaneous. It reports negative normal loads as infeasible and does not clip them, but it does not integrate complementarity, impacts or stick-slip. Its current evidence is pointwise wrench closure and scalar self-stress minimization on tested states, not proof of continuous contact persistence.



## Numerical reliability additions — 2026-12-05

| Claim | Implementation | Verification | Boundary |
|---|---|---|---|
| Quaternion sign invariance in adaptive error | `integration._quaternion_distance` and `_scaled_error` | Antipode regression | Does not prove global adaptive error bounds |
| One-contact frictionless impact impulse | `rigid_impact.resolve_frictionless_simultaneous_impact` | Deterministic randomized effective-mass analytic oracle | Not a general independent multi-contact LCP solver |
| Mass/inertia scale covariance | Rigid impact active-set scaling | Factors \(10^{-9}\) through \(10^9\), with proportionally scaled mass and inertia | Does not cover all length/time scaling or near-singular multi-contact systems |
| Adaptive maximum error meaning | `AdaptiveStatistics.maximum_scaled_error` | Implementation docstring and tests | Maximum over all trial steps, including rejected trials |


## 7. Consolidated modules and newly added verification cases (2026-12-06)

| Model / implementation | Primary module | Test/benchmark location | Evidence status |
|---|---|---|---|
| Regularized finite-site contact ODE | `src/sabnam/compliant_contact.py` | `tests/test_compliant_contact.py` | Model implemented; theorem scoped to this vector field |
| Adaptive RK4 step-doubling | `src/sabnam/integration.py` | `tests/test_integration.py` | Quaternion SO(3) error metric implemented; stiff reference case added, execution pending |
| Frictionless instantaneous impact LCP | `src/sabnam/rigid_impact.py` | `tests/test_rigid_impact.py` | Finite active-set solver implemented; independent test-only two- and three-contact oracles added, execution pending |
| Inertia validation/inversion | `src/sabnam/dynamics.py` | `tests/test_dynamics.py` | Scaled Cholesky and binary64 representability guard implemented |
| All standalone examples | `examples/*.py` | `scripts/reproduce_examples.py` | Runner added; execution pending |
| Declared numerical benchmark cases | `benchmarks/benchmark_manifest.json` | Per-case test modules listed in manifest | Configuration/metric manifest added; no result values fabricated |

The active, consolidated equations and proofs are in `research/SABNAM_COMPLETE_MATHEMATICAL_REFERENCE.md`. The reproducibility commands and reporting fields are in `research/COMPUTATIONAL_REPRODUCIBILITY.md`. The two-step implementation record is in `research/STEP_1_AND_2_IMPLEMENTATION_RECORD.md`.

## 8. Scope note

Physical specimen validation, specimen-specific traction calibration, measured trajectories and experimental replication are explicitly out of scope. The phrase “full 3D physical dynamics still required” in older historical notes refers to a possible mathematical model extension, not a request for specimen experiments; the current project does not claim a general 3D rigid contact solver.

## 9. Finite symbolic rolling-path model — 2026-12-07

| Mathematical item | Software | Tests | Status |
|---|---|---|---|
| Point-contact translational one-form on the local chart | `src/sabnam/rolling_holonomy.py` | `tests/test_crypto_research.py` | Implemented; local curvature and rectangle formula tested |
| Exact a-coordinate edge integral with named arctangent terms | `src/sabnam/rolling_path_words.py` | `tests/test_rolling_path_words.py` | Implemented; independently checked against midpoint quadrature |
| Exact b- and c-coordinate edge integrals | `src/sabnam/rolling_path_words.py` | `tests/test_rolling_path_words.py` | Implemented; independently checked against midpoint quadrature |
| Rational SU(2) endpoint for Rz(c)Ry(b)Rx(a) | `src/sabnam/rolling_path_words.py` | `tests/test_rolling_path_words.py` | Implemented; exact unit norm tested |
| Unit-radius contact-plane height | `src/sabnam/rolling_path_words.py` | `tests/test_rolling_path_words.py` | Implemented on the certified local chart |
| Formal endpoint serialization and bounded preimage enumeration | `src/sabnam/rolling_path_words.py` | `tests/test_rolling_path_words.py` | Implemented; syntax-key equality only, semantic arctangent equality unresolved |

The code commit `4e2dbce3ff079224500075c70a64ecacac9f25e9` passed GitHub Actions run [47734672871](https://github.com/AssayFlux/Sabnam/actions/runs/47734672871) on Python 3.10–3.13; Python 3.12 collected and passed 226 tests. This evidence verifies selected implementation behaviour, not global contact-mode completeness or cryptographic security.

## 10. Canonical fixed-point rolling endpoint — 2026-12-07

| Mathematical/computational item | Software | Tests | Status |
|---|---|---|---|
| Bounded rational half-angle domain (16-bit numerator/denominator, |t|<1/100) | `src/sabnam/rolling_path_words.py` | `tests/test_rolling_path_words.py` | Enforced by input validation |
| Maximum 64 coordinate-edge controls | `src/sabnam/rolling_path_words.py` | `tests/test_rolling_path_words.py` | Enforced by finite endpoint API |
| Fixed 12-term rational arctangent polynomial | `src/sabnam/rolling_path_words.py` | Fixed-point endpoint tests | Exact rational arithmetic |
| Alternating-series error bound | `src/sabnam/rolling_path_words.py` | Runtime bound guard | Computes exact rational coefficient-weighted bound; rejects if >= half an output unit |
| Seven-integer 128-fractional-bit endpoint | `src/sabnam/rolling_path_words.py` | `tests/test_rolling_path_words.py` | Canonical deterministic integer tuple |
| Fixed-width byte serialization | `src/sabnam/rolling_path_words.py` | `tests/test_rolling_path_words.py` | Exactly 168 bytes: seven signed 192-bit big-endian integers; overflow rejected |
| Canonical endpoint decoder | `src/sabnam/rolling_path_words.py` | `tests/test_rolling_path_words.py` | Strict 168-byte input, signed decoding and exact object round-trip |
| Nearest/ties-to-even quantization | `src/sabnam/rolling_path_words.py` | Fixed-point endpoint tests | Deterministic integer rounding |
| Bounded finite-endpoint preimage search | `src/sabnam/rolling_path_words.py` | `tests/test_rolling_path_words.py` | Exact equality of finite integer tuples; exhaustive small-instance baseline |

The fixed-point output is an explicitly defined approximation to the exact real mechanical endpoint. Its quantization collisions are part of the function and must be measured. This implementation does not establish a cryptographic hardness assumption.

## 11. Finite endpoint structural attack — 2026-12-07

| Attack claim | Reproduction | Result |
|---|---|---|
| One-coordinate length-two words can have equivalent endpoints | `test_fixed_point_attack_exposes_same_coordinate_endpoint_equivalence` | Exact symbolic equality implies identical fixed-point endpoint integers |
| Search-space and endpoint multiplicity for alphabet `((a,+1/5000),(a,-1/5000))), length 2 | `finite_coordinate_path_preimages` | Four words, two distinct endpoints, multiplicity two each |

The attack is restricted to a single Euler coordinate with the other two fixed. It is a negative-control result, not a proof that mixed-axis endpoint reconstruction is easy.

## 12. Mixed-axis finite endpoint collision census

| Item | Implementation | CI invocation | Status |
|---|---|---|---|
| Six-control mixed-axis alphabet with rational half-angle steps | `benchmarks/rolling_path_endpoint_attack.py` | Tests workflow, Python 3.12 only | Deterministic exhaustive census for word lengths 1, 2 and 3 |
| Endpoint multiplicity and collision counts | `enumerate_finite_coordinate_path_endpoints` | Same benchmark step | Reports total words, distinct endpoint tuples, excess colliding words, maximum multiplicity and histogram |
| Adjacent-axis reduced-word counts | `reduce_consecutive_same_axis_controls` | Same benchmark step | Reports distinct rewrite-normal-form words; residual collisions remain after this reduction |

## 13. Exact adjacent same-axis path reduction

| Item | Implementation | Test | Status |
|---|---|---|---|
| Collapse consecutive controls on the same Euler axis to the final target | `reduce_consecutive_same_axis_controls` in `src/sabnam/rolling_path_words.py` | `test_consecutive_same_axis_reduction_preserves_exact_symbolic_endpoint` | Exact symbolic endpoint equality verified on a mixed coordinate-edge word |
