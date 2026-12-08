# SABNAM Step 3 — Time-Dependent Dynamics, Reversibility and Invariant Audit

**Document ID:** SABNAM-MATH-STEP-03  
**Version:** 1.0  
**Date:** 2026-12-05  
**Status:** Formal reference dynamics plus contact-reduced propositions; mathematical novelty not established  
**Depends on:** Step 1 (state space) and Step 2 (matrix algebra and spatial action)

## 1. Purpose and scientific boundary

Step 3 supplies a precise time-dependent evolution for the geometric and internal components, states how an oloid rolling constraint can restrict the geometric path, and proves what can and cannot be concluded about reversibility and invariants.

The result is a complete **reference model** for transporting the Step 2 internal matrix along a prescribed rigid-body path. Its ingredients are standard rigid-body kinematics, the \(SU(2)\)-\(SO(3)\) lift, and unitary conjugation. It is not presented as a newly discovered differential equation or a novel invariant.

The oloid-specific contact geometry and segment no-slip reduction are stated in the consolidated contact-reduced theory. Existing literature has already studied the oloid's horizontal-plane motion and reports integrable no-slip constraints. The equations here are a precise reference formulation, not a priority claim.

## 2. State and pose convention

Retain

\[
\mathcal M_{\mathrm{alg}}=SE(3)\times M_2(\mathbb C).
\]

Write the pose in homogeneous coordinates as

\[
T(t)=
\begin{pmatrix}
R(t)&p(t)\\
0&1
\end{pmatrix},
\quad R(t)\in SO(3),\quad p(t)\in\mathbb R^3,
\]

and the internal state as \(X(t)\in M_2(\mathbb C)\).

Assume \(T(t)\) is continuously differentiable on a time interval \(I\). Define the spatial angular velocity \(\omega_s(t)\in\mathbb R^3\) and spatial linear twist component \(v_s(t)\in\mathbb R^3\) by

\[
\widehat{\xi}_s(t)=\dot T(t)T(t)^{-1}
=
\begin{pmatrix}
\widehat{\omega_s(t)}&v_s(t)\\
0&0
\end{pmatrix},
\]

where \(\widehat{\omega}\,q=\omega\times q\). Thus

\[
\boxed{\dot T=\widehat{\xi}_s T,}
\]

\[
\dot R=\widehat{\omega_s}R,\qquad
\dot p=\omega_s\times p+v_s.
\]

This fixes the **spatial-twist convention**. A body-twist convention would instead write \(\dot T=T\widehat{\xi}_b\); do not mix the two without applying the \(SE(3)\) adjoint transformation.

## 3. Lift the orientation path to \(SU(2)\)

On an interval, a continuously differentiable path \(R(t)\in SO(3)\) admits a continuous lift \(U(t)\in SU(2)\) after choosing an initial lift. Choose the standard Pauli convention so that

\[
R(t)\ \longleftrightarrow\ U(t),\qquad
\dot U(t)=\Omega(t)U(t),
\]

with

\[
\boxed{\Omega(t)=-\frac{i}{2}\,
\big(\omega_{s,1}(t)\sigma_1+
\omega_{s,2}(t)\sigma_2+
\omega_{s,3}(t)\sigma_3\big).}
\]

Then \(\Omega^\dagger=-\Omega\), \(\operatorname{tr}\Omega=0\), and

\[
\Omega=\dot U U^\dagger.
\]

The lift is determined up to a constant sign on a connected interval. All equations below are independent of that sign because they use conjugation.

## 4. Co-moving internal state

Define the internal matrix in the co-moving algebra frame by

\[
\boxed{Y(t)=U(t)^\dagger X(t)U(t).}
\]

Equivalently, \(X(t)=U(t)Y(t)U(t)^\dagger\).

Differentiate this identity. Since \(\dot U=\Omega U\) and \(\dot U^\dagger=-U^\dagger\Omega\),

\[
\begin{aligned}
\dot X
&=\dot UYU^\dagger+U\dot YU^\dagger+UY\dot U^\dagger\\
&=\Omega X+U\dot YU^\dagger-X\Omega\\
&=[\Omega,X]+U\dot YU^\dagger.
\end{aligned}
\]

