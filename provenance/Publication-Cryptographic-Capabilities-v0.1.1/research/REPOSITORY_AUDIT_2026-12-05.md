# SABNAM Repository Audit

**Audit date:** 2026-12-05  
**Audited branch:** main  
**Repository:** AssayFlux/Sabnam  
**Researcher:** Md Safarujjaman  
**Audit type:** Documentation, mathematical consistency, software scope, reproducibility and research-integrity audit

## 1. Executive summary

The repository contains a small Python package, a five-test reference suite, a GitHub Actions workflow, project metadata, and a growing set of mathematical documents.

The three mathematical steps are now documented:
1. a candidate rigid-pose/internal-state space;
2. the standard matrix algebra \(M_2(\mathbb C)\) and its SU(2)-based rotation action;
3. prescribed-path matrix transport, its inverse, standard invariants and general rolling-contact conditions.

The central audit finding is that the mathematical documentation is more advanced than the implementation. The Python package currently implements only the scalar complex-rotation reference equation. It does not implement the oloid, SE(3) motion, matrix algebra operations, or the Step 3 transport model.

The second major finding is scientific: the current Step 2 and Step 3 constructions are standard mathematics. The Step 3 commutator equation is a special isospectral/conjugation flow. The repository must keep the novelty boundary explicit.

The README and research plan contained stale statements that Step 2 was the next task. Those are replaced or reconciled by this audit update.

## 2. Repository metadata observed

| Item | Observed state |
|---|---|
| Repository | AssayFlux/Sabnam |
| Default branch | main |
| Visibility | Public |
| Archived | No |
| Distribution name | Sabnam (normalized by PyPI to `sabnam`) |
| Import package | sabnam |
| Package version | 0.1.0 |
| Python requirement | 3.10 or newer |
| Build backend | Hatchling |
| Software license (as observed 2026-12-05) | MIT (historical finding; superseded 2026-12-06) |
| Test framework | pytest |
| CI matrix | Python 3.10, 3.11, 3.12 and 3.13 |
| Distribution build | Configured on Python 3.12 |
| Citation metadata | CITATION.cff, version 0.1.0 |

The metadata values above were read from the repository's main branch during this audit.

## 3. Software inspection

### 3.1 Current public API

The package exports two functions:

- complex_rotation
- inverse_complex_rotation

The forward function evaluates the analytic solution

\[
z(t)=z_0e^{i\omega t}
\]

for constant real angular velocity. The inverse function applies the negative-time rotation.

### 3.2 Current test coverage

The visible test module contains five tests:

1. agreement with the closed-form complex exponential;
2. preservation of complex magnitude;
3. recovery of the initial value by the inverse;
4. negative-time backward evolution;
5. rejection of non-finite angular velocity and time.

These tests cover the implemented scalar baseline. They do not test the Step 2 or Step 3 mathematical specifications.

### 3.3 Numerical and API limitations

- The implementation uses Python's standard complex arithmetic and floating-point exponential.
- It checks that angular velocity and elapsed time are finite.
- It does not establish arbitrary-precision or exact symbolic behaviour.
- It does not implement a numerical integrator.
- It does not expose matrix, pose, contact or rolling APIs.
- The tests do not yet include randomized/property-based coverage, large-phase stress cases, invalid input-type cases, or a distribution-install smoke test outside the CI build.
- The mathematical matrix transport example is documentation, not an implemented or tested package feature.

### 3.4 CI observation

The repository's configured GitHub Actions test workflow completed successfully for the audited main-branch commit on 5 December 2026. The workflow is configured to test Python 3.10–3.13 and build a distribution on its Python 3.12 matrix entry.

A successful workflow is evidence that the configured test/build jobs passed for that commit. It is not proof of mathematical correctness, literature completeness, or correctness of unimplemented equations.

## 4. Mathematical consistency audit

### Step 1 — State space

The candidate space \(SE(3)\times\mathbb C^m\) has real dimension \(6+2m\). Specializing to \(m=4\) gives \(SE(3)\times M_2(\mathbb C)\), with real dimension 14.

The oloid's two-circle convex-hull construction is consistent with the established definition: equal unit circles in perpendicular planes, each passing through the other's centre.

