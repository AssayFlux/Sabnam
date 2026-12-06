# SABNAM — Hybrid Contact Mechanics and Coupling Determination

> **Scope note (2026-12-06):** This is a mathematical model note, not an active physical-validation plan. Specimen measurements, physical traction calibration and experiments are out of scope. Any physical/experimental requirements discussed below are conditional model-identification context only, not SABNAM milestones. The active project scope is [COMPUTATIONAL_ONLY_SCOPE.md](COMPUTATIONAL_ONLY_SCOPE.md).

**Author:** Md Safarujjaman  
**Project:** Spatial Algebra and Bidirectional Nonlinear Analytical Mechanics  
**Repository:** AssayFlux/Sabnam  
**Branch:** Alpha  
**Status:** Formal model specification, conditional propositions, and an explicit underdetermination result  
**Date:** 2026-12-05

---

## Abstract

This note extends the existing ideal rolling kinematics into a mathematically explicit rigid-body contact formulation. It separates (i) smooth motion while a contact mode is active, (ii) unilateral contact and Coulomb friction, (iii) impact/reset events, and (iv) internal matrix transport. It proves an energy-dissipation statement for maximum-dissipation Coulomb friction and records the single-contact Newton restitution energy identity. It also proves a limitation that is central to the proposed SABNAM coupling: geometric contact data alone do not select a unique nonzero SU(2) connection. Connections form an affine space, so an additional constitutive, variational, symmetry-breaking, or experimentally calibrated principle is necessary.

This is a mathematical closure of the modelling framework, not a claim that a complete oloid hybrid solver or a new physical coupling has already been implemented. In particular, existence and uniqueness of general multi-contact Coulomb impact trajectories are not asserted.

## 1. Conventions and rigid-body state

Let the rigid body occupy the reference convex set B in body coordinates. Its pose is

\[
T=(R,p)\in SE(3),\qquad R\in SO(3),\quad p\in\mathbb R^3.
\]

A body point b has world position

\[
x(b)=Rb+p.
\]

Use body angular and translational velocity coordinates

\[
\nu=(v_b,\omega_b)\in\mathbb R^6,
\]

with

\[
\dot R=R\widehat{\omega_b},\qquad
\dot p=Rv_b.
\]

The body-frame velocity of point b is

\[
u_b(b)=v_b+\omega_b\times b,
\]

and its world velocity is \(R u_b(b)\). This body-twist convention is used throughout this note. It is distinct from the spatial-twist convention in the existing contact-closure note; the two must not be mixed without the adjoint transformation.

Let the mass be m, the centre of mass be the body origin, and the positive-definite body inertia tensor be \(I\). The kinetic energy is

\[
K(\nu)=\frac12 m\|v_b\|^2+\frac12\omega_b^T I\omega_b
      =\frac12\nu^T\mathsf M\nu,
\qquad
\mathsf M=\operatorname{diag}(mI_3,I).
\]

If the body origin is not at the centre of mass, the full spatially appropriate 6-by-6 mass matrix with translation-rotation coupling must be used instead. No formula below silently assumes that an arbitrary origin has diagonal inertia.

For a body force f and body moment τ about the centre of mass, define the wrench \(W=(f,\tau)\). The free rigid-body equations in body coordinates are

\[
\mathsf M\dot\nu+\operatorname{ad}_{\nu}^{*}(\mathsf M\nu)=W_{\rm ext}+W_c,
\]

where, for \(\nu=(v,\omega)\), one compatible convention is

\[
\operatorname{ad}_{\nu}
=
\begin{pmatrix}
\widehat\omega&\widehat v\\
0&\widehat\omega
\end{pmatrix}
\]

when twists are ordered as (linear, angular), with the dual defined by the chosen wrench pairing. Implementations must document the exact ordering and sign convention. The coordinate-free Newton–Euler equations are authoritative if a library uses a different convention.

## 2. Unilateral plane contact

Let the fixed plane be

\[
\Pi=\{x\in\mathbb R^3:n\cdot x=0\},\qquad \|n\|=1,
\]

with admissible body positions on the side \(n\cdot x\geq0\). Define the gap