Therefore the exact transport identity is

\[
\boxed{\dot X-[\Omega,X]=U\dot YU^\dagger.}
\]

Define the covariant time derivative associated with this chosen rotation action by

\[
D_tX:=\dot X-[\Omega,X].
\]

Thus

\[
\boxed{D_tX=U\dot YU^\dagger.}
\]

This identity is a derivation from the Step 2 action. The commutator term is not an independently invented SABNAM law.

## 5. Baseline evolution equation

The simplest reference choice is to keep the co-moving internal state constant:

\[
\boxed{\dot Y=0.}
\]

The corresponding world-frame equation is

\[
\boxed{
\dot X=[\Omega,X]
=-\frac{i}{2}
\left[\omega_s\cdot\sigma,X\right].
}
\tag{S3-A}
\]

Here \(\omega_s\cdot\sigma=\sum_{j=1}^3\omega_{s,j}\sigma_j\).

Together, the prescribed-pose and internal equations are

\[
\boxed{
\begin{cases}
\dot T=\widehat{\xi}_sT,\\[2mm]
\dot X=-\dfrac{i}{2}[\omega_s\cdot\sigma,X].
\end{cases}}
\tag{S3-B}
\]

In Pauli coordinates \(X=aI_2+\sigma(w)\), with \(a\in\mathbb C\) and \(w\in\mathbb C^3\), the equation becomes

\[
\boxed{\dot a=0,\qquad \dot w=\omega_s\times w.}
\tag{S3-C}
\]

The sign follows from \([\sigma(u),\sigma(w)]=2i\sigma(u\times w)\) and the stated lift convention.

**Interpretation:** the internal vector co-rotates with the body's spatial angular velocity. Translation does not act on the internal state in the Step 2 reference model.

## 6. Closed-form transport and inverse

Let \(t_0,t_1\in I\), and let \(U(t)\) be the chosen lift along the pose path. Since \(Y\) is constant,

\[
Y(t)=Y(t_0)=U(t_0)^\dagger X(t_0)U(t_0).
\]

Therefore

\[
\boxed{
X(t_1)=Q(t_1,t_0)X(t_0)Q(t_1,t_0)^\dagger,
}
\]

where

\[
\boxed{Q(t_1,t_0)=U(t_1)U(t_0)^\dagger\in SU(2).}
\]

The inverse map is explicit:

\[
\boxed{
X(t_0)=Q(t_1,t_0)^\dagger X(t_1)Q(t_1,t_0).
}
\]

Thus, for a known pose path, the internal transport is exactly reversible in real arithmetic. The inverse uses the reversed path, or equivalently the inverse unitary \(Q^\dagger\).

This proves invertibility of the reference transport map. It does **not** prove that recovering an unknown pose path from \(X(t_1)\) is possible, difficult, or unique. It also does not establish cryptographic hardness.

## 7. Reversibility theorem and scope

**Proposition 3.1 — Reversibility of prescribed-path transport.**  
Let \(U:I\to SU(2)\) be continuously differentiable and let \(X\) solve \(\dot X=[\dot U U^\dagger,X]\). For any \(t_0,t_1\in I\), the evolution map from \(X(t_0)\) to \(X(t_1)\) is a bijection, with inverse given by conjugation by \(Q(t_1,t_0)^\dagger\).

**Proof.** The derivation in Section 6 gives \(X(t_1)=QX(t_0)Q^\dagger\). Since \(Q\) is unitary, \(Q^\dagger Q=QQ^\dagger=I_2\). Applying \(Q^\dagger\) on the left and \(Q\) on the right recovers \(X(t_0)\). Hence the map is bijective and the displayed map is its inverse. \(\square\)

**Limit:** this is a standard unitary-conjugation result specialized to the Step 2 representation. It is not a new reversibility theorem for oloid mechanics.

If an additional co-moving evolution \(\dot Y=F(t,Y)\) is later introduced, the general transport identity gives

