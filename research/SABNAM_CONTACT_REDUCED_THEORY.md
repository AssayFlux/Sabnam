# SABNAM — Contact-Reduced Geometric–Algebraic Theory

**Document:** SABNAM-CRGA-01  
**Author:** Md Safarujjaman  
**Branch:** Alpha  
**Status:** Formal reference theory and derived propositions; originality not established  
**Date:** 2026-12-05

## 1. Purpose and epistemic status

This document consolidates the current SABNAM model into one mathematical object. It makes the contact constraint, admissible twist, internal matrix transport, and a path-sensitive contact-axis descriptor explicit.

The framework is project-specific in its choice of the oloid, contact mode and internal state. Its mathematical ingredients are established: convex support geometry, rigid-body twists, the (SU(2)) adjoint representation, and the degree of a map (S^1\to S^1). The propositions below are derived here for the stated model, but they are not asserted to be previously unknown theorems. A systematic novelty review and independent expert review are still required.

The word *theory* in this document means a closed set of definitions, assumptions, equations and proved consequences for a reference model. It does not mean a newly discovered branch of mathematics.

## 2. Geometric object and pose

Let (R_0>0) be the generating-circle radius. In body coordinates, define

\[
C_1=\{(x,y,0):x^2+(y+R_0/2)^2=R_0^2\},
\]
\[
C_2=\{(0,y,z):(y-R_0/2)^2+z^2=R_0^2\},
\qquad B=\operatorname{conv}(C_1\cup C_2).
\]

The body pose is (T=(R,p)\in SE(3)), with (R\in SO(3)), (p\in\mathbb R^3). A body point (b\in B) has world position (x=Rb+p).

A fixed support plane is
\[
P=\{x\in\mathbb R^3:n\cdot x=0\},\qquad \|n\|=1.
\]
The body is in contact when its minimum support gap is zero:
\[
g(R,p;n)=n\cdot p+h^-_B(R^Tn)=0.
\]

The support-face classification implemented for this convex hull gives a point or a segment for every nonzero support direction. In segment mode, the two contact generators are denoted (b_0,b_1), and their world positions are (x_j=Rb_j+p\).

## 3. Spatial twist convention

Use the spatial twist
\[
\widehat\xi_s=\dot T T^{-1}
=\begin{pmatrix}\widehat\omega_s&v_s\\0&0\end{pmatrix},
\qquad \dot T=\widehat\xi_sT.
\]
Thus
\[
\dot R=\widehat\omega_sR,\qquad
\dot p=\omega_s\times p+v_s,
\]
and the world velocity of any fixed body point (b) is
\[
\dot x=\omega_s\times x+v_s.
\]
The frame convention is part of the model; replacing it with a body twist requires the (SE(3)) adjoint transformation.

## 4. Contact-reduced twist proposition

**Proposition 1 (segment-contact twist reduction).** Suppose the instantaneous contact set is the nondegenerate segment
\[
S=\{x(s)=x_0+s d:0\le s\le1\},\qquad d=x_1-x_0\ne0,
\]
contained in the support plane (P). There exists a spatial twist satisfying ideal no-slip at every point of (S) if and only if
\[
\omega_s\times d=0,\qquad v_s=-\omega_s\times x_0.
\]
Equivalently, for a scalar rate \(\nu\in\mathbb R\) and unit contact axis \(\hat d=d/\|d\|\),
\[
\boxed{\omega_s=\nu\hat d,\qquad
v_s=-\nu\hat d\times x_0.}
\]
Because (d,x_0\in n^\perp), this also implies
\[
\boxed{\omega_s\cdot n=0,\qquad v_s\in\operatorname{span}(n).}
\]

**Proof.** No-slip at the two endpoints requires
\[
v_s+\omega_s\times x_0=0,\qquad
v_s+\omega_s\times x_1=0.
\]
Subtracting gives \(\omega_s\times(x_1-x_0)=0\), hence \(\omega_s\) is parallel to nonzero (d). The first endpoint equation fixes (v_s=-\omega_s\times x_0). Conversely, these equations make the residual zero at both endpoints; since the residual is affine in (s), it vanishes on the whole segment. Finally (x_0,d\in n^\perp), so \(\omega_s\in n^\perp\), and the cross product of two vectors in (n^\perp\) is parallel to (n). \(\square\)

For the unit-radius oloid, the contact segment has length \(\sqrt3\), a known result in the oloid literature. This constant is a geometric scale, not a new invariant discovered by SABNAM.

**Interpretation.** In segment mode, the instantaneous admissible spatial twist is one-dimensional: its scalar magnitude is free, but its axis and translational component are fixed by the current contact segment and support plane. In point mode, one pointwise no-slip equation fixes (v_s) for any supplied \(\omega_s\); it does not by itself determine \(\omega_s\).

## 5. Internal algebraic state