\[
g(T)=\min_{b\in B} n\cdot(Rb+p).
\]

The non-penetration condition is

\[
g(T)\geq0.
\]

The active material contact set is

\[
C(T)=\operatorname*{argmin}_{b\in B}n\cdot(Rb+p).
\]

Thus \(C(T)\) is the transformed exposed support face: for the oloid convex hull it is a point or a segment under the conditions proved in the existing contact-closure document. The present formulation does not replace that geometric classification.

At a smooth time with persistent contact, every active material point has zero normal velocity. For b in C(T),

\[
n\cdot R(v_b+\omega_b\times b)=0.
\]

For ideal no-slip rolling, the stronger vector equation is

\[
v_b+\omega_b\times b=0
\]

for every active point. The previously proved segment-compatibility theorem is exactly the condition under which this vector equation can hold on an entire straight exposed segment.

A unilateral model must not impose no-slip when the friction cone cannot support it. The correct model permits slip and determines tangential traction from a friction law.

## 3. Distributed contact traction

For a point contact, contact force is a vector. For a segment or a more general exposed face, a force density or, more generally, a vector-valued measure is required.

Let \(\Lambda\) be a nonnegative normal-force measure on C(T), and let \(\Tau\) be a tangential-force measure satisfying \(n\cdot d\Tau=0\). The contact force measure is

\[
dF_c=n\,d\Lambda+d\Tau.
\]

The Coulomb bound is the measure-level condition

\[
\left|\frac{d\Tau}{d\Lambda}\right|\leq\mu
\quad \Lambda\text{-almost everywhere},
\]

when \(\Tau\) is absolutely continuous with respect to \(\Lambda\). More generally, the admissible traction is specified by the corresponding friction-cone-valued measure. Here \(\mu\geq0\) is the coefficient of friction.

The total world contact force and moment about the centre of mass are

\[
F_c=\int_{C(T)}dF_c,\qquad
M_c=\int_{C(T)}Rb\times dF_c.
\]

The body-frame contact wrench is obtained by rotating the force and moment back by \(R^T\). This integral representation makes clear why assigning two arbitrary endpoint forces is not, by itself, a complete segment-contact constitutive law: infinitely many traction distributions can produce the same resultant wrench.

The wrench resultant may be sufficient for rigid-body motion once a valid traction distribution is known, but the traction distribution is not generally recoverable from the resultant alone.

## 4. Maximum-dissipation Coulomb law

For an active contact point b, let

\[
u_t(b)=(I_3-nn^T)R(v_b+\omega_b\times b)
\]

be its tangential slip velocity in world coordinates. For a prescribed normal pressure measure \(\Lambda\), the maximum-dissipation Coulomb law selects a tangential traction measure that minimizes instantaneous tangential power subject to the friction bound.

In a pointwise density representation \(d\Tau=t(b)d\Lambda\), the law is

\[
t(b)\in\operatorname*{argmin}_{\|z\|\leq\mu} z\cdot u_t(b).
\]

Consequently,

\[
t(b)=
\begin{cases}
-\mu\,u_t(b)/\|u_t(b)\|,&u_t(b)\ne0,\\
\text{any }z\text{ with }\|z\|\leq\mu,&u_t(b)=0.
\end{cases}
\]

The sticking branch is set-valued: zero slip does not determine a unique tangential traction. It is coupled to the equations of motion and the admissible friction cone. This is one reason a contact solver must solve the mechanics and contact reactions together.

### Proposition 1 — Non-positive frictional power

Assume the tangential traction obeys the maximum-dissipation Coulomb law above and the normal contact velocity is zero at every point carrying contact force. Then the instantaneous power delivered by contact is non-positive:

\[
P_c=\int_{C(T)}u(b)\cdot dF_c
=\int_{C(T)}u_t(b)\cdot d\Tau
\leq0.
\]

**Proof.** On the support of the persistent normal contact measure, the normal velocity is zero, so the normal part contributes no power. At each point with nonzero tangential slip, the selected traction is antiparallel to slip and gives

\[
u_t\cdot t=-\mu\|u_t\|\leq0.
\]

