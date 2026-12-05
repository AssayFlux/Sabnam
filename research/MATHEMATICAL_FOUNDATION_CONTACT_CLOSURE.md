# SABNAM Mathematical Foundation — Contact-Complete Kinematic Closure

**Author:** Md Safarujjaman  
**Date:** 2026-12-05  
**Branch:** Alpha  
**Status:** Derived kinematic model and proved contact-compatibility results; not force-driven dynamics and not a novelty claim.

## 1. Scope

This note closes the support-face classification and instantaneous ideal no-slip constraints for the stated oloid convex hull against a fixed plane. It does not determine angular velocity over time. That requires a mechanical model or a prescribed control input.

## 2. Oloid support geometry

Let
\[
C_1=\{(x,y,0):x^2+(y+\tfrac12)^2=1\},\quad
C_2=\{(0,y,z):(y-\tfrac12)^2+z^2=1\},
\quad B=\operatorname{conv}(C_1\cup C_2).
\]
For \(q=(q_x,q_y,q_z)\),
\[
m_1(q)=-\tfrac12q_y-\sqrt{q_x^2+q_y^2},\quad
m_2(q)=\tfrac12q_y-\sqrt{q_y^2+q_z^2},\quad
h_B^-(q)=\min(m_1,m_2).
\]
When the projected directions are nonzero, the circle minimizers are
\[
b_1=(-q_x/r_1,-\tfrac12-q_y/r_1,0),\quad r_1=\sqrt{q_x^2+q_y^2},
\]
\[
b_2=(0,\tfrac12-q_y/r_2,-q_z/r_2),\quad r_2=\sqrt{q_y^2+q_z^2}.
\]
If a projected direction vanishes, the functional is constant on that generating circle.

For a pose \((R,p)\) and unit plane normal \(n\), \(q=R^Tn\) and the signed gap is
\[
g(R,p;n)=n\cdot p+h_B^-(R^Tn).
\]
Contact is \(g=0\). Since \(R\in SO(3)\) and \(\|n\|=1\), the support direction \(q\) is nonzero.

## 3. Contact-face classification

**Theorem 1 (point/segment classification).** For every nonzero support direction \(q\), the exposed support face of this particular oloid convex hull is either a point or a segment. A segment occurs when both nondegenerate circle minima tie.

**Proof.** A linear functional minimized over a convex hull has an exposed face equal to the convex hull of its minimizer sets on the generating circles. If both projected directions are nonzero, each circle has a unique minimizer. A strict inequality between the two support values selects one point; equality selects the segment joining the two points.

It remains to rule out an exposed full circle for nonzero \(q\). If \(r_1=0\), then \(q_x=q_y=0\) and \(q_z\ne0\). Thus \(m_1=0\) while \(m_2=-|q_z|<0\), so circle 1 is not active. If \(r_2=0\), then \(q_y=q_z=0\) and \(q_x\ne0\). Thus \(m_2=0\) while \(m_1=-|q_x|<0\), so circle 2 is not active. Hence a zero projected direction never belongs to the minimizing support face for nonzero \(q\). The only possible exposed faces are a point or the segment between two unique minimizers. \(\square\)

This also explains why the low-level support routine may report a zero-projection degeneracy for an arbitrary direction, but the degeneracy is inactive for every unit plane normal after minimization over this particular convex hull.

**Corollary 1 (constant contact-segment length).** In the segment-contact case, the distance between the two body-frame support generators is exactly \(\sqrt3\) for unit radius (and \(r\sqrt3\) for radius \(r\)).

