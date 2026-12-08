# Step 1 Completion Record: Mechanics and Numerical Engine

**Project:** SABNAM — Spatial Algebra and Bidirectional Nonlinear Analytical Mechanics  
**Branch:** Alpha  
**Milestone:** Step 1 engineering completion candidate  
**Scope:** software-defined mathematical models and reproducible numerical checks  
**Status:** implemented reference components; independent numerical and mathematical review gates remain open

## 1. Executive result

Step 1 now has three distinct mechanical/numerical components:

1. **Compliant finite-site contact ODE** — the 3-D rigid-body penalty model with regularized sliding friction and a model-specific global existence-and-uniqueness proof.
2. **Adaptive integration and refinement diagnostics** — an RK4 step-doubling integrator with absolute/relative error control, accepted/rejected-step statistics, and an N/2N/4N convergence diagnostic.
3. **Rigid frictionless simultaneous impact** — a finite-contact Newton-restitution normal-impulse solver. It forms the Delassus matrix and solves the resulting linear complementarity problem by deterministic active-set enumeration, up to 16 contacts.

These are deliberately separate models. The compliant ODE does not secretly approximate an exact impact reset, and the rigid impact resolver does not claim to implement frictional stick/slip or persistent contact.

## 2. Rigid frictionless simultaneous impact model

Let the generalized spatial velocity be
\[
\nu=\begin{pmatrix}v\\\omega\end{pmatrix},
\qquad
M=\begin{pmatrix}mI_3&0\\0&I_W\end{pmatrix},
\]
where \(I_W\) is the world-frame inertia tensor. For contact \(i\), let \(r_i\) be the centre-of-mass-to-contact vector and \(n_i\) a unit world normal. Its normal velocity is
\[
u_i=n_i\cdot(v+\omega\times r_i)
=\begin{pmatrix}n_i^T&(r_i\times n_i)^T\end{pmatrix}\nu.
\]
Stacking the contact rows gives \(u=J\nu\). The normal impulse vector is \(\lambda\ge0\), and
\[
\nu^+=\nu^-+M^{-1}J^T\lambda,
\qquad
W=JM^{-1}J^T.
\]
For Newton restitution \(e\in[0,1]\), the simultaneous-impact law is
\[
\boxed{0\le\lambda\perp W\lambda+(1+e)u^-\ge0.}
\]
The implementation constructs \(W\), enumerates candidate active sets, solves each nonsingular active principal system, and accepts the first lexicographically feasible solution. The maximum is 16 contacts because this reference algorithm is exhaustive rather than a scalable production solver.

### Proposition: non-increase of kinetic energy

For any feasible solution of the stated complementarity problem,
\[
K^+-K^-=(u^-)^T\lambda+\frac12\lambda^TW\lambda.
\]
Complementarity gives
\[
\lambda^T(W\lambda+(1+e)u^-)=0,
\]
hence
\[
\boxed{K^+-K^-=-\frac{1-e}{2(1+e)}\lambda^TW\lambda\le0.}
\]
Here \(W\) is positive semidefinite because \(W=JM^{-1}J^T\) and \(M\) is positive definite. The formula also covers \(e=1\), for which the ideal normal impact is energy conserving. This proposition is for the finite-contact frictionless Newton impact law only.

### Selection and uniqueness boundary

If the contact Jacobian has full row rank, \(W\) is positive definite and the convex quadratic/LCP solution is unique. With redundant contact rows, the impulse vector may be non-unique even when the post-impact generalized velocity is unique. The implementation uses a documented deterministic lexicographic active-set convention; that convention is an algorithmic tie-break, not a claim that the physical system uniquely selects those individual impulses.

The current code rejects contact sets larger than 16. Singular candidate active systems are skipped and the first feasible independent active set is selected. This is a reference implementation suitable for small contact sets and tests, not a scalable general-purpose nonsmooth mechanics engine.

## 3. Adaptive numerical integration

The new integration module adds RK4 step doubling. On each trial interval it computes one full RK4 step and two half steps. The difference is scaled componentwise using absolute and relative tolerances and divided by 15, the leading error-estimator factor for a fourth-order method. A bounded proportional step controller accepts or rejects the trial and records accepted nodes.

The adaptive error norm now compares orientation with the geodesic SO(3) distance, so antipodal unit quaternions are correctly identified as the same rotation. The refinement final-state metric uses the same sign-invariant orientation distance rather than raw quaternion component subtraction. Euclidean state components retain componentwise absolute/relative scaling.

The impact active-set linear algebra now scales each candidate Delassus matrix before pivoting and uses a machine-precision-relative pivot floor. Feasibility checks distinguish normal-velocity residual tolerance from impulse tolerance; the latter scales with the effective mass and pre-impact speed. Regression tests cover quaternion sign equivalence and a small-mass central impact. These changes improve numerical scaling but do not replace condition-number diagnostics or independent solver comparison.

The solver returns:
- the accepted-node trajectory and contact diagnostics;
- accepted and rejected step counts;
- minimum and maximum accepted step sizes;
- maximum scaled error estimate.