At a sticking point \(u_t=0\), the power is zero for every admissible traction. Integrating the pointwise inequality against the nonnegative measure \(\Lambda\) gives the result. \(\square\)

This proposition is conditional on persistent contact and the stated maximum-dissipation law. It does not establish that the contact forces exist, are unique, or keep the body in contact for all initial states.

## 5. Complementarity and mode logic

For a finite contact discretization with candidate contact points \(b_i\), define gaps \(g_i\), normal reactions \(\lambda_{n,i}\), and tangential reactions \(\lambda_{t,i}\). A rigid unilateral contact solution must satisfy

\[
g_i\geq0,\qquad \lambda_{n,i}\geq0,\qquad
g_i\lambda_{n,i}=0.
\]

This is the Signorini complementarity condition. It is not a complete time-stepping algorithm. It must be combined with the equations of motion, friction constraints, and a consistent velocity-level or acceleration-level contact law.

A useful mode classification is:

- **Free flight:** all gaps are positive and all contact reactions vanish.
- **Persistent point contact:** one point or one isolated contact region is active.
- **Persistent segment contact:** the exposed segment is active and the distributed traction law is satisfied.
- **Sliding:** tangential slip is nonzero and friction opposes it at the Coulomb limit.
- **Sticking:** tangential slip is zero and the reaction lies inside the friction cone.
- **Impact:** a contact gap reaches zero with closing normal velocity and an impulse/reset law is applied.

A mode transition must be triggered by a mathematically defined event, not by wrapping a parameter or continuing an invalid reduced coordinate chart. A numerical solver must monitor gap, normal velocity, contact-set geometry and friction-cone feasibility.

For a continuous contact measure, the complementarity statement is

\[
g(T)\geq0,\qquad \Lambda\geq0,\qquad
\int g(T)\,d\Lambda=0.
\]

Because g is constant over the rigid body's support minimizers at a given pose, this compact expression describes activation of the support face. A spatially varying compliant-contact gap would require a different model.

## 6. Impact and reset maps

Smooth force equations do not determine an instantaneous impact. At an impact time, velocity may jump while pose remains continuous. Let \(\nu^-\) and \(\nu^+\) be the pre- and post-impact generalized velocities and let \(J\) be the contact impulse. The momentum jump equation is

\[
\mathsf M(\nu^+-\nu^-)=\mathcal J^T J
\]

in generalized coordinates, with the Jacobian and mass matrix evaluated at the impact configuration. The impulse must lie in an admissible normal/tangential impulse cone.

For a single frictionless contact with effective normal mass \(m_{\rm eff}>0\), closing normal speed \(v_n^-<0\), and Newton restitution coefficient \(e\in[0,1]\), the scalar impulse is

\[
j_n=-(1+e)m_{\rm eff}v_n^-,
\qquad
v_n^+=-e v_n^-.
\]

### Proposition 2 — Single-contact restitution energy loss

Under the single frictionless normal-impact assumptions above, the change in kinetic energy associated with the normal impact degree of freedom is

\[
\Delta K_n
=-\frac12m_{\rm eff}(1-e^2)(v_n^-)^2\leq0.
\]

**Proof.** The pre- and post-impact normal kinetic energies are
\(K_n^-=\frac12m_{\rm eff}(v_n^-)^2\) and
\(K_n^+=\frac12m_{\rm eff}(v_n^+)^2\). Substituting
\(v_n^+=-ev_n^-\) gives the stated identity. Since \(0\leq e\leq1\), the difference is non-positive. \(\square\)

This identity is not a proof of energy monotonicity for arbitrary simultaneous multi-contact impacts, frictional impacts, or an arbitrary reset map. Those require a separately specified impact law and proof.

## 7. Hybrid solution concept and its limits

A hybrid trajectory consists of:

1. A continuous pose and velocity trajectory on each active mode interval.
2. A mode-dependent contact force/traction solution.
3. An event condition defining when a mode ceases to be admissible.
4. A reset map at impact or other discontinuity.
5. A new mode selected by the post-event state and contact law.

The state may be written \(z=(T,\nu,m)\), where m is a discrete mode label. On a smooth mode interval,

