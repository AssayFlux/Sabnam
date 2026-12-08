# SABNAM M1–M5 Mathematical Resolution

**Project:** Spatial Algebra and Bidirectional Nonlinear Analytical Mechanics  
**Researcher:** Md Safarujjaman  
**Branch:** Alpha  
**Date:** 2026-12-05  
**Status:** Resolution of the current reference model; conditional connection framework derived; no new physical law or cryptographic result claimed.

---

## Executive result

This document closes M1–M5 at the level justified by the available model. It does not manufacture a coupling to make the milestone appear complete.

1. The oloid, rigid-motion, Pauli/SU(2), adjoint-transport, Lax/ispectral, and geometric-phase ingredients belong to established mathematics.
2. The baseline equation
   \[
   \dot X=-\frac{i}{2}[\omega_s\cdot\sigma,X]
   \]
   factors through endpoint rotation. It cannot retain detailed contact history.
3. A precise mathematical way to express genuine path dependence is transport by a connection on an admissible configuration/contact space. Its curvature controls infinitesimal loop holonomy. This is standard differential geometry, not a new SABNAM law.
4. The current oloid model does not determine a unique contact-dependent connection. No internal physical degree of freedom, constitutive law, variational principle, symmetry principle, or measured coupling selects one. No arbitrary contact term is added to production code.
5. Conditional on a specified smooth su(2)-valued connection, existence, uniqueness, unitarity, continuous dependence, inverse transport, and spectral invariance can be proved.
6. No independent new invariant or cryptographic hardness result is established. The published horizontal-plane contact-axis branch has zero winding for closed loops under the documented positivity bound; this does not classify every possible contact mode or support surface.

**M1–M5 status:** the reference-model audit, endpoint no-go result, general curvature criterion, and conditional ODE/invariant theory are resolved. Physical derivation and novelty of an oloid-specific connection remain open. This is a completed negative/conditional research result, not a completed novel physical theory.

## 1. Scope and notation

Let Q be a smooth finite-dimensional manifold representing a chosen regular branch of admissible oloid configurations after declared contact constraints have been imposed. Let q:[0,T]→Q be a piecewise continuously differentiable path. It may encode pose and contact coordinates.

Let X∈M₂(C), and define
\[
\mathfrak{su}(2)=\{A\in M_2(\mathbb C):A^\dagger=-A,\ \operatorname{tr}A=0\}.
\]
A result on a regular contact branch is not automatically valid at contact-mode transitions, impacts, singular configurations, or where the dimension of the contact set changes. Those require a hybrid model with explicit transition/reset rules.

## 2. M1 — Literature equivalence and novelty classification

| SABNAM ingredient | Mathematical status | Responsible claim |
|---|---|---|
| Oloid as convex hull of two equal perpendicular disks/circles | Established geometry | A specified reference body and coordinate convention |
| Oloid rolling on a horizontal plane and its contact curves | Prior published mechanics | Reproduction, verification, extension, or a result beyond published work |
| SE(3), SO(3), spatial twists and rigid-body point velocity | Standard Lie-group mechanics | Explicit conventions and verified implementation |
| M₂(C), Pauli basis and matrix identities | Standard linear algebra | A selected internal representation |
| SU(2)→SO(3) double cover and adjoint action | Standard representation theory | Use of the standard lift and conjugation representation |
| Commutator evolution with skew-Hermitian generator | Standard unitary/ispectral matrix evolution | A reference transport model and its consequences |
| Trace, determinant, spectrum and Frobenius norm under unitary conjugation | Standard invariants | Correctly stated invariant checks |
| Connection, curvature, holonomy and geometric phase | Established differential geometry/mechanics | A framework for testing a contact-dependent transport hypothesis |
| Winding/degree of a closed planar direction curve | Standard topology | A contact-axis descriptor on its stated domain |
| Segment-contact twist reduction | Direct derivation from endpoint no-slip constraints | A proved proposition for the stated contact geometry; novelty not established |
| Zero winding for the published contact-axis branch | Branch-specific derived result | A proof for that parameterized branch only |

### Primary literature anchors

