# Numerical Reliability Remediation Record

**Branch:** Alpha  
**Scope:** fixes prompted by the repository audit  
**Status:** code changes committed; CI and independent numerical comparison are separate evidence gates.

## Findings addressed

### 1. Quaternion representation invariance

A unit quaternion q and its antipode -q represent the same element of SO(3). Componentwise subtraction therefore is not a valid orientation distance on the rotation configuration space.

The integrator now uses

\[
d_{SO(3)}(q_1,q_2)
=2\arccos\!\left(\left|\langle \hat q_1,\hat q_2\rangle\right|\right),
\]

where both quaternions are normalized and the inner product is clipped to [0,1] after taking its absolute value. The same distance is used in the final-state refinement metric. Translation and velocity remain Euclidean variables with componentwise absolute/relative scaling.

This corrects the representation defect. It does not prove global error bounds for the adaptive method or resolve stiffness.

### 2. Delassus active-set scaling

The active-set solver previously compared pivots in dimensional Delassus matrices against a single user tolerance. Delassus entries have units of inverse mass, so that test changed meaning when the physical mass/inertia scale changed.

Each active matrix is now divided by its maximum absolute entry before Gaussian elimination. Pivot rejection is relative to machine precision and matrix dimension. This is a scale-aware singularity screen, not a condition-number estimate.

The LCP checks now distinguish:
- normal-velocity residual tolerance, scaled by the pre-impact speed;
- impulse non-negativity tolerance, scaled by an effective-mass estimate and speed;
- energy verification tolerance, scaled by the pre-impact kinetic energy.

For a contact at the centre of mass, the effective-mass scale reduces to the translational mass. For off-centre contacts, the estimate also accounts for rotational inertia and the contact lever-arm scale.

### 3. Regression coverage

New tests check:
- q and -q produce zero rotation distance and zero final-state orientation discrepancy;
- a central impact with very small mass preserves the expected velocity restitution law and scales the impulse with mass.

These are targeted regression cases, not exhaustive conditioning or randomized property tests.

## Mathematical and numerical obligations still open

1. Compare the impact solution against an independently implemented LCP solver over randomized well-conditioned and nearly redundant contact sets.
2. Add condition-number/rank diagnostics and explicit failure classification for near-singular active sets.
3. Add property-based tests for nonnegative impulses, complementarity, momentum balance and the energy inequality over varied mass, inertia, lever arms and restitution.
4. Add scale-family tests spanning multiple orders of magnitude in mass, length and time, while respecting dimensional scaling.
5. Verify adaptive integration against an independent high-accuracy reference on smooth and stiff cases; include orientation error and energy drift.
6. Add contact-event localization only after the hybrid rigid model and reset semantics are specified.
7. Obtain independent mathematical review of the LCP selection and numerical error analysis.

## Evidence boundary

A passing CI run confirms only the tested code paths for the exact commit. It does not establish a general solver theorem, numerical stability for all scales, physical validity, mathematical novelty or cryptographic security. The rigid impact model remains frictionless and instantaneous. The compliant model remains a separate regularized ODE.



## Additional Alpha verification — 2026-12-05

The adaptive integrator documentation now matches its implementation: translation and velocity use componentwise absolute/relative scaling, orientation uses the sign-invariant SO(3) geodesic angle, and `maximum_scaled_error` records the maximum trial error over accepted and rejected attempts.

Additional regression tests compare randomized one-contact impacts against the independently derived effective-mass formula

\[
\lambda=-\frac{(1+e)u^-}{m^{-1}+(r\times n)^T I_W^{-1}(r\times n)}
\]

for approaching contacts. A mass/inertia covariance family tests factors from \(10^{-9}\) through \(10^9\). These are analytic-oracle regression tests, not a separately maintained general-purpose LCP implementation and not evidence for arbitrary redundant multi-contact conditioning.

Remaining numerical evidence gaps: external independent multi-contact solver comparison, near-singular active-set conditioning, stiff-ODE reference comparisons and independent review.


## Remediation update — 2026-12-06

The following code corrections and regressions have been committed on Alpha:

1. **Adaptive minimum-step termination:** when a trial still violates the error tolerance at the minimum permitted step (including a non-reducible final remainder), the integrator now raises a diagnostic RuntimeError rather than repeatedly retrying the same step. A regression test forces this condition.
2. **Inertia positive-definiteness:** the 3x3 inertia inverse now uses a scale-normalized Cholesky factorization. Symmetry remains checked relative to matrix scale; positive pivots are tested against zero rather than a fixed absolute threshold. This accepts highly anisotropic positive-definite matrices when binary64 can resolve them, while documenting that extreme conditioning can still be lost to floating-point rounding. Tests cover valid and invalid anisotropic tensors.
3. **Impact tolerance scaling:** velocity and impulse feasibility tolerances use the actual pre-impact speed and Delassus diagonal effective-mass scales. The kinetic-energy guard is relative to the computed before/after energy scale, with no unit-sized floor. Tests cover tiny-speed impacts and verify that a relative energy increase is rejected at tiny energy scales.

These changes address the identified code defects; they do not establish arbitrary-scale stability. The remaining numerical evidence gates are independent multi-contact solver comparison, near-singular active-set tests, stiff-ODE reference comparisons, broader property tests and external review.

Physical specimen validation is out of scope under the 2026-12-06 computational-only research decision.


### Additional independent-oracle and scope reconciliation — 2026-12-06

Further corrections and tests committed on Alpha:

- Impact feasibility speed tolerance now scales with the maximum approaching normal speed, so a large separating speed cannot mask a small approaching contact.
- The inertia inverse now rejects results that overflow binary64 rather than returning non-finite matrix entries.
- Added a randomized two-contact nonorthogonal closed-form LCP oracle. For two centre-of-mass contacts with unit normals at cosine c and the symmetric approach vector, the Delassus matrix is (1/m)[[1,c],[c,1]] and the exact impulses are both m(1+e)s.
- Added a mixed separating/approaching speed-scale regression.
- Added a nearly redundant-contact deterministic-feasibility regression.
- Added a stiff linear spring-contact trajectory comparison against its closed-form harmonic-oscillator solution, within the interval where the contact remains engaged.

The following scope and metadata updates were also committed:
- The canonical roadmap is now two-step and computational-only.
- The masterplan, research plan, validation gates, Stage 2 dossier, README and manuscript no longer treat physical specimen validation as an active requirement.
- The former experiment protocol and templates are marked archived.
- The package and citation/archive metadata now identify the current working tree as unreleased `0.2.0.dev0`; no release has been created.

CI evidence:
- The source/import correction commit `0a9db4c83d1ed161334b6729da01f23442b795ef` passed the complete test workflow.
- The impact oracle commit `2b9e808db9706d0bd0e26a38c0ee55c5e85783d3` passed.
- The stiff-contact reference test commit `afe858c9e6897e68d7566e142511bf9008b24bc3` passed.
- The final documentation head still requires its exact-commit workflow result.

Remaining obligations are not hidden: a separately maintained general-purpose multi-contact LCP reference solver, broader property/conditioning tests, wider stiff-ODE studies and independent specialist review remain open. These are computational research tasks; physical validation is out of scope.


### Independent general small-system LCP cross-check — 2026-12-06

A test-only reference implementation has now been added for randomized three-contact frictionless impact problems. It independently assembles the Delassus matrix from the contact Jacobian, translational inverse mass and diagonal rotational inverse inertia, then solves the small LCP by its own subset enumeration and Gauss–Jordan elimination. It does not call the production active-set solver or its matrix assembly helpers. The test compares impulses, non-negativity, complementarity residuals and kinetic-energy non-increase over deterministic randomized cases.

A separate regression verifies that the production dense solver classifies a nearly rank-deficient active matrix rather than returning an unstable solution. This is a small-system independent test oracle, not a claim that the production solver is validated for every contact count or every conditioning regime.


## 2026-12-06 consolidation addendum

The following additional test implementations are now present on Alpha; their execution on the final consolidated commit is deferred to the requested test/assessment phase:

- A deterministic randomized three-contact frictionless-impact reference oracle. The test independently assembles the 3x3 Delassus matrix from contact normals, lever arms, mass and diagonal inverse inertia; it solves candidate active subsets with test-only Gauss–Jordan elimination and checks impulse agreement, non-negativity, complementarity and kinetic-energy non-increase.
- A near-rank-deficiency regression for the production active-set linear solver.
- A stiff linear spring-contact trajectory comparison against its exact harmonic-oscillator solution over a fully engaged-contact interval.
- A two-contact nonorthogonal closed-form LCP oracle and a mixed large-separating/small-approaching speed regression.

These are reference cases and regression implementations, not evidence of universal solver correctness. The full execution report must record the exact commit SHA, Python version, residuals and failures.