\[
\boxed{
\dot X=[\Omega,X]+U F(t,U^\dagger XU)U^\dagger.
}
\tag{S3-D}
\]

For a continuous \(F\) locally Lipschitz in \(Y\), the co-moving initial-value problem has a unique local solution. Its evolution is invertible between two times whenever the solution exists throughout the interval in both forward and backward directions. Global reversibility additionally requires existence on the entire interval; local Lipschitz continuity alone does not prevent finite-time blow-up.

No particular nonzero \(F\) is selected in this version. Choosing one without a physical or geometric derivation would be arbitrary.

## 8. Invariant audit

For baseline equation (S3-A), \(X(t)=QX(t_0)Q^\dagger\). Consequently the following are preserved:

\[
\boxed{\operatorname{tr}X(t)=\operatorname{tr}X(t_0),}
\]

\[
\boxed{\det X(t)=\det X(t_0),}
\]

\[
\boxed{\operatorname{tr}(X(t)^k)=\operatorname{tr}(X(t_0)^k)
\quad(k=1,2,\ldots),}
\]

\[
\boxed{\|X(t)\|_F=\|X(t_0)\|_F.}
\]

The eigenvalues, characteristic polynomial, and singular values are also preserved. For a \(2\times2\) matrix, trace and determinant determine the characteristic polynomial.

**Proof sketch.** Unitary conjugation preserves characteristic polynomial and singular values. For traces, cyclicity gives \(\operatorname{tr}((QXQ^\dagger)^k)=\operatorname{tr}(QX^kQ^\dagger)=\operatorname{tr}(X^k)\). For the Frobenius norm, \(\operatorname{tr}((QXQ^\dagger)^\dagger(QXQ^\dagger))=\operatorname{tr}(QX^\dagger XQ^\dagger)=\operatorname{tr}(X^\dagger X)\).

These are exactly the standard invariants of unitary similarity already implied by Step 2. **They are not new SABNAM invariants.**

For the optional co-moving law \(\dot Y=F(t,Y)\),

\[
\frac{d}{dt}\operatorname{tr}(Y^k)
=k\,\operatorname{tr}(Y^{k-1}F(t,Y)),
\]

and

\[
\frac{d}{dt}\|Y\|_F^2
=2\operatorname{Re}\operatorname{tr}(Y^\dagger F(t,Y)).
\]

Therefore these quantities are not generally conserved when \(F
e0\). A conservation claim requires an explicit condition on \(F\) and a proof.

## 9. Oloid rolling admissibility

The internal transport above accepts a pose path as input. To represent rolling on a fixed horizontal plane, restrict the admissible pose path using contact geometry.

Let \(B\) be the Step 1 body, let \(n\) be the fixed unit normal to the plane, and take the plane to be \(n\cdot x=0\). Non-penetration and contact require

\[
n\cdot(R(t)b+p(t))\geq0\quad\text{for every }b\in B,
\]

and the contact set

\[
C_t=\{b\in B:n\cdot(R(t)b+p(t))=0\}
\]

must be nonempty.

For a material point \(b\) fixed in body coordinates, its world position is \(x_b(t)=R(t)b+p(t)\). Its instantaneous velocity is

\[
\dot x_b=\omega_s\times x_b+v_s.
\]

The ideal no-slip condition at each material point in contact is therefore

\[
\boxed{v_s+\omega_s\times(Rb+p)=0,\qquad b\in C_t.}
\tag{S3-E}
\]

This is a general rigid-body contact condition. If the contact is a curve or segment rather than a single point, the contact set and compatibility of the conditions must be handled explicitly; assuming a unique smooth contact point without checking the oloid geometry would be unsafe.

The oloid-specific contact set and reduced constraints are not derived in this document. Kuleshov, Hubbard, Peterson and Gede (2011) already analyze the oloid rolling on a horizontal plane and report that its no-slip constraints are integrable. Any SABNAM work on this part must first reproduce and compare with their established results.

Equation (S3-E) is a kinematic admissibility condition, not a force law. It does not determine \(\xi_s(t)\). To predict a physical trajectory, one also needs an appropriate mechanical model, mass distribution, forces, contact assumptions and initial conditions.