- Dirnböck and Stachel (1997), “The Development of the Oloid,” establishes analytic oloid geometry and rolling development.
- Kuleshov, Hubbard, Peterson and Gede (2011), “Motion of the oloid on the horizontal plane,” gives contact trajectories, kinematic analysis and basic dynamics, and reports integrability of the no-slip constraints.
- Sobolev et al. (2023), “Solid-body trajectoids shaped to roll along desired pathways,” demonstrates that designed rolling-body trajectories are an active research topic.
- Kelly and Murray (1995), “Geometric phases and robotic locomotion,” and Montgomery (1991), “How much does the rigid body rotate?,” are relevant prior work for geometric phase and locomotion holonomy.
- Koon and Marsden (1997), “The Geometric Structure of Nonholonomic Mechanics,” is relevant to geometric treatment of constrained mechanics.
- Hall, “Lie Groups, Lie Algebras, and Representations,” is a standard reference for Lie groups and representations.
- Standard Lax/ispectral-flow literature establishes the commutator-flow and spectral-preservation framework.

The repository bibliography contains the corresponding oloid, geometric-phase and nonholonomic references. This is a targeted review, not an exhaustive systematic review, patent search, or proof of global priority. Finding no work under the exact SABNAM name is not evidence that its component mathematics is novel.

**M1 decision:** established ingredients are classified; the current combined exposition is an authored research framework, not a new algebra or theorem. The targeted audit is complete; comprehensive prior-art clearance is not.

## 3. M2 — Nonlinear coupling: what is derivable and what is not

### 3.1 Endpoint limitation of the existing equation

The reference law is
\[
\dot X=[\Omega(t),X],\qquad
\Omega(t)=-\frac{i}{2}\omega_s(t)\cdot\sigma.
\]
Let U solve
\[
\dot U=\Omega U,\qquad U(0)=I.
\]
Then
\[
X(t)=U(t)X(0)U(t)^\dagger.
\]
For the rotation lift associated with R(t), the endpoint propagator is determined by the endpoint rotations. If R(T)=R(0), then U(T)=±I relative to the initial lift, and X(T)=X(0). The sign is invisible to conjugation. Translation and the oloid contact set do not occur in the equation. Contact geometry may restrict admissible angular-velocity paths, but restriction alone does not add path memory to an endpoint-factorized state law.

### 3.2 Conditional connection model

A general geometric candidate for path-sensitive transport is a one-form
\[
A\in\Omega^1(Q;\mathfrak{su}(2)).
\]
For a prescribed admissible path q(t), define
\[
\boxed{\dot U(t)=-A_{q(t)}(\dot q(t))U(t),\qquad U(0)=I.}
\tag{M2.1}
\]
Then set
\[
\boxed{X(t)=U(t)X(0)U(t)^\dagger,}
\tag{M2.2}
\]
so
\[
\boxed{\dot X(t)=[-A_{q(t)}(\dot q(t)),X(t)].}
\tag{M2.3}
\]
Since A takes values in su(2), the generator is skew-Hermitian and traceless.

This is a mathematically well-defined **connection-transport hypothesis**, not a physically derived SABNAM law. A contact-dependent term must be a globally/frame-consistent one-form on the actual admissible configuration space, not an arbitrary function of sampled contact coordinates.

### 3.3 Curvature and holonomy

With the convention in (M2.1), define
\[
\boxed{F_A=dA+A\wedge A.}
\tag{M2.4}
\]
In local coordinates qᶦ, with A=Aᵢdqᶦ,
\[
(F_A)_{ij}=\partial_iA_j-\partial_jA_i+[A_i,A_j].
\]
For a sufficiently small loop based at q₀ and spanning an oriented area bivector Σ, the local holonomy expansion is
\[
\boxed{U_\gamma=I-F_A(q_0)(\Sigma)+O(\varepsilon^3),}
\tag{M2.5}
\]
with sign fixed by the chosen loop orientation convention.