**Finding:** internally consistent as a candidate configuration/internal-data space. It is not a complete mechanical phase space and does not yet include velocity, momentum, forces or a contact constraint.

### Step 2 — Algebra and spatial action

The algebra \(M_2(\mathbb C)\), Pauli basis and action \(X\mapsto UXU^\dagger\) are standard. The two SU(2) lifts \(U\) and \(-U\) give the same conjugation action.

**Finding:** coherent as a reference representation. Translation acting trivially is a modelling choice, not a consequence of oloid mechanics.

### Step 3 — Dynamics and invariants

The co-moving definition \(Y=U^\dagger XU\) gives

\[
\dot X-[\Omega,X]=U\dot YU^\dagger.
\]

The baseline choice \(\dot Y=0\) gives

\[
\dot X=[\Omega,X].
\]

For skew-Hermitian \(\Omega\), the propagator is unitary, so the evolution is a similarity transformation. Its inverse and preservation of trace, determinant and spectrum follow from that fact.

**Finding:** the derivation is consistent with standard unitary-conjugation and isospectral-flow theory. It should not be described as a novel differential law or a new invariant theorem.

### Contact condition

For a body-fixed point \(b\), world position is \(x=Rb+p\), and spatial velocity is \(\dot x=\omega_s\times x+v_s\). Setting this to zero at an ideal no-slip contact point gives the documented condition.

**Finding:** correct as a general instantaneous rigid-body contact condition, subject to an accurately defined contact set. It does not determine a trajectory by itself. The actual oloid contact geometry and mechanical model must be supplied.

## 5. Documentation audit findings

### Issues corrected in this update

- The README's roadmap said Step 2 was still the next task despite Step 2 and Step 3 documents being present.
- The README did not adequately distinguish documented mathematics from implemented software.
- The README did not explain the purpose of SABNAM through a worked example.
- The README's repository map did not include the full Step 2 and Step 3 specifications.
- The research plan described the model as if the core state and algebra were still entirely unspecified.
- The preliminary note's early conclusion did not clearly reflect completion of the three-step reference construction.

### New documentation added

- Worked examples and intended-use guide.
- Literature and novelty audit.
- This repository audit.
- Mathematical/software traceability matrix.

### Remaining documentation work

- Add a glossary with consistent notation and frame conventions.
- Add a bibliography file with verified full metadata and stable identifiers.
- Keep the mathematical/software traceability table in IMPLEMENTATION_TRACEABILITY.md current as equations are implemented or tests are added.
- Add a reproducibility protocol for future numerical rolling experiments.
- Keep a dated changelog of mathematical assumptions and rejected models.

## 6. Research integrity and originality finding

The current reference construction is a coherent author-led research formulation, but its individual mathematical components are established. In particular, the matrix commutator evolution is a standard isospectral form. The oloid's geometry and no-slip motion also have prior literature.

The repository should describe its current status as:

**“An exploratory mathematical research programme by Md Safarujjaman, documenting a geometric–algebraic reference model inspired by oloid geometry and investigating whether a genuinely new contact-dependent coupling or theorem can be established.”**

It should not say that SABNAM has already invented a new algebra, new invariant, new rolling law, or quantum-resistant cryptosystem.

The targeted literature review is not exhaustive. A formal novelty claim requires broader database searches, exact comparison of definitions and proofs, and independent mathematical review.

## 7. Recommended next implementation sequence

1. Add tests for Pauli decomposition/reconstruction and the SU(2) rotation action.
2. Add a small matrix-transport reference implementation only after choosing a stable API and documenting frame conventions.
3. Test forward transport, inverse transport, group composition and standard invariant preservation.
4. Implement the oloid geometry independently of the matrix state.
5. Reproduce published oloid contact curves and no-slip kinematics before adding new internal-state coupling.
6. Add numerical integration only after the mechanical equations and initial conditions are explicit.
7. Keep experimental code separate from any future security-related implementation.

Do not implement an arbitrary contact-dependent term merely to create a distinctive-looking equation.

## 8. Release-readiness assessment