**Proof.** Write \(r_1=\sqrt{q_x^2+q_y^2}\) and \(r_2=\sqrt{q_y^2+q_z^2}\). At a tie, \(r_2-r_1=q_y\). The endpoint difference is
\[
d=b_2-b_1=\left(\frac{q_x}{r_1},\,
1+\frac{q_y}{r_1}-\frac{q_y}{r_2},\,
-\frac{q_z}{r_2}\right).
\]
Using \(q_x^2=r_1^2-q_y^2\), \(q_z^2=r_2^2-q_y^2\), and \(r_2-r_1=q_y\), direct expansion gives
\[
\|d\|^2
=3- q_y^2\left(\frac1{r_1}-\frac1{r_2}\right)^2
+\frac{q_y^4}{r_1^2r_2^2}
=3.
\]
Scaling the generating-circle radius by \(r\) scales the segment length by \(r\). \(\square\)

This constant length is already reported in Kuleshov et al. (2011), who give \(AB=R\sqrt3\); it is a reproduced property, not a new SABNAM discovery.

## 4. Exact no-slip compatibility

Use the spatial-twist convention
\[
\dot R=\widehat\omega_sR,\quad \dot p=\omega_s\times p+v_s.
\]
A body-fixed contact point \(b\) has world position \(x=Rb+p\) and velocity
\[
\dot x=\omega_s\times x+v_s.
\]
No-slip requires \(v_s+\omega_s\times x=0\) at every point of the exposed face.

**Theorem 2 (segment compatibility).** For a segment with world endpoints \(x_0,x_1\), one spatial translation velocity satisfies no-slip on the entire segment if and only if
\[
\omega_s\times(x_1-x_0)=0.
\]
When it exists, \(v_s=-\omega_s\times x_0\).

**Proof.** Subtracting the endpoint equations proves necessity. For \(x(\lambda)=x_0+\lambda(x_1-x_0)\), the residual equals
\[
v_s+\omega_s\times x(\lambda)
=(v_s+\omega_s\times x_0)+\lambda\omega_s\times(x_1-x_0)=0.
\]
The condition is sufficient, and the equation at \(x_0\) gives uniqueness. \(\square\)

For point contact, any instantaneous \(\omega_s\) is compatible, with \(v_s=-\omega_s\times x_0\).

## 5. Pose kinematics

For an admissible point or segment contact,
\[
\dot R=\widehat\omega_sR,\quad
\dot p=\omega_s\times p+v_s.
\]
Using a contact generator \(b_0\) and \(v_s=-\omega_s\times(Rb_0+p)\),
\[
\boxed{\dot p=-\omega_s\times Rb_0.}
\]
For segment contact, \(\omega_s\) must be parallel to the world contact segment. This is a complete instantaneous kinematic constraint for the ideal rigid-body support model. It does not determine the time evolution of \(\omega_s\).

## 6. Internal matrix transport

For \(X\in M_2(\mathbb C)\), define
\[
\Omega(t)=-\frac{i}{2}\omega_s(t)\cdot\sigma,\quad
\dot X=[\Omega(t),X].
\]
For a prescribed admissible pose path, this is the standard \(SU(2)\) lift and unitary-conjugation action. If \(U\) solves \(\dot U=\Omega U\), then
\[
X(t)=U(t)X(0)U(t)^\dagger.
\]
The evolution is invertible and preserves trace, determinant, characteristic polynomial, eigenvalues, singular values and Frobenius norm. Contact geometry restricts admissible \(\omega_s\); it does not create a new internal generator. No novelty is claimed for this standard matrix action.

## 7. Closed and open work

Closed:
- exact support-face classification for the specified convex hull and nonzero plane normal;
- point and segment no-slip compatibility;
- necessary-and-sufficient segment angular-velocity condition;
- instantaneous pose derivative for admissible twists;
- standard matrix transport along a prescribed admissible path.

Still open:
- a force-driven rolling initial-value problem and angular-velocity law;
- impact, frictional slip, elastic deformation and non-smooth contact transitions;
- equation-by-equation reproduction of published oloid rolling dynamics;
- a genuinely new geometry-dependent internal-state law or theorem;
- any finite hard problem or cryptographic security claim.

A physical dynamics model must specify inertia/mass distribution, gravity, applied forces and torques, contact reactions, friction assumptions, and initial pose/velocity. Choosing these without physical evidence would manufacture rather than derive a model.