## 10. What happens around a closed orientation path?

Suppose \(R(t_1)=R(t_0)\). A lift along the interval may end at either \(U(t_1)=U(t_0)\) or \(U(t_1)=-U(t_0)\), reflecting the double cover \(SU(2)\to SO(3)\). In either case,

\[
Q(t_1,t_0)=\pm I_2
\]

and therefore

\[
X(t_1)=X(t_0).
\]

So the Step 2 matrix-conjugation representation has **trivial transport holonomy for a closed orientation loop**. The sign of the spin lift disappears under conjugation. This is an important limitation: the selected internal representation does not retain the \(SU(2)\) sign change around a non-contractible loop in \(SO(3)\).

This conclusion follows directly from the chosen representation and is not a new geometric-phase discovery.

## 11. What Step 3 establishes

1. A time-dependent pose can be driven by a spatial twist through \(\dot T=\widehat{\xi}_sT\).
2. The Step 2 orientation action induces the commutator transport equation \(\dot X=[\Omega,X]\).
3. In Pauli coordinates, the internal vector obeys \(\dot w=\omega_s\times w\), while the scalar coordinate is constant.
4. For a prescribed path, transport has an explicit inverse.
5. Trace, determinant, spectrum and Frobenius norm are preserved by this baseline transport.
6. A general no-slip contact condition can restrict the admissible pose path.
7. The selected conjugation representation has trivial internal holonomy on closed orientation loops.

All seven statements are definitions, derivations or standard consequences of established mathematics. No original SABNAM theorem, new invariant, new oloid rolling law, or cryptographic hardness result is claimed.

## 12. What remains open after the three-step construction

The three-step reference framework is now specified, but this is **not equivalent to discovering a new mathematical theory**. The research still needs to identify a genuinely nontrivial question.

Priority questions:

- Can the oloid's exact contact geometry induce a mathematically justified coupling beyond simple co-rotation?
- Does the internal state need a representation other than the adjoint/conjugation representation, given that the \(SU(2)\) sign is erased?
- Can a contact-dependent transport rule be derived from geometry rather than selected arbitrarily?
- Does any proposed coupling produce a property not already covered by rolling kinematics, Lie group actions, connections, representation theory or matrix differential equations?
- Can a conjectured property be proved, or can a counterexample refute it?

A candidate new result must pass a literature comparison and independent mathematical review before it is described as novel.

## 13. Verification plan

- Numerically integrate a prescribed smooth \(R(t)\) and compare direct integration of (S3-A) with \(X(t)=U(t)X_0U(t)^\dagger\).
- Check \(X^\dagger\), trace, determinant, eigenvalues and Frobenius norm before and after transport.
- Reverse the sampled pose path and measure reconstruction error.
- Test closed loops in \(SO(3)\), including a loop whose \(SU(2)\) lift changes sign.
- Compare the oloid contact conditions with the analytic no-slip model in Kuleshov et al. (2011).
- Keep numerical error separate from exact mathematical claims.

## 14. References