Consequences:
- If F_A=0 on a simply connected regular region, contractible loops have trivial holonomy in a suitable gauge.
- Nonzero curvature permits path-dependent loop transport.
- A flat connection on a non-simply-connected space may still have global holonomy around noncontractible loops.
- Nontrivial holonomy changes X only if its adjoint action is nontrivial; central holonomy U=±I acts trivially by conjugation.

### 3.4 Explicit mathematical example — not a physical oloid law

On a coordinate patch (x,y), let
\[
T_3=-\frac{i}{2}\sigma_3,\qquad A=\kappa xT_3\,dy,
\]
where κ is real. Then A is su(2)-valued and
\[
F_A=dA+A\wedge A=\kappa T_3\,dx\wedge dy,
\]
because A∧A=0 in this one-generator example.

For a positively oriented rectangle of signed area S, the loop transport under (M2.1) is
\[
U_\gamma=\exp(-\kappa S T_3).
\]
Unless this is central, its adjoint action changes matrices that do not commute with T₃, although the base point returns to its starting value.

This proves that a connection can encode path dependence. It does **not** show that this A, κ, or coordinate plane has physical meaning for an oloid. It is an existence example only.

### 3.5 What would select a physical connection?

The current assumptions do not select A. At least one additional principle is required:
1. an identified physical internal degree of freedom with a derived or measured coupling;
2. a symmetry/equivariance requirement that restricts admissible connection forms;
3. a variational or constitutive principle deriving transport from contact mechanics;
4. a specified bundle of internal states over the contact configuration space, with a connection derived from that bundle;
5. independent experimental data that identify the coupling and distinguish it from standard rigid-body transport.

A candidate must state units, frame-transformation law, regularity at contact transitions, limiting cases, and observable predictions. Until then, no contact term is added to production dynamics.

**M2 decision:** the general candidate framework is derived; a unique physical coupling is not determined by the current theory. Inventing one would be mathematically possible but scientifically unjustified.

## 4. M3 — Propositions and proofs

### Proposition 3.1 — Endpoint-factorization no-go

Suppose an internal state is defined solely by a group representation of the endpoint, X(t)=ρ(g(t))X₀ (or the corresponding conjugation action). If g(T)=g(0), then X(T)=X(0). Such a model cannot distinguish two paths with the same endpoint group element.

**Proof.** Directly, X(T)=ρ(g(T))X₀=ρ(g(0))X₀=X(0). For a closed SO(3) path, the SU(2) lift may return with sign −1, but conjugation by −I equals conjugation by I. Thus the current M₂(C) adjoint state also returns unchanged. ∎

This is a no-go result for the current endpoint-only model, not for every possible extension of SABNAM.

### Proposition 3.2 — Curvature criterion for local path dependence

For connection transport (M2.1), if F_A(q₀) is nonzero on some two-plane in T_q₀Q, sufficiently small loops tangent to that plane have nontrivial leading-order holonomy. If the holonomy is noncentral, its conjugation action changes at least some X.

**Proof.** The small-loop expansion (M2.5) has a leading term proportional to curvature evaluated on the oriented area. For nonzero curvature this term is nonzero for sufficiently small generic loops. A noncentral SU(2) element does not commute with every 2×2 complex matrix; choose X that does not commute with it. ∎

Nonzero curvature is a local mechanism for path dependence, not proof that a physical oloid trajectory realizes the loop.

### Proposition 3.3 — Unitary connection transport is isospectral

For any continuous su(2)-valued A and any path on which (M2.1) has a solution, U(t)∈SU(2). Therefore X(t)=UX₀U† preserves the characteristic polynomial, eigenvalues, trace, determinant, singular values and Frobenius norm.

**Proof.** From Udot=BU with B†=−B, differentiating U†U gives zero. Since tr(B)=0, det(U) remains one. Thus U is unitary with determinant one. Unitary similarity preserves the listed quantities. ∎

Curvature can make the transformation path-dependent without creating a new spectral invariant.

### Proposition 3.4 — Winding is a standard degree invariant