| Area | Audit assessment |
|---|---|
| Project identity and authorship | Clear |
| README overview | Rewritten for clarity and status accuracy |
| Three-step mathematical documentation | Present |
| Literature/novelty boundary | Preliminary audit added; not exhaustive |
| Scalar reference implementation | Present |
| Scalar tests | Present; five test cases observed |
| Matrix transport implementation | Not present |
| Oloid geometry/rolling implementation | Not present |
| Reproducible physical simulation | Not present |
| Cryptographic security | Not established |
| CI | Configured workflow passed for audited commit |
| Publication readiness | Not ready as a results paper |
| General software release readiness | Pre-alpha; package/build workflow exists, but broader API and documentation remain limited |

## 9. Final audit conclusion

The repository is suitable as an openly documented exploratory research project and software scaffold. It is not yet a complete mathematical software system or a validated new theory.

The most important improvement is now in place: the public-facing explanation, worked examples, literature boundaries and repository audit distinguish what the project proposes, what established mathematics supplies, what the current package actually implements, and what still needs to be discovered.

The next milestone should be a reproducible oloid-kinematics reproduction and a precise research-gap statement—not an unsupported novelty claim.


## 11. Alpha follow-up audit — contact-reduced theory

This section supersedes the earlier implementation snapshot where it described only the initial scalar complex-flow package. The earlier sections remain as a historical audit record.

The current Alpha branch additionally contains:
- matrix algebra, Pauli coordinates and SU(2) transport;
- analytic oloid support geometry and point/segment contact classification;
- instantaneous no-slip twist evaluation and published oloid contact trajectory formulas;
- a formal contact-reduced theory with segment-twist, endpoint-factorization and winding propositions;
- the zero-winding corollary for every closed path within the published horizontal-plane contact-axis image;
- contact-axis winding estimator and direct published-axis function;
- runnable examples and Mermaid architecture/proof diagrams.

The verified Alpha commit 7e8681938a4348d03e03ef8f672a3eb0e396d639 passed 78 tests on Python 3.10–3.13. All three worked examples also executed successfully on each matrix version. Python 3.12 additionally built source/wheel distributions and passed Twine validation. The workflow is configured to keep running the tests, examples and distribution checks.

Scientific limitations remain: no force-driven rolling solver, no complete classification of all contact-mode transitions or winding reachability, no demonstrated theorem-level novelty, and no cryptographic primitive or hardness claim. The new mathematical work is a formal reference model and derived corollary from published oloid equations, not proof of a new mathematical discipline.


## 12. Alpha validation update

This section supersedes the historical implementation snapshot in Sections 2–9. Alpha now includes matrix algebra and SU(2) transport, oloid support/contact geometry, published contact-trajectory reproduction, reduced thin-lamina and homogeneous-solid Lagrangians, instantaneous two-contact reaction/friction diagnostics, finite endpoint chart, and a quaternion-based pose reconstruction on the open reduced branch.

Additional tests now check the published contact-trace identities, constant \(\sqrt3R\) contact-segment length, both contact-point no-slip residuals, support-plane gaps, quaternion normalization and pose-integration refinement. A new runnable example is included in examples/published_kinematics_validation.py.

The pose integrator is not a general hybrid Newton–Euler solver. The two-contact force routine is an instantaneous self-stress/friction diagnostic. No contact-mode transition, unilateral complementarity/impact solver, full-cycle reconstruction, independent published dynamic-data match, or experimental validation is established. The ENOC Figure 3 qualitative speed-waveform observation is now explicitly recorded as a future comparison target, with missing parameter/data limitations documented in research/VALIDATION_AND_MILESTONE_GATES.md.

All earlier claims in this file about the package containing only five tests or only a scalar complex-flow implementation are historical and must not be used as the current Alpha status.


## 10. Signed two-contact endpoint continuation update (2026-12-05)

The former endpoint was revisited using the signed chart coordinate
\[
\sin(\theta/2)=\frac{\sqrt3}{2}\sin\chi,\qquad q_3=\sqrt3\cos\chi.
\]
The sign change is essential: retaining the nonnegative square root would create a false cusp in the body support normal and second contact point. With the signed term, the same two-point exposed support segment continues across the chart edge; its length remains \(\sqrt3R\), both endpoints have equal support value, and the body angular velocity has a finite \(\chi\)-coordinate expression.