1. A. S. Kuleshov, M. Hubbard, D. L. Peterson and G. Gede, “Motion of the oloid on the horizontal plane,” *Russian Journal of Nonlinear Dynamics*, 7(4), 825–835 (2011), DOI: [10.20537/nd1104006](https://doi.org/10.20537/nd1104006). Oloid rolling, no-slip constraints and kinematic analysis.
2. H. Dirnböck and H. Stachel, “The Development of the Oloid,” *Journal for Geometry and Graphics*, 1(2), 105–118 (1997). Oloid geometry and explicit rolling development.
3. B. C. Hall, *Lie Groups, Lie Algebras, and Representations: An Elementary Introduction*, 2nd ed., Springer (2015). Lie groups and representations.
4. A. J. Hanson, *Visualizing Quaternions*, Morgan Kaufmann (2006), for rotation representations and the relationship between unit quaternions and spatial rotations.
5. Standard rigid-body kinematics references for spatial twists, \(SE(3)\), and point-velocity/contact constraints.

## 15. Step 3 outcome

The complete three-step **reference construction** is

\[
\boxed{\mathcal M_{\mathrm{alg}}=SE(3)\times M_2(\mathbb C),}
\]

\[
\boxed{\dot T=\widehat{\xi}_sT,}
\]

\[
\boxed{\dot X=-\frac{i}{2}[\omega_s\cdot\sigma,X],}
\]

with rolling admissibility, when required, constrained by (S3-E).

The construction is precise and reversible for a prescribed pose path, but its mathematics is standard. The next research phase must seek and validate a genuinely new oloid-dependent coupling rather than claim that the reference equations themselves are original.


## 10. Contact-reduced segment twist

For a nondegenerate contact segment \(S=[x_0,x_1]\) in a fixed plane with unit normal \(n\), set \(d=x_1-x_0\). No-slip at every point of the segment is equivalent to
\[
\omega_s=
u\hat d,\qquad v_s=-
u\hat d\times x_0.
\]
It follows that \(\omega_s\cdot n=0\) and \(v_s\in\operatorname{span}(n)\). This is Proposition 1 of the consolidated contact-reduced theory; the proof subtracts endpoint constraints and uses affine residual dependence along the segment. It is a model-level consequence of standard rigid-body kinematics and the oloid's known two-point contact mode.

In Pauli coordinates \(X=aI+w\cdot\sigma\), the internal flow becomes
\[
\dot a=0,\qquad \dot w=
u\hat d\times w.
\]
For a fixed contact axis, \(\hat d\cdot w\) is constant. For a moving axis its derivative is \(\dot{\hat d}\cdot w\), so this is not generally an invariant.

## 11. Endpoint-factorization limitation

Because the internal law is standard unitary conjugation, \(X(T)\) is determined by the endpoint relative rotation. A closed orientation loop returns \(X\) to its initial value. The matrix state therefore does not encode the detailed contact curve, contact translation or contact-axis winding. This no-contact-history proposition is proved in the consolidated theory document.

This result is a limitation as well as a useful theorem: a future path-sensitive internal state must add a mathematically justified variable or use a different transport law. Simply asserting that the existing matrix state remembers rolling history would be incorrect.

## 12. Contact-axis winding descriptor

On an interval of persistent, nondegenerate segment contact, the unit contact axis lies in the support plane. If it closes to a loop, define
\[
W=\frac{1}{2\pi}\int_0^T n\cdot(\hat d\times\dot{\hat d})\,dt\in\mathbb Z.
\]
This is the standard degree of a map \(S^1\to S^1\), and is invariant under homotopies that keep the axis in-plane and nonzero. A sampled numerical estimator is implemented and tested. The synthetic example demonstrates the estimator. The published one-cycle oloid branch has zero winding by Proposition 4 in the consolidated theory; reachability for other initial conditions and mode transitions remains open.

## 13. Updated status

Implemented and tested:
- point/segment support modes and no-slip compatibility;
- published contact-angle and ground-plane trajectory reproductions;
- contact-axis winding estimator;
- endpoint-only matrix transport and its standard invariants.

Proved in the theory documents:
- segment-contact twist reduction;
- angular-velocity tangency and normal linear-twist consequences;
- endpoint factorization of the matrix transport;
- integer and homotopy invariance of the closed planar contact-axis winding.

Not established:
- a full 3D force-driven physical rolling model with contact reactions, friction and hybrid transitions;
- reachability/classification of winding numbers for actual oloid trajectories;
- a new internal transport law, new algebra or theorem beyond known structures;
- cryptographic hardness or post-quantum security.


## 12. Later mechanics implementation note

The reference matrix transport in this document remains path-driven. Alpha now additionally includes a generic Newton–Euler acceleration evaluator for supplied external wrenches and a one-coordinate gravity-driven Lagrangian model for a two-uniform-thin-lamina oloid idealization. These later modules do not change the matrix transport law and do not constitute a closed 3D contact solver. See `research/SABNAM_NEWTON_EULER_BASELINE.md` and `research/SABNAM_OLOID_REDUCED_LAGRANGIAN.md`.