The winding of a closed planar contact-axis curve is its degree as a map S¹→S¹. It is invariant under homotopies remaining in the nonzero-vector domain, but is not a new matrix invariant. For the published Kuleshov horizontal-plane branch documented in this repository, a strictly positive component bound keeps the axis in an open semicircle; every closed loop within that branch has winding zero. This is not extended to other modes, support surfaces, or unclassified initial conditions.

**M3 decision:** endpoint no-go, curvature criterion, isospectrality and the stated winding classification are resolved under their explicit assumptions. No new independent invariant has been proved.

## 5. M4 — Existence, uniqueness, stability and reversibility

### Theorem 4.1 — Global solution on a compact prescribed path

Let q:[0,T]→Q be piecewise C¹ and let A be continuous and su(2)-valued along its image. Then
\[
\dot U=-A_q(\dot q)U,\qquad U(0)=I
\]
has a unique solution on [0,T], and U(t)∈SU(2).

**Proof.** Along the fixed path, B(t)=−A_q(qdot) is piecewise continuous and bounded on each compact smooth segment. The linear matrix ODE Udot=BU has a unique absolutely continuous solution on the full finite interval. Since B†=−B,
\[
\frac{d}{dt}(U^\dagger U)=U^\dagger(B^\dagger+B)U=0.
\]
Since tr(B)=0,
\[
\frac{d}{dt}\det U=\det U\,\operatorname{tr}(U^{-1}BU)=0.
\]
With U(0)=I, unitarity and determinant one follow. ∎

**Corollary 4.2.** For every X₀, X(t)=U(t)X₀U(t)† is the unique solution of (M2.3) with initial value X₀. It exists on the full prescribed finite path and preserves the Frobenius norm.

### Theorem 4.3 — Continuous dependence on the generator

Let B and B̃ be integrable su(2)-valued generators, and let U and Ũ solve Udot=BU and Ũdot=B̃Ũ with initial value I. Then
\[
\|U(T)-\widetilde U(T)\|_F
\leq\int_0^T\|B(t)-\widetilde B(t)\|_F\,dt.
\]

**Proof.** Variation of constants gives
\[
U(T)-\widetilde U(T)=
\int_0^T U(T,s)[B(s)-\widetilde B(s)]\widetilde U(s)\,ds.
\]
The propagators are unitary, so unitary multiplication preserves Frobenius norm. The integral triangle inequality proves the bound. ∎

For the induced matrix state, same-path perturbations satisfy exactly
\[
\|X(T)-\widetilde X(T)\|_F=\|X_0-\widetilde X_0\|_F.
\]
For different generators, a Duhamel estimate gives a bound no larger than
\[
2\|X_0\|_F\int_0^T\|B(t)-\widetilde B(t)\|_{\rm op}\,dt.
\]
These estimates do not prove good conditioning near contact-mode transitions.

### Reversibility — distinctions that must not be conflated

1. **Known-path inverse:** exists for the unitary connection transport; reverse the path and apply the inverse propagator.
2. **Unknown-path reconstruction:** not guaranteed. Distinct paths can have the same holonomy, and the adjoint action discards central/sign information.
3. **Smooth dissipative ODE:** a locally Lipschitz finite-dimensional ODE has a locally unique flow. Its finite-time map is invertible onto its image wherever forward and backward solutions both exist. Dissipation does not automatically mean mathematical non-injectivity, but inverse reconstruction can be ill-conditioned and the equations need not be invariant under naive time reversal.
4. **Impacts and reset maps:** may be many-to-one and destroy information. A hybrid model must specify whether each reset map is injective.
5. **Coulomb friction/contact differential inclusions:** uniqueness and reversibility require separate analysis; they do not follow from the smooth unitary-transport theorem.
6. **Finite precision:** floating-point integration is not exactly reversible; error control and inverse consistency must be measured.

The theorem assumes a prescribed regular path and a continuous connection along it. It does not solve point/segment transitions, contact creation/loss, unilateral gap complementarity, impacts, or stick/slip switching.

**M4 decision:** existence, uniqueness, unitarity, stability and inverse transport are proved conditionally for a specified regular connection and prescribed finite path. The proof does not close the physical hybrid contact problem.

## 6. M5 — Invariants and reversibility classification