Let the internal state be (X\in M_2(\mathbb C)). With the Pauli basis,
\[
X=aI_2+w\cdot\sigma,\qquad a\in\mathbb C,\quad w\in\mathbb C^3.
\]
For a prescribed spatial angular velocity define
\[
\Omega_s=-\frac{i}{2}\omega_s\cdot\sigma,
\qquad \dot X=[\Omega_s,X].
\]
The Pauli multiplication identities yield
\[
\dot a=0,\qquad \dot w=\omega_s\times w.
\]
In segment mode, Proposition 1 reduces this to
\[
\boxed{\dot w=\nu\hat d\times w.}
\]
Consequently
\[
\hat d\cdot\dot w=0
\]
at each instant. If the contact axis is constant, \(\hat d\cdot w\) is constant and the component of (w) perpendicular to \(\hat d\) rotates in its orthogonal plane. If the axis varies, then
\[
\frac{d}{dt}(\hat d\cdot w)=\dot{\hat d}\cdot w;
\]
the projection is not generally conserved.

This generator is the standard (SU(2)) adjoint action. The contact geometry restricts the allowed angular velocity; it does not create a new matrix algebra or a new commutator law. Unitary conjugation preserves trace, determinant, characteristic polynomial, eigenvalues, singular values and Frobenius norm.

## 6. No-contact-history theorem for the present matrix state

**Proposition 2 (endpoint factorization).** Let (R(t)\) be a continuous orientation path and let (X(t)) evolve only by the standard conjugation transport above. Then the final matrix is determined by the initial matrix and the endpoint rotation, not by the detailed contact path. In particular, if (R(T)=R(0)), then (X(T)=X(0)).

**Proof.** Lift the orientation path to (U(t)\in SU(2)). The solution is (X(T)=U(T)X(0)U(T)^\dagger). For a fixed endpoint rotation, the two possible lifts differ only by sign. More generally, the lift endpoint is one of the two lifts of the endpoint relative rotation. Conjugation by (U) and by (-U) is identical. If the relative endpoint rotation is the identity, (U(T)=\pm U(0)), so conjugation returns (X(0)). Thus contact translation, contact-point history and the path's intermediate shape are not recorded by this state law. \(\square\)

**Consequence.** The present (X\)-transport cannot distinguish two rolling histories with the same endpoint orientation. A claim that it stores contact history, creates nontrivial contact holonomy, or adds cryptographic hardness would be false without an additional state variable or a different, justified transport law.

## 7. Contact-axis winding descriptor

During a continuous segment-contact interval, the unit contact axis \(\hat d(t)\) lies in the fixed support plane. If the segment remains nondegenerate and the axis closes after a cycle, it defines a continuous loop
\[
\hat d:S^1\to S^1\subset n^\perp.
\]
Choose an oriented orthonormal basis \((e_1,e_2)\) of the plane and write
\[
\hat d(t)=\cos\varphi(t)e_1+\sin\varphi(t)e_2.
\]
The contact-axis winding number is
\[
\boxed{W[\hat d]=\frac{1}{2\pi}
\int_0^T n\cdot(\hat d\times\dot{\hat d})\,dt
=\frac{\varphi(T)-\varphi(0)}{2\pi}\in\mathbb Z.}
\]

**Proposition 3 (integer and homotopy invariance).** For a continuous closed unit-axis loop in the support plane, the winding number is an integer and is unchanged under any continuous deformation through closed loops that remain in the plane and never pass through a zero axis.

**Proof.** A continuous lift of the circle-valued angle exists on the interval ([0,T]). Closure implies the terminal angle differs from the initial angle by (2\pi k) for some integer (k). Substitution into the integral gives (W=k). Under a homotopy of loops, the degree is integer-valued and varies continuously, hence is constant. \(\square\)

This is the standard degree of a map (S^1\to S^1), applied to the oloid contact axis. It is a candidate path-history descriptor that is not present in the endpoint-only matrix state. The repository's numerical function estimates this integer from ordered samples; antipodal adjacent samples are rejected because the shortest angular increment is ambiguous.

**Important open condition.** The winding descriptor is defined only on a closed interval of persistent, nondegenerate segment contact. The published Kuleshov one-cycle branch is proved below to have zero winding. Whether other initial conditions, mode transitions or rolling branches can realize nonzero winding remains unproved. The synthetic example is a topology/API demonstration, not a simulated physical roll.

## 8. Candidate extended state

A minimal bookkeeping extension for research experiments is
\[
\mathcal S_{\mathrm{ext}}=(T,X,W),
\]
where (W\) is attached only after a closed segment-contact loop has been completed. This is not a continuous state equation and does not alter the matrix transport. It simply records a topological descriptor of the contact-axis history.

A future continuous extension would need to define how (W) is accumulated across open paths, point/segment mode transitions, axis degeneracies, changes of support plane and noisy numerical data. No such rule is asserted here.

## 9. Diagram of dependencies

\[
\text{Oloid geometry}\to\text{support face}\to\text{contact segment}\to
\text{admissible twist}\to\text{orientation path}\to X(t)
\]
\[
\hspace{7em}\searrow\text{contact-axis loop}\to W\in\mathbb Z
\]

The (X)-branch records endpoint orientation through standard conjugation. The (W)-branch records a separate topological property of a closed contact-axis path. Reachability and independence of these descriptors for physically admissible oloid motion are open questions.

