# Independent cycle-holonomy proof audit

**Series:** SABNAM Hybrid Path Classification Theorem II  
**Author:** Md Safarujjaman  
**Dedication:** Sabnam Sultana (SABNAM)  
**Date:** 2026-12-08  
**Status:** The alternative angular parametrization, ruling-angle identity, orientation lift and exact one-cycle translation have been checked against the independent segment-stratum derivation. The proof is specific to the stated ideal prescribed-control oloid model.

## 1. Scope and conventions

Let
\[
C_1=\{(x,y,0):x^2+(y+\tfrac12)^2=1\},\quad
C_2=\{(0,y,z):(y-\tfrac12)^2+z^2=1\},
\]
and \(\mathcal B=\operatorname{conv}(C_1\cup C_2)\). Let \(q=R^Tn=(x,y,z)\in S^2\), \(A=(x^2+y^2)^{1/2}\), \(B=(y^2+z^2)^{1/2}\). On the tie set \(\Sigma\), \(B-A=y\), \(AB=1/2\), and \(A+B=\sqrt{2+y^2}\).

Use the spatial convention
\[
\dot R=\widehat{\omega_s}R,\qquad \omega_s=\kappa R d,
\]
where \(d=b_2-b_1\) is the unit-radius body segment vector. Then
\[
\dot q=-\kappa(d\times q).
\]
For \(\tau=\int\kappa\,dt\), the tie-orbit equation is
\[
q'=-d(q)\times q=q\times d(q).
\]
The scalar control is prescribed. No force law or friction-selection rule is assumed.

## 2. Correct support-gradient identity

The support minima are
\[
m_1=-\frac y2-A,\qquad m_2=\frac y2-B,
\]
so \(\Delta=m_1-m_2=B-A-y\). On \(A,B>0\),
\[
\boxed{\nabla\Delta=
\left(-\frac{x}{A},\frac{y}{B}-\frac{y}{A}-1,\frac{z}{B}\right)=-d.}
\]
The coordinate order is \((x,y,z)\). An earlier ledger entry E15 incorrectly placed the \(z/B\) component in the second slot and the \(y\)-derivative in the third slot. That transposition is corrected in the current ledger. The corrected vector is tangent to \(S^2\) on \(\Sigma\), nonzero there, and makes \(\Sigma\) a regular curve.

## 3. Global angular parametrization of the tie curve