The Alpha branch now implements:
- \`oloid_extended_contact_frame\`;
- \`oloid_extended_angular_velocity_body\`;
- extended \`oloid_endpoint_regularized_metric\` and \`oloid_endpoint_regularized_rhs\`;
- \`integrate_oloid_extended_reduced\`;
- \`integrate_oloid_extended_pose\`, including recorded support gaps and both material no-slip residuals;
- \`tests/test_oloid_extended_contact_branch.py\`;
- \`examples/extended_contact_branch.py\`, included in CI.

The exact CI run for code/test commit \`198d8e3139c9760234bcd102e1322dcc17fd973f\` passed 126 tests on Python 3.10, 3.11, 3.12 and 3.13; all worked examples passed; Python 3.12 built both distributions and passed Twine validation. The extended pose example reported maximum support-gap residuals below \(2.4\times10^{-15}\) and maximum no-slip residuals below \(1.2\times10^{-16}\) for the two tested mass models.

**Interpretation boundary:** this is a same-segment signed-sheet continuation, not a point-contact transition or hybrid contact solver. The instantaneous reaction/friction diagnostic is still restricted to the original open theta branch. Reaction feasibility on the extended sheets, unilateral complementarity, impact, stick-slip, independent benchmark agreement, physical experiment and mathematical novelty remain open. Documentation-only commits after the tested code/test commit do not alter the validated code, but the latest repository head still requires its own CI run before release.


## 11. Signed-branch reaction feasibility update (2026-12-05)

The extended pose integrator now records, at every output sample, the two reconstructed normal reactions and the minimum local Coulomb-friction demand. The pointwise signed-branch reaction solver uses the analytic derivative of the positive metric and differentiates the finite body angular velocity; it checks the two-point wrench compatibility condition before solving the self-stress split.

The test suite now includes:
- finite-difference verification of the analytic metric derivative for both mass models;
- explicit \(\sqrt{M}\) scaling checks, including at the endpoint;
- force and moment closure at interior and chart-edge states;
- independent 1001-point grid comparisons for the self-stress friction minimizer;
- a low-speed gravity-driven trajectory with positive sampled normal reactions for both mass models;
- a zero-gravity, nonzero-speed counterexample where one reconstructed normal reaction is negative, correctly reporting loss of unilateral feasibility rather than clipping the load.

The exact code/test commit \`53543fb22bbed54f4af3e2c01e6263754936b7ee\` passed **151 tests** on Python 3.10–3.13. All worked examples passed; Python 3.12 built the sdist and wheel and both passed Twine validation. CI run: https://github.com/AssayFlux/Sabnam/actions/runs/47534019580.

For the runnable low-speed extended pose example, maximum support-gap residuals were \(2.34\times10^{-15}\) or smaller and maximum two-contact no-slip residuals were \(1.20\times10^{-16}\) or smaller. The minimum sampled normal reactions were \(0.1616445\) (solid) and \(0.1671320\) (thin-lamina); maximum sampled friction demands were \(0.100598\) and \(0.095433\), respectively, for the example's stated parameters.

**Scientific boundary:** these are sampled pointwise diagnostics on two selected trajectories. The negative-normal counterexample proves that kinematic continuation is not universally unilateral-contact feasible. Positive sampled reactions do not prove positivity between samples or for all initial conditions. No time-dependent complementarity, impact, stick-slip or distributed traction solver is implemented. The manuscript remains a draft; mathematical novelty and independent validation remain open.


## 12. Full signed contact-axis turning result (2026-12-05)

The signed two-contact frame yields the exact turning density
\[
\rho(\chi)=n_b\cdot(\hat d_b\times\hat d_{b,\chi})
=2-\frac{4}{4-3\sin^2\chi}.
\]
For a no-slip pose lift, the world contact-axis derivative has no additional rotational term because the body angular velocity is parallel to the contact axis. The full signed cycle therefore has net angular increment
\[
\int_0^{2\pi}\rho(\chi)\,d\chi
=4\pi-4\int_0^{2\pi}\frac{d\chi}{4-3\sin^2\chi}
=0.
\]
This proves closure and zero winding for the geometric signed branch. The implementation \`oloid_extended_contact_axis_turning_density\` is tested against centered finite differences and full-cycle quadrature.

The code/test commit \`6b89b91b56d77a660c5582bf37ae1d07fe0b4bca\` passed 153 tests across Python 3.10–3.13, all worked examples, and Python 3.12 source/wheel build plus Twine validation. CI run: https://github.com/AssayFlux/Sabnam/actions/runs/47534383925.

**Interpretation:** this is a branch-specific kinematic corollary, not a claim of a new general topological invariant. It does not imply physical reachability for every initial condition; the negative-normal counterexample remains. A full prior-art comparison with geometric phase and rolling-constraint literature is still required before any novelty statement.


## 13. Latest code/test validation snapshot

The research/code state is maintained on the sole branch \`Alpha\`. Code/test commit \`9cb12b783b2101dd518f2672c5d69999f9a5f657\` passed GitHub Actions run 47534691777: 153 tests on Python 3.10–3.13, all worked examples, Python 3.12 sdist/wheel build, and Twine validation for both distributions. The current later Alpha commits in the audit/masterplan records are documentation-only; they do not alter the validated source or tests.


## 14. Latest integrated manuscript/example validation

The code and documentation snapshot at commit \`e4e8ac562865114694749a0c1c9a604374385e86\` passed CI run 47535240847: 153 tests on Python 3.10–3.13, every worked example including the new full signed contact-axis winding example, Python 3.12 source/wheel builds, and Twine validation for both distributions.

The winding example's 20,000-interval trapezoidal integral returned \(-2.23\times10^{-16}\) radians, corresponding to winding \(-3.55\times10^{-17}\), consistent with the exact zero result. The new geometric-phase bibliography and manuscript workspace files are documentation-only; no DOI, release tag or publication claim was created.


## 15. Unilateral speed interval and latest-head CI

The exact latest Alpha head \`21ec8cac83623e0f96641ca197f504dfc93c7b0f\` passed CI run 47535608074: **163 tests** on Python 3.10–3.13, all examples, Python 3.12 source/wheel builds, and Twine validation.

The new pointwise normal-load interval is
\[
N_i(\chi,u,G)=G A_i(\chi)+u^2B_i(\chi).
\]
For the example parameters \(M=1\), \(R=0.8\), \(G=0.5\), at \(\chi=\pi/2\), the maximum absolute arc speeds retaining nonnegative endpoint normal reactions are approximately \(0.5277276\) for the solid model and \(0.5033866\) for the thin-lamina model. These are model-specific pointwise limits, not measured physical limits. The extended pose example separately reports sampled normal reactions and minimum Coulomb demands along its low-speed trajectory.

The interval is exact for the stated reduced Newton–Euler model but remains pointwise. Global trajectory feasibility, measured friction, contact persistence between samples, and hybrid transitions remain open.


## 16. Latest mechanics milestone CI

Code/test and documentation snapshot \`dbe03ab51ea6e477bff4c20476e4368e04ca81f1\` passed GitHub Actions run 47535777238. The run completed all four Python versions, with **163 tests passing**, every worked example succeeding, and the Python 3.12 source/wheel build plus Twine checks passing. The example prints the pointwise \(\chi=\pi/2\), \(G=0.5\), \(M=1\), \(R=0.8\) normal-feasible speed limits: \(0.5277276\) for the homogeneous solid and \(0.5033866\) for the thin-lamina model.

This validates the implementation and documentation state at that commit. The pointwise interval remains a local unilateral-normal condition, not a continuous hybrid contact solution or measured friction guarantee.


## Supersession notice — 2026-12-06

This is a historical repository audit. Its provisional MIT-license finding is obsolete. The governing first-party rights are All Rights Reserved, copyright 2026 Md Safarujjaman, as stated in the current LICENSE and RIGHTS_AND_REUSE.md. The canonical release source is Publication/Mathmatics-Foundation/v0.1.0; Alpha is development only. Old tags will be deleted by the owner, and a fresh v0.1.0 tag will be created only after exact-head CI on the publication branch.