\[
\dot T=T\widehat\nu,\qquad
\mathsf M\dot\nu+\operatorname{ad}_\nu^*(\mathsf M\nu)
=W_{\rm ext}+W_c.
\]

The contact wrench \(W_c\) is obtained from a valid normal/tangential traction measure satisfying unilateral contact and the selected friction law. At an event, apply a declared reset map

\[
z^+=\mathcal R(z^-).
\]

A complete well-posedness theorem would require, at minimum, hypotheses ensuring existence of contact reactions, a closed and appropriately regular friction graph, a valid event-time definition, a non-Zeno condition or a rule for accumulating impacts, and a single-valued or otherwise well-defined reset selection. These hypotheses are not established here for the oloid's point/segment transitions. Coulomb friction and redundant multi-contact constraints can produce non-uniqueness or non-smooth solution behaviour. Therefore no global existence-and-uniqueness claim is made.

## 8. Connection underdetermination theorem

The internal matrix state is \(X\in M_2(\mathbb C)\), with an SU(2) action by conjugation. A connection on a fixed principal SU(2) bundle over a configuration manifold Q is an affine object: if A is one connection and \(\alpha\) is an adjoint-bundle-valued one-form, then \(A+\alpha\) is also a connection.

### Theorem 3 — Geometry alone does not select a unique SU(2) connection

Let Q be a positive-dimensional smooth configuration manifold and P a fixed principal SU(2) bundle over Q. If the available model data specify only Q, the rigid-body geometry, and the contact constraints, but specify no additional rule selecting a connection, then those data do not determine a unique connection on P.

**Proof.** The set of connections on a fixed principal bundle is an affine space modelled on the vector space of adjoint-bundle-valued one-forms \(\Omega^1(Q;\operatorname{ad}P)\). If A is a connection and \(\alpha\) is any such one-form, then \(A+\alpha\) is another connection. Whenever this vector space contains a nonzero element, there are distinct connections compatible with the same underlying bundle and base manifold. The base geometry and contact constraints determine neither the choice of A nor the choice of \(\alpha\). Therefore an additional constitutive, variational, symmetry, calibration, or other selection principle is required to single out one connection. \(\square\)

**Interpretation.** This is a no-selection theorem, not a no-go theorem against all possible SABNAM couplings. It proves that merely placing an SU(2) state over the oloid configuration space does not derive a unique new transport law. A proposed connection must be justified by additional structure and compared with standard geometric mechanics.

### Corollary 3.1 — Curvature cannot be claimed as a prediction before connection selection

Since curvature is \(F_A=dA+A\wedge A\), and the geometry-only data do not select A, they do not select a unique curvature or holonomy prediction either. A nonzero-curvature example is mathematically possible, but it is not a physical SABNAM prediction until A is derived from an independently stated principle.

## 9. Covariance requirement for any future coupling

Let a local SU(2) gauge transformation be \(g:Q\to SU(2)\). A connection must transform as

\[
A\longmapsto A^g=g^{-1}Ag+g^{-1}dg
\]

for the convention \(D=d+A\). A matrix-valued state transforms as \(X\mapsto g^{-1}Xg\). Any candidate law must preserve this covariance. A formula that changes under a change of local frame without the appropriate transformation is not a geometrically defined coupling.

The existing baseline equation

\[
\dot X=[\Omega,X],\qquad
\Omega=-\frac{i}{2}\omega\cdot\sigma
\]

is standard unitary transport. It must remain the reference model. A future additional term is admissible only if it is derived, dimensionally consistent, gauge/frame covariant, and shown not to be a rewriting of a known connection or representation.

## 10. Consequences for SABNAM's mathematical claims

The following conclusions are now justified:

1. The ideal support geometry and instantaneous no-slip compatibility are closed for the stated point/segment model in the existing contact-closure note.
2. A force-driven model requires unilateral reactions and a friction law; the ideal no-slip constraint cannot be imposed when the friction cone is infeasible.
3. Segment contact requires a traction distribution or a justified reduced traction ansatz. Two endpoint forces alone are not a constitutive law.
4. Maximum-dissipation Coulomb friction dissipates or preserves mechanical energy during persistent contact under the stated assumptions.
5. A single frictionless Newton impact with \(e\in[0,1]\) cannot increase the normal impact kinetic energy.
6. The general oloid hybrid system is not yet proved globally well-posed. No global uniqueness, non-Zeno, or complete transition theorem is claimed.
7. Oloid geometry and contact constraints alone do not determine a unique SU(2) connection. Additional structure is mathematically necessary.
8. Consequently, no new path-dependent physical matrix law, cryptographic hardness assumption, or quantum-security claim follows from this note.