Define
\[
y=\frac12\sin\theta,\qquad xz=\frac12\cos\theta.
\]
From \(AB=1/2\) and \(A^2+B^2=1+y^2\),
\[
x^2z^2=(A^2-y^2)(B^2-y^2)=\frac14-y^2.
\]
The second component of \(q'=q\times d\) is
\[
y'=xz\left(\frac1A+\frac1B\right)=2xz(A+B).
\]
Using \(A+B=\sqrt{2+y^2}\) gives
\[
y'=\cos\theta\sqrt{2+y^2},\qquad
\boxed{\theta'=2\sqrt{2+y^2}=\sqrt{8+\sin^2\theta}.}
\]
The identity extends across \(\cos\theta=0\) by continuity of the nonvanishing vector field.

The signs of \((x,z)\) pass successively through
\[
(+,+),\quad(-,+),\quad(-,-),\quad(+,-),
\]
with \(x=0\) at \(y=1/2\) and \(z=0\) at \(y=-1/2\). The four sign arcs join only at these turning points and close first when \(\theta=4\pi\). Thus \(\Sigma\) is one simple closed curve, traversed once over \(0\le\theta\le4\pi\).

The normalized period is
\[
P=\int_0^{4\pi}\frac{d\theta}{\sqrt{8+\sin^2\theta}}
=8\int_0^{\pi/2}\frac{d\theta}{\sqrt{8+\sin^2\theta}}
=2\sqrt2\,K(-1/8),
\]
where
\[
K(m)=\int_0^{\pi/2}\frac{d\phi}{\sqrt{1-m\sin^2\phi}}
\]
uses the elliptic parameter \(m\), not the modulus.

## 4. Ruling-direction angular velocity

Let \(e=Rd\). Since \(\dot R=R\widehat d\) in normalized time and \(d\times d=0\),
\[
e'=R d'.
\]
Write \(e=\sqrt3(\cos\alpha,\sin\alpha,0)\) in the fixed support plane. Then
\[
\alpha'=\frac{n\cdot(e\times e')}{3}
=\frac{q\cdot(d\times d')}{3}
=\frac{d'\cdot(q\times d)}{3}.
\]
Put \(v=q\times d\). Differentiating \(d=-\nabla\Delta=\nabla A-\nabla B+(0,1,0)\) along \(q'=v\) gives
\[
d'\cdot v=\operatorname{Hess}A(v,v)-\operatorname{Hess}B(v,v).
\]
The Hessian quadratic forms are
\[
\operatorname{Hess}A(v,v)=\frac{(xv_y-yv_x)^2}{A^3},\quad
\operatorname{Hess}B(v,v)=\frac{(yv_z-zv_y)^2}{B^3}.
\]
Using
\[
v=\left(-\frac{zB}{A},\,2xz(A+B),\,\frac{xA}{B}\right),
\]
one obtains
\[
xv_y-yv_x=2Az,\qquad yv_z-zv_y=-2Bx.
\]
Consequently
\[
d'\cdot v=\frac{4z^2}{A}-\frac{4x^2}{B}
=8(z^2B-x^2A)=12y,
\]
where the last equality follows from \(B-A=y\) and \(AB=1/2\). Hence
\[
\boxed{\frac{d\alpha}{d\tau}=4y.}
\]

Combining this with \(y=\tfrac12\sin\theta\) and \(\theta'=\sqrt{8+\sin^2\theta}\),
\[
\frac{d\alpha}{d\theta}
=\frac{2\sin\theta}{\sqrt{9-\cos^2\theta}},
\]
so
\[
\boxed{\alpha(\theta)=\alpha_*-
2\arcsin\!\left(\frac{\cos\theta}{3}\right).}
\]
The angle returns to its initial value after \(\theta\) traverses \(4\pi\).

## 5. Orientation holonomy and the SU(2) sign

The moving frame
\[
F(\theta)=\left(q,\frac d{\sqrt3},\frac{q\times d}{\sqrt3}\right)
\]
is an oriented orthonormal frame along the simple closed curve \(\Sigma\subset S^2\). The condition \(d\cdot q=0\) means that its tangent direction is parallel transported by the Levi-Civita connection of the sphere: the lift is horizontal for the bundle \(SO(3)\to S^2\).

The proper rotation \(S(x,y,z)=(z,-y,x)\) exchanges the two generating circles and sends \(\Delta\) to \(-\Delta\). It therefore exchanges the two complementary regions bounded by \(\Sigma\). Their spherical areas are equal, hence each has area \(2\pi\). By the standard spherical holonomy theorem, parallel transport around \(\Sigma\) rotates the tangent frame by the enclosed area modulo \(2\pi\). Thus the \(SO(3)\) orientation returns to its initial value. The continuous \(SU(2)\) lift records the unreduced \(2\pi\) rotation:
\[
\boxed{U(P)=-U(0).}
\]
This is a standard geometric holonomy consequence under the stated horizontal-lift convention; it is not claimed as a new property of the double cover.

## 6. Exact translation holonomy

On the tie set, the common support value is
\[
h=q\cdot b_1=-\frac12\sqrt{2+y^2}.
\]
Write \(b_1=hq+t\), \(t\perp q\). Since \(d,t\in q^\perp\), \(d\times t\) is parallel to \(q\). The point no-slip law gives
\[
\dot p=-R(d\times b_1)
\]
in normalized time. Its horizontal component is
\[
\dot p_\parallel=hR(q\times d)=h(n\times e).
\]
In complex horizontal coordinates this is \(i\sqrt3\,h e^{i\alpha}\). Since
\[
h=-\frac12\sqrt{2+y^2}=-\frac{\theta'}4,
\qquad h\,d\tau=-\frac14d\theta,
\]
one full cycle gives
\[
\Delta p_\parallel=-\frac{i\sqrt3}{4}
\int_0^{4\pi}e^{i\alpha(\theta)}\,d\theta.
\]
Substitute the angular formula:
\[
e^{i\alpha(\theta)}
=e^{i\alpha_*}
\exp\!\left[-2i\arcsin\!\left(\frac{\cos\theta}{3}\right)\right].
\]
Using
\[
e^{-2i\arcsin u}=1-2u^2-2iu\sqrt{1-u^2},
\]
the imaginary-in-the-exponential term integrates to zero over \(0\le\theta\le4\pi\), while
\[
\int_0^{4\pi}\left(1-\frac{2\cos^2\theta}{9}\right)d\theta
=\frac{32\pi}{9}.
\]
Therefore
\[
\boxed{\Delta p_\parallel=-i\frac{8\sqrt3\pi}{9}e^{i\alpha_*}},
\qquad
\boxed{\|\Delta p_\parallel\|=\frac{8\sqrt3\pi}{9}.}
\]
The vertical displacement is zero because the contact height is periodic. For radius \(r\), the displacement is multiplied by \(r\).

For the reference pose
\[
q_0=\frac{(1,0,1)}{\sqrt2},\qquad R_0=R_y(-\pi/4),
\]
one has \(e_0=R_0d(q_0)=(\sqrt2,1,0)\), so \(\alpha_0=\arctan(1/\sqrt2)\) and
\[
\alpha_*=\alpha_0+2\arcsin(1/3).
\]
The identity
\[
2\arcsin(1/3)-\frac\pi2=-\arcsin(7/9)
\]
gives
\[
\Delta p_\parallel=
\left(\frac{40\pi}{27},-\frac{8\sqrt2\pi}{27},0\right),
\]
which agrees exactly with the four-lobe phase assembly in the independent segment-stratum derivation.

## 7. Reconciliation and claim boundary

The angular-parameter proof and the four-lobe proof are two independent evaluations of the same unit-radius translation holonomy. The phase relation above identifies their angle conventions. Their agreement is an exact algebraic cross-check, not a priority claim.

The following are not established by this result:
- a force-driven or friction-selected rolling law;
- a numerical segment-orbit integrator or end-to-end software validation;
- a complete classification of the hybrid path space;
- cryptographic hardness or security;
- novelty of the oloid, its ruling length, or ordinary spherical holonomy.

The oloid geometry and rolling motion must be compared equation by equation with the cited prior literature before any novelty claim is made. The potential separate contribution is the exact treatment of the specified hybrid path-space homotopy, not the classical oloid geometry itself.
