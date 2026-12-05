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