## 11. Exact remaining proof and implementation gates

| Gate | Required work | Status after this note |
|---|---|---|
| H1 | Derive and verify the body's mass matrix for the actual manufactured specimen | Open; model-dependent |
| H2 | Specify a segment traction law and show its resultant wrench is physically admissible | Open |
| H3 | Implement point/segment/free-flight complementarity and mode transitions | Formulated, not implemented |
| H4 | Specify simultaneous-impact and frictional-impact reset laws | Single frictionless contact identity only |
| H5 | Prove existence/uniqueness or characterize non-uniqueness for the selected discrete/contact model | Open |
| H6 | Establish non-Zeno behaviour or a valid accumulation rule | Open |
| H7 | Derive a unique connection from an additional principle and test gauge covariance | Under-determined by current data |
| H8 | Prove new curvature/holonomy predictions and distinguish them from prior art | Blocked by H7 |
| H9 | Independent numerical benchmark and physical experiment | Open |
| H10 | Finite computational problem, reduction, and cryptanalysis | Not started |

These gates are deliberately not marked complete merely because the governing equations have been written down.

## 12. Reproducibility and numerical checks required

A future implementation should test, at minimum:

- Gap non-negativity to solver tolerance at every accepted step.
- Non-negative normal reactions and complementarity residuals.
- Friction-cone residuals for every contact quadrature point.
- Force and moment balance using the integrated traction distribution.
- Non-positive contact power under maximum dissipation.
- Correct single-impact restitution energy change.
- Convergence under time-step and contact-mesh refinement.
- Invariance under a rigid change of world coordinates.
- Agreement of body-twist and spatial-twist implementations after adjoint conversion.
- Correct event localization and reset-map consistency.
- Explicit reporting of non-unique reaction or impact solutions.

Passing these tests would establish numerical consistency for the selected discretization, not physical validation or a new mathematical discovery.

## 13. References

1. Stewart DE, Trinkle JC. An implicit time-stepping scheme for rigid body dynamics with inelastic collisions and Coulomb friction. Int J Numer Methods Eng. 1996;39(15):2673-2691. doi:10.1002/(SICI)1097-0207(19960815)39:15<2673::AID-NME972>3.0.CO;2-I.
2. Anitescu M, Potra FA. Formulating dynamic multi-rigid-body contact problems with friction as solvable linear complementarity problems. Nonlinear Dyn. 1997;14:231-247.
3. Moreau JJ. Unilateral contact and dry friction in finite freedom dynamics. In: CISM Courses and Lectures. Vienna: Springer; 1988.
4. Hall BC. Lie groups, Lie algebras, and representations: an elementary introduction. 2nd ed. Cham: Springer; 2015.
5. Kobayashi S, Nomizu K. Foundations of differential geometry. Vol. 1. New York: Wiley; 1963.
6. Lynch KM, Park FC. Modern robotics: mechanics, planning, and control. Cambridge: Cambridge University Press; 2017.
7. Kuleshov AS, Hubbard M, Peterson DL, Gede G. Motion of the oloid on the horizontal plane. Russ J Nonlinear Dyn. 2011;7(4):825-835. doi:10.20537/nd1104006.

---

## Final status statement

This document advances SABNAM's mathematical foundation by specifying the correct hybrid-contact objects, proving two conditional energy results, and proving that the proposed internal connection is underdetermined by geometry alone. It does not complete the physical hybrid solver or produce a unique new coupling. Those are not editorial omissions: they require additional constitutive assumptions, specimen data, and mathematical analysis. The project should describe this state as a formally specified research framework with proved partial results and open well-posedness/coupling gates, not as a completed new mechanics theory or cryptographic system.
