# SABNAM Mathematical Foundation — Contact-Complete Kinematic Closure

**Author:** Md Safarujjaman  
**Date:** 2026-12-05  
**Branch:** Alpha  
**Status:** Derived kinematic model and proved contact-compatibility results; not a force-driven dynamics theory and not a novelty claim.

## 1. Objective

The earlier implementation computed support minima and checked finite no-slip generators, but did not expose a complete classification of support-face modes. This note closes that gap for the stated convex-hull body and a fixed plane.

The result is a complete instantaneous no-slip kinematic constraint for point, segment, and whole-circle contact modes. It does not determine angular velocity as a function of time. That requires a mechanical model or prescribed control input.

## 2. Geometric definition

Let
\[
C_1=\{(x,y,0):x^2+(y+\tfrac12)^2=1\},\quad
C_2=\{(0,y,z):(y-\tfrac12)^2+z^2=1\},
\]
and \(B=\operatorname{conv}(C_1\cup C_2)\).

For \(q=(q_x,q_y,q_z)\), define
\[
m_1(q)=-\tfrac12q_y-\sqrt{q_x^2+q_y^2},\quad
m_2(q)=\tfrac12q_y-\sqrt{q_y^2+q_z^2}.
\]
Then \(h_B^-(q)=\min(m_1(q),m_2(q))\). For nonzero projected directions, the circle minimizers are
\[
b_1=(-q_x/r_1,-\tfrac12-q_y/r_1,0),\quad r_1=\sqrt{q_x^2+q_y^2},
\]
\[
b_2=(0,\tfrac12-q_y/r_2,-q_z/r_2),\quad r_2=\sqrt{q_y^2+q_z^2}.
\]
A zero projected direction makes the entire corresponding circle minimizing.

For a pose \((R,p)\) and unit plane normal \(n\), put \(q=R^Tn\). The signed gap is
\[
g(R,p;n)=n\cdot p+h_B^-(R^Tn).
\]
Contact means \(g=0\).

## 3. Contact-face classification theorem

**Theorem 1 (support-face modes).** For a nonzero support direction \(q\):

1. If one circle has the strict lower support value and its projected direction is nonzero, the exposed face is one point.
2. If both nondegenerate circle minima tie, the exposed face is the segment joining their minimizers.
3. If a circle has zero projected direction and supplies the strict minimum, the exposed face is the entire generating circle.
4. If \(q=0\), the whole body is exposed. This cannot occur for a unit plane normal and \(R\in SO(3)\), since \(\|R^Tn\|=1\).

**Proof.** A linear functional minimized over a convex hull has as its exposed face the convex hull of its minimizer sets on the generating sets. A nonzero projection onto a circle's plane gives a unique antipodal minimizer; a zero projection makes the functional constant on that circle. A strict minimum selects only one generating minimizer set; a tie selects the convex hull of both. These are precisely the listed cases. \(\square\)

## 4. Exact no-slip compatibility

Use the spatial-twist convention
\[
\dot R=\widehat\omega_sR,\quad \dot p=\omega_s\times p+v_s.
\]
A body-fixed contact point \(b\) has world position \(x=Rb+p\) and velocity
\[
\dot x=\omega_s\times x+v_s.
\]
Ideal no-slip requires \(v_s+\omega_s\times x=0\) for every point of the exposed contact face.

**Theorem 2 (segment compatibility).** For a segment contact with world endpoints \(x_0,x_1\), a single spatial translation velocity satisfies no-slip on the entire segment if and only if
\[
\omega_s\times(x_1-x_0)=0.
\]
When it exists, \(v_s=-\omega_s\times x_0\).

**Proof.** Subtracting the endpoint equations proves necessity. For any point \(x(\lambda)=x_0+\lambda(x_1-x_0)\), the residual is
\[
v_s+\omega_s\times x(\lambda)
=(v_s+\omega_s\times x_0)+\lambda\omega_s\times(x_1-x_0)=0.
\]
Thus the condition is sufficient. The endpoint equation also makes \(v_s\) unique. \(\square\)