## 8. Reproducibility and prior-work boundary

The implementation in `src/sabnam/rolling.py` classifies point and segment contact and evaluates admissible instantaneous no-slip twists. Tests cover both modes, segment compatibility/rejection, and non-contact rejection. Floating-point tests are numerical checks, not substitutes for the proofs.

Oloid geometry and rolling are established topics. Kuleshov, Hubbard, Peterson and Gede (2011), “Motion of the oloid on the horizontal plane,” *Russian Journal of Nonlinear Dynamics* 7(4), 825–835, DOI 10.20537/nd1104006, study oloid rolling and no-slip constraints. This derivation is for the explicitly stated convex-hull model and does not claim priority over that work. An equation-by-equation reproduction remains necessary before stronger claims.

## 9. Conclusion

The SABNAM reference foundation is kinematically closed for the stated ideal rigid-body contact model and standard internal matrix transport. Physical dynamics and discovery of a genuinely new mathematical structure remain open. SABNAM remains exploratory research software, not a completed new mathematical discipline or cryptographic system.

## 9. Published one-parameter contact benchmark

Kuleshov et al. (2011, pp. 830–831) parameterize the two ground-contact points using \(\theta\) and \(\psi\), with
\[
\cos\psi=-\frac{\cos\theta}{1+\cos\theta},\qquad
\sin\psi=\frac{\sqrt{1+2\cos\theta}}{1+\cos\theta},
\quad -\frac{2\pi}{3}\le\theta\le\frac{2\pi}{3}.
\]
In their body frame, centered at the midpoint of the disk centers,
\[
r_A=R(\sin\theta,-\tfrac12-\cos\theta,0),\quad
r_B=R(0,\tfrac12+\cos\psi,-\sin\psi).
\]
The implementation reproduces this parameterization as `oloid_contact_parameterization` and tests its domain, scaling, and constant separation \(\|r_B-r_A\|=R\sqrt3\). Kuleshov et al. also state that the angular velocity is collinear with the line joining the two contact points (their two-point contact discussion, p. 829). Therefore the fixed separation and parallel-angular-velocity constraint are known oloid kinematics, reproduced here as validation targets rather than novelty claims.


## 10. Published ground-plane contact trajectories

For \(-2\pi/3<\theta<2\pi/3\), Kuleshov et al. (2011, pp. 832–834) derive the fixed-plane contact-point trajectories. Define
\[
A(\theta)=\arcsin\left(\frac{2}{\sqrt3}\sin\frac\theta2\right)
+\arcsin\left(\frac{\sin(\theta/2)}{\sqrt3\cos(\theta/2)}\right).
\]
Then the published expressions are
\[
x_A=\frac{2R\sqrt3}{9}\left[
A(\theta)+2\sin\frac\theta2\sqrt{1+2\cos\theta}
\right],
\]
\[
y_A=\frac{8R\sqrt3}{9}\sin^2\frac\theta2
-\frac{2R\sqrt3}{9}\ln\left(\cos\frac\theta2\right),
\]
\[
x_B=\frac{2R\sqrt3}{9}\left[
A(\theta)-\frac{2\sin(\theta/2)}{1+\cos\theta}
\sqrt{1+2\cos\theta}
\right],
\]
\[
y_B=\frac{7R\sqrt3}{9}
+\frac{2R\sqrt3}{9\cos^2(\theta/2)}
-\frac{2R\sqrt3}{9}\ln\left(\cos\frac\theta2\right).
\]
The API `oloid_contact_trajectories` reproduces these expressions in the paper's ground-plane coordinate convention. Tests check the domain, radius scaling and the published invariant
\[
\sqrt{(x_B-x_A)^2+(y_B-y_A)^2}=R\sqrt3.
\]
These equations are a reproduction of prior work, not a SABNAM discovery. They provide a concrete analytic benchmark for future numerical rolling integration.