This controls local truncation error for the regularized ODE. It does not detect discontinuous rigid-impact events, because those events belong to a different model and require a reset map.

The refinement study runs fixed-step RK4 at N, 2N, and 4N steps and reports final-state differences and an observed order estimate. This is a diagnostic; it is not by itself a proof of convergence. Smooth free-fall tests compare against the exact constant-acceleration solution and exercise the expected fourth-order trend.

The hand-derived regression cases are catalogued in [Step 1 Analytical Benchmarks](../benchmarks/STEP_1_ANALYTICAL_BENCHMARKS.md). They are analytic checks, not a general independent external-solver benchmark. Physical validation is out of scope.\n\n## 4. Verification matrix

| Area | Implemented verification | What it establishes |
|---|---|---|
| Compliant contact | free fall, restoring normal force, friction direction, multiple samples/planes, parameter validation | selected code paths behave as specified |
| Adaptive integration | analytic free fall, adaptive contact trajectory, quaternion normalization, invalid controls | local error controller and state handling on tested cases |
| Refinement | N/2N/4N smooth free fall | observed order on a smooth reference case |
| Rigid impact | central impact, restitution, orthogonal simultaneous contacts, redundant contacts, off-centre angular impulse, invalid input | finite frictionless impact equations and active-set selection on tested cases |
| Packaging/CI | test matrix on Python 3.10–3.13, worked examples and distribution checks | reproducibility of the tested repository snapshot, if the exact commit's CI run passes |

No independent external solver comparison is claimed unless a separately maintained solver and its version/data are explicitly added. No laboratory dataset is present.

## 5. Exact model boundary and remaining mechanics gates

The Step 1 implementation does **not** include:
- frictional impact impulses or a maximum-dissipation friction cone solve;
- exact set-valued static friction and stick/slip transition logic;
- persistent rigid contact complementarity integrated over time;
- event localization and contact creation/removal for a continuous rigid-body trajectory;
- a general physically justified simultaneous frictional-impact selection principle;
- an automatically generated continuum contact patch or specimen-specific traction law;
- calibrated material parameters, uncertainty estimates or physical experiment data.

The rigid impact resolver is a normal-only instantaneous map for a supplied finite contact set. It is not a full hybrid rigid Coulomb simulator. The compliant model remains the continuous-time model for persistent compliant contact.

## 6. Reproducibility

Run the complete suite:
~~~bash
python -m pip install -e ".[dev]"
python -m pytest
~~~

Run the contact example:
~~~bash
python examples/compliant_contact_3d.py
~~~

The new public functions are exported from the package:
- **integrate_compliant_contacts_adaptive**
- **compliant_contact_refinement_study**
- **resolve_frictionless_simultaneous_impact**

## 7. Completion decision

The software-defined Step 1 baseline is substantially implemented: compliant contact, a scoped rigid normal-impact solver, adaptive integration, refinement diagnostics, mathematical notes and regression tests. The following remain explicitly open before Step 1 can be called independently validated or mechanically complete in the broadest sense: frictional rigid impacts, persistent rigid contact/event handling, comparison against an independent solver, and independent mathematical/numerical review. Physical specimen characterization/validation is out of scope.

No mathematical novelty, actual oloid physical accuracy, unique SU(2) coupling, or cryptographic hardness is claimed by this milestone.



## 8. Stage 1 scope decision and evidence update — 2026-12-05

The Stage 1 target is frozen as a **reproducible reference mechanics foundation**, not a general-purpose rigid Coulomb hybrid solver. This scope decision is deliberate: specimen-specific traction measurements and physical selection data needed to justify a unique frictional impact law are not currently available. Implementing arbitrary stick/slip or impact-selection rules before those inputs are specified would conceal modelling choices as physical results.

Stage 1 therefore closes the software-defined baseline with these explicit boundaries:

- The compliant finite-site regularized ODE is the persistent-contact continuous-time reference model.
- The frictionless Newton-restitution LCP is an instantaneous rigid-impact reference map for at most 16 supplied contacts.
- The reduced oloid branch remains a reference model under its stated assumptions.
- Persistent rigid Coulomb contact, exact static-friction inclusion, a general stick/slip event system, a non-Zeno theorem and specimen-specific distributed traction are not implemented or claimed; physical specimen validation is out of scope.
- Physical calibration and held-out experiment are Stage 2 obligations.
- External solver review is an independent-evidence obligation; CI and analytic-oracle tests do not substitute for it.

Additional numerical regressions compare randomized single-contact impacts with an independently derived effective-mass formula and check mass/inertia covariance across nine orders of magnitude. The adaptive integrator documentation now accurately describes its SO(3) metric and error-statistic semantics.

### Stage 1 gate result

**Internal software and documentation scope:** complete pending CI on the exact close-out commit.  
**External independent benchmark/review:** not complete.  
**General rigid frictional hybrid mechanics:** explicitly outside this baseline, not implemented.  
**Physical validity and mathematical novelty:** not established; carried to Stage 2.

This is a scoped milestone closure, not a declaration that every broad mechanics problem has been solved.