### 6.1 Invariants under unitary adjoint transport

For every su(2)-valued connection:
\[
\operatorname{tr}X,\quad \det X,\quad \operatorname{spec}(X),\quad
\operatorname{tr}(X^k),\quad \|X\|_F,\quad
\text{singular values of }X
\]
are preserved. For a 2×2 matrix, trace and determinant determine its characteristic polynomial. These are standard unitary-similarity invariants.

Path holonomy can be nontrivial while the spectrum remains fixed. Path dependence does not imply a new conserved scalar.

### 6.2 General co-moving nonlinear term

If a future co-moving state obeys Ydot=F(t,Y), then
\[
\frac{d}{dt}\operatorname{tr}(Y^k)
=k\operatorname{tr}(Y^{k-1}F(t,Y)),
\]
and
\[
\frac{d}{dt}\|Y\|_F^2
=2\operatorname{Re}\operatorname{tr}(Y^\dagger F(t,Y)).
\]
A sufficient condition for Frobenius-norm preservation is
\[
\operatorname{Re}\operatorname{tr}(Y^\dagger F(t,Y))=0
\]
along every solution. This does not by itself establish spectral preservation. A Lax form Ydot=[B(Y,t),Y] is a standard sufficient structure for isospectrality.

A dissipative term may instead satisfy
\[
\operatorname{Re}\operatorname{tr}(Y^\dagger F(t,Y))\leq0,
\]
giving a non-increasing Frobenius norm. This is a Lyapunov/dissipation statement, not a conservation law.

### 6.3 Invariant decision

No scalar invariant has been established that is independent of standard spectral and geometric invariants, proved under a new physically derived nonlinear law, shown reachable on physically admissible oloid trajectories, and distinguished from known topology. Contact-axis winding is standard degree; holonomy conjugacy classes and traces are standard gauge-invariant constructions. None is automatically a novel SABNAM invariant.

**M5 decision:** the invariants of the current and conditional unitary models are classified. No new invariant or security property is claimed.

## 7. Completion table and genuine remaining work

| Work item | Resolution | Status |
|---|---|---|
| M1 literature/equivalence audit | Established ingredients classified; key prior work identified; review scope disclosed | Resolved at targeted-audit level |
| M2 candidate coupling | General connection transport derived; no unique physical A follows from current assumptions | Framework resolved; physical derivation open |
| M3 propositions | Endpoint no-go, curvature criterion, isospectrality and winding limits stated with proofs | Resolved for stated assumptions |
| M4 well-posedness | Existence, uniqueness, unitarity, stability and inverse transport proved for prescribed regular paths | Resolved conditionally |
| M5 invariants/reversibility | Standard invariants classified; smooth dissipation and hybrid resets distinguished | Resolved for current model |

The following cannot honestly be marked complete without new assumptions, data or independent review:

1. Derive a physical connection from an identified internal degree of freedom, constitutive model, variational principle, or symmetry requirement.
2. Conduct a broader literature review across journals, proceedings, theses, books, patents and non-English sources before any strong priority claim.
3. Classify physically admissible closed paths and holonomy across the full relevant configuration space, including transitions and other support surfaces.
4. Build and validate unilateral contact, friction, impact and reset dynamics.
5. Reproduce published trajectories under recovered mass and initial-condition assumptions, or collect measured data with uncertainty.
6. Obtain independent mathematical review of the physical connection and any claimed original theorem.

These are scientific tasks, not documentation gaps.

## 8. Implementation decision

No contact-dependent term is inserted into the current transport or dynamics modules in this milestone. Doing so would turn an arbitrary choice into apparent scientific fact.

The current implementation remains the baseline: matrix algebra and Pauli decomposition; standard SU(2) lift and unitary conjugation; oloid support/contact geometry; contact-reduced kinematics and winding diagnostic; Newton–Euler baseline and declared reduced Lagrangian models.

The connection equations here are a conditional mathematical interface. Implementation begins only after the physical one-form A, frame law, units, contact-domain regularity and independent observable consequences are specified.

## 9. Diagrams

### Baseline versus candidate connection