**Theorem 3 (circle-contact rigidity).** If the exposed contact set contains an entire nondegenerate circle, no-slip at every point forces \(\omega_s=0\) and \(v_s=0\).

**Proof.** Differences of points on a circle span its two-dimensional plane. Subtracting pairs of no-slip equations forces \(\omega_s\) to be parallel to every vector in that plane, hence \(\omega_s=0\). Substitution gives \(v_s=0\). \(\square\)

For point contact, any instantaneous \(\omega_s\) is compatible, with \(v_s=-\omega_s\times x_0\).

## 5. Pose kinematics

For any compatible finite contact mode,
\[
\dot R=\widehat\omega_sR,\quad
\dot p=\omega_s\times p+v_s.
\]
Using \(v_s=-\omega_s\times(Rb_0+p)\),
\[
\boxed{\dot p=-\omega_s\times Rb_0.}
\]
This applies to point contact and to segment contact when the parallelism condition holds. Full-circle contact permits only the zero twist.

Angular velocity remains an input. These constraints do not calculate torque, reaction forces, energy exchange or the time history of \(\omega_s\).

## 6. Coupling to the internal matrix state

For \(X\in M_2(\mathbb C)\), let
\[
\Omega(t)=-\frac{i}{2}\omega_s(t)\cdot\sigma,\quad
\dot X=[\Omega(t),X].
\]
For a prescribed admissible pose path, this is the standard \(SU(2)\) lift and unitary-conjugation action. If \(U\) solves \(\dot U=\Omega U\), then
\[
X(t)=U(t)X(0)U(t)^\dagger.
\]
It preserves trace, determinant, characteristic polynomial, eigenvalues, singular values and Frobenius norm, and is invertible.

The contact geometry constrains admissible \(\omega_s\); it does not create a new internal generator. This is a well-defined coupling of a constrained spatial path to an internal state, not a demonstrated new algebra or invariant.

## 7. What is closed and what remains open

Closed in this step:
- support-face classification for the stated convex hull;
- point, segment and full-circle no-slip compatibility;
- necessary-and-sufficient segment angular-velocity condition;
- zero-twist consequence for full-circle contact;
- instantaneous pose derivative for each classified mode;
- standard matrix transport along a prescribed admissible path.

Not closed:
- a force-driven rolling initial-value problem;
- a unique angular-velocity law;
- impact, frictional slip, elastic deformation or non-smooth contact transitions;
- a genuinely new internal-state coupling or theorem;
- any finite hard problem or cryptographic security claim.

A physical dynamics model must specify mass distribution/inertia, gravity, applied forces and torques, contact reactions, friction assumptions, and initial pose/velocity. Choosing these without physical evidence would manufacture a model rather than derive one.

## 8. Reproducibility

The implementation in `src/sabnam/rolling.py` classifies support-face modes and evaluates admissible instantaneous no-slip twists. Tests cover point contact, tied two-circle segment contact, segment compatibility and rejection, full-circle contact, and non-contact rejection. Floating-point tests are numerical checks, not substitutes for the proofs.

## 9. Prior-work boundary

Oloid geometry and rolling are established topics. Kuleshov, Hubbard, Peterson and Gede (2011), “Motion of the oloid on the horizontal plane,” *Russian Journal of Nonlinear Dynamics* 7(4), 825–835, DOI 10.20537/nd1104006, study oloid rolling and no-slip constraints. This derivation is for the explicitly stated convex-hull model and does not claim priority over that work. An equation-by-equation reproduction remains necessary before stronger claims.

The matrix component uses the standard Pauli basis and \(SU(2)\to SO(3)\) adjoint action. No novelty is claimed.

## 10. Conclusion

The SABNAM reference foundation is now kinematically closed for the stated ideal rigid-body contact model and standard internal matrix transport. Physical dynamics and discovery of a genuinely new mathematical structure remain open. SABNAM remains exploratory research software, not a completed new mathematical discipline or cryptographic system.