## 10. What has and has not been established

Established in the stated model:
- the segment no-slip compatibility condition and reduced twist;
- tangency of the angular velocity and normality of the spatial linear twist in segment mode;
- the standard Pauli-coordinate internal equation;
- endpoint factorization of the orientation-only conjugation transport;
- integer and homotopy invariance of the contact-axis winding number for closed planar axis loops.

Not established:
- novelty of any proposition relative to all prior literature;
- reachability of nonzero contact-axis winding by a physical oloid roll;
- force-driven dynamics or contact-mode transitions;
- a new algebra, new Lax pair, or new continuous internal transport;
- an independent invariant of the physical dynamics beyond the winding descriptor's topological definition;
- any cryptographic hardness or post-quantum security.

## 11. References

1. A. S. Kuleshov, M. Hubbard, D. L. Peterson and G. Gede, “Motion of the oloid on the horizontal plane,” *Russian Journal of Nonlinear Dynamics*, 7(4), 825–835 (2011), DOI: [10.20537/nd1104006](https://doi.org/10.20537/nd1104006). Their work studies the oloid's no-slip motion, contact-point trajectories and dynamics.
2. H. Dirnböck and H. Stachel, “The Development of the Oloid,” *Journal for Geometry and Graphics*, 1(2), 105–118 (1997).
3. J. E. Marsden and W. S. Koon, “The Geometric Structure of Nonholonomic Mechanics,” *Proceedings of the 36th IEEE Conference on Decision and Control* (1997), pp. 4856–4862.
4. B. C. Hall, *Lie Groups, Lie Algebras, and Representations*, 2nd ed., Springer (2015).
5. K. M. Lynch and F. C. Park, *Modern Robotics: Mechanics, Planning, and Control*, Cambridge University Press (2017).
6. Standard algebraic topology: the degree of a continuous map (S^1\to S^1); the winding number is not introduced as a new topological invariant by SABNAM.

## 12. Research status

SABNAM now has a formal contact-reduced geometric–algebraic reference theory with proved model-level propositions and a reproducible topological diagnostic. It remains a research framework assembled from established mathematics. A genuinely original mathematical discovery requires a further result—such as a nontrivial reachability theorem, a new contact-induced invariant, or a justified transport law—that survives comparison with the cited literature and independent review.


## 13. Zero-winding theorem for the published horizontal-plane contact-axis branch

The published contact trajectories provide more than a constant contact separation. Let
\[
D(\theta)=B(\theta)-A(\theta)=(D_x(\theta),D_y(\theta)),
\qquad -\frac{2\pi}{3}\le\theta\le\frac{2\pi}{3}.
\]
Subtracting the published coordinates gives
\[
D_x(\theta)=-\frac{4R_0\sqrt3}{9}
\frac{(2+\cos\theta)\sin(\theta/2)\sqrt{1+2\cos\theta}}
{1+\cos\theta},
\]
\[
D_y(\theta)=\frac{R_0\sqrt3}{9}
\left(7+2\sec^2\frac\theta2-8\sin^2\frac\theta2\right).
\]
Set \(u=\sin^2(\theta/2)\). On the full parameter interval, \(0\le u\le3/4\), and
\[
f(u)=7+\frac{2}{1-u}-8u.
\]
Now
\[
f'(u)=\frac{2}{(1-u)^2}-8,\qquad
f''(u)=\frac{4}{(1-u)^3}>0.
\]
The unique minimum on \([0,3/4]\) occurs at \(u=1/2\), where \(f(1/2)=7\). Therefore
\[
\boxed{D_y(\theta)\ge\frac{7R_0\sqrt3}{9}>0.}
\]
At both endpoints \(\theta=\pm2\pi/3\), the square-root factor in \(D_x\) vanishes and \(D_y=R_0\sqrt3\). Hence the unit contact axis \(D(\theta)/\|D(\theta)\|\) begins and ends at \((0,1)\), and the entire closed curve remains in the open half-plane \(D_y>0\).

**Proposition 4 (zero winding on the published contact-axis branch).** Every closed contact-axis path whose image lies in the Kuleshov et al. published parameterized branch over \([-2\pi/3,2\pi/3]\) has
\[
\boxed{W=0.}
\]

**Proof.** The strict inequality \(D_y>0\) places the complete axis loop inside the open semicircle of unit vectors with positive second coordinate. This open semicircle is contractible, so the loop is null-homotopic in \(S^1\). Its degree/winding number is therefore zero. The published full parameter interval itself closes at the two endpoint directions. \(\square\)

This is a derived corollary of the published Kuleshov contact trajectories, not a new trajectory formula. It rules out nonzero winding for any closed path that remains in this published contact-axis image, not merely for one traversal. A fixed change of initial ground-plane yaw rotates the entire image and does not change this conclusion. It does not classify other contact geometries, mode transitions through point contact, different support surfaces or non-ideal rolling.

The API oloid_contact_axis_direction evaluates the unit direction directly from these formulas, including both endpoints. Tests check its agreement with the published trajectory difference, positivity of its second component, radius independence and zero winding over the full interval.