~~~mermaid
flowchart TD
    A["Oloid pose/contact path q(t)"] --> B["Admissible spatial angular velocity"]
    B --> C["Baseline SU(2) lift"]
    C --> D["X(T) = U(T) X(0) U(T)†"]
    D --> E["Endpoint rotation only"]
    A --> F["Candidate connection A on Q"]
    F --> G["Curvature F_A = dA + A∧A"]
    G --> H["Loop holonomy"]
    H --> I["Possible path dependence"]
    J["Physical derivation / constitutive principle"] --> F
    K["Absent in current assumptions"] -.-> J
~~~

### Proof dependency

~~~mermaid
flowchart TD
    A["A is su(2)-valued and continuous"] --> B["Linear ODE existence and uniqueness"]
    B --> C["U†U = I and det U = 1"]
    C --> D["Unitary conjugation X = UX0U†"]
    D --> E["Spectral invariants and Frobenius norm"]
    F["Nonzero curvature"] --> G["Small-loop holonomy"]
    G --> H["Path-dependent transformation possible"]
    I["Physical derivation of A"] --> J["Not supplied by current model"]
~~~

## 10. Reproducibility checklist

- [ ] Define the complete base/configuration manifold Q and its regular domain.
- [ ] Define the bundle and transformation law of A under frame changes.
- [ ] Derive A from a physical/geometric principle; do not choose it only to obtain nonzero curvature.
- [ ] Verify A∈su(2) and dimensional consistency.
- [ ] Compute F_A analytically and independently.
- [ ] Derive special limits and compare with baseline SU(2) transport.
- [ ] Identify physically admissible closed loops and evaluate holonomy.
- [ ] Check that the adjoint action is nontrivial, not merely the lift.
- [ ] Prove existence, uniqueness, stability and transition behaviour.
- [ ] Compare with geometric phase, gauge theory, nonholonomic mechanics and Lax/ispectral theory.
- [ ] Add exact/numerical tests, convergence and reverse-path checks.
- [ ] Obtain independent review before claiming originality.

## 11. References

1. Dirnböck, H. and Stachel, H. (1997). “The Development of the Oloid.” *Journal for Geometry and Graphics*, 1(2), 105–118.
2. Kuleshov, A. S., Hubbard, M., Peterson, D. L. and Gede, G. (2011). “Motion of the oloid on the horizontal plane.” *Russian Journal of Nonlinear Dynamics*, 7(4), 825–835. DOI: [10.20537/nd1104006](https://doi.org/10.20537/nd1104006).
3. Sobolev, Y. I. et al. (2023). “Solid-body trajectoids shaped to roll along desired pathways.” *Nature*, 620, 310–315. DOI: [10.1038/s41586-023-06306-y](https://doi.org/10.1038/s41586-023-06306-y).
4. Kelly, S. D. and Murray, R. M. (1995). “Geometric phases and robotic locomotion.” *Journal of Robotic Systems*, 12(6), 417–431. DOI: [10.1002/rob.4620120607](https://doi.org/10.1002/rob.4620120607).
5. Montgomery, R. (1991). “How much does the rigid body rotate? A Berry's phase from the 18th century.” *American Journal of Physics*, 59(5), 394–398. DOI: [10.1119/1.16514](https://doi.org/10.1119/1.16514).
6. Koon, W. S. and Marsden, J. E. (1997). “The Geometric Structure of Nonholonomic Mechanics.” *Proceedings of the 36th IEEE Conference on Decision and Control*, 4856–4862.
7. Hall, B. C. (2015). *Lie Groups, Lie Algebras, and Representations: An Elementary Introduction*, 2nd ed. Springer.
8. Kobayashi and Nomizu, *Foundations of Differential Geometry*, Vol. I, for principal connections, curvature and holonomy.
9. Standard references on Lax equations and isospectral matrix flows.

---

**Final scientific statement:** SABNAM now has a mathematically explicit conditional framework for path-dependent internal transport and a proof of why its current endpoint-only transport cannot provide that memory. The framework does not identify a physically justified oloid coupling. That distinction is the central result of this M1–M5 resolution.
