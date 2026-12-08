# Segment-stratum flow and the hybrid-theorem extension

**Programme branch:** \`Publication/Novel-Theorem/v0.1.2\`  
**Frozen source:** Cryptographic Capabilities v0.1.1 at \`482483f56dfe1ac756e8b1e6987c8b63e32e7830\`  
**Status:** model-specific reduction recorded; independent full re-derivation and hybrid classification remain open

## 1. Research question

The extension target is not merely to allow a path to touch the point/segment tie set. It must allow a path to spend a nonzero interval in segment contact and then concatenate that interval with point-contact pieces under an explicit regularity convention.

The archived segment equations suggest the following reduction, which must be independently checked against the full source and implementation before acceptance.

## 2. Definitions and conventions

Let \(q=R^Tn\in S^2\) be the body-frame unit support direction and let \(\Sigma\subset S^2\) be the tie curve \(m_1(q)=m_2(q)\). For unit radius, let \(d(q)=b_2(q)-b_1(q)\) be the oriented body-frame segment vector on \(\Sigma\). The support audit records
\[
d(q)\cdot q=0,\qquad \|d(q)\|=\sqrt3.
\]

For geometric radius \(r>0\), write \(d_r(q)=r\,d(q)\). Use the spatial convention
\[
\dot R=\widehat{\omega_s}R,\qquad
\dot p=-\omega_s\times Rb_1(q).
\]
Segment no-slip at both endpoints implies
\[
\omega_s\times R d_r(q)=0,
\]
so, for some scalar \(\kappa(t)\),
\[
\omega_s(t)=\kappa(t)R(t)d_r(q(t)).
\]
The scalar \(\kappa\) is a prescribed kinematic control, not a force law.

## 3. Scalar-flow reduction

Since \(q=R^Tn\) and \(n\) is fixed,
\[
\dot q=-R^T(\omega_s\times n)
      =-(R^T\omega_s)\times q.
\]
Substitution gives
\[
\dot q=-\kappa r\,d(q)\times q.
\]
Define the vector field \(X(q)=-d(q)\times q\) on \(\Sigma\). Since \(d\perp q\), \(\|d\|=\sqrt3\), and \(\|q\|=1\), the archived derivation gives \(\|X(q)\|=\sqrt3\), so the field has no zero on the tie curve.

With
\[
\tau(t)=r\int_{t_0}^{t}\kappa(s)\,ds,
\]
the equation becomes \(dq/d\tau=X(q)\). If \(\Phi_\tau\) is the flow of \(X\), then
\[
q(t)=\Phi_{\tau(t)}(q(t_0)).
\]
Thus a segment-mode path is a scalar reparameterization of a fixed tie-curve flow, not an arbitrary curve in \(\Sigma\). A negative \(\kappa\) reverses traversal; \(\kappa=0\) pauses it.

The orientation and translation reconstruction equations, under the same conventions, are
\[
\dot R=\kappa r\,R\widehat{d(q)},\qquad
\dot p=-\kappa r\,R\big(d(q)\times b_1(q)\big).
\]
They must be checked with the exact endpoint/contact-point definitions before use in a proof.

## 4. Tie-curve coordinate and period

The archived parameterization uses \(q=(x,y,z)\), \(A=\sqrt{x^2+y^2}\), \(B=\sqrt{y^2+z^2}\), and
\[
B-A=y,\qquad A+B=\sqrt{2+y^2},\qquad AB=\frac12,
\]
\[
x=\varepsilon_x\sqrt{A^2-y^2},\qquad
z=\varepsilon_z\sqrt{B^2-y^2},\qquad |y|\le\frac12.
\]
The four sign arcs are asserted to join into one closed curve. Their global connectedness and endpoint joins remain explicit proof obligations.

The archived normalized first integral is
\[
\left(\frac{dy}{d\tau}\right)^2
=2-7y^2-4y^4
=(1-4y^2)(2+y^2).
\]
The full period is recorded as
\[
P=4\int_{-1/2}^{1/2}
\frac{dy}{\sqrt{2-7y^2-4y^4}}
=2\sqrt2\,K(-1/8),
\]
where
\[
K(m)=\int_0^{\pi/2}\frac{d\theta}{\sqrt{1-m\sin^2\theta}}.
\]
The archived numerical value is approximately \(4.313031294999288\) in normalized unit-radius flow time. The integral substitution, elliptic parameter convention, all four arc contributions and numerical value must be independently checked.

## 5. Recorded one-cycle lift and translation

The archived holonomy audit records a one-cycle orientation return in \(SO(3)\) and a spinor lift \(-I\in SU(2)\). It also records the reference-frame translation
\[
\Delta p_\parallel(1)=
\left(\frac{40\pi}{27},-\frac{8\pi\sqrt2}{27},0\right),
\qquad
\|\Delta p_\parallel(1)\|=\frac{8\pi\sqrt3}{9}.
\]
The claimed scaling, yaw covariance, phase convention, reversal and repeated-circuit laws are:
- radius \(r\) scales the translation by \(r\);
- reversal negates the translation;
- \(N\) same-direction circuits add \(N\) copies when the orientation closes each cycle;
- the spinor sign is \((-I)^N\).

These are archived claims pending independent derivation. The translation is part of the complete \(SE(3)\) endpoint; it is not an additional coordinate once the full pose endpoint is retained. The adjoint matrix action cannot distinguish \(U\) from \(-U\).

## 6. Junction conditions

At a globally \(C^1\) pose junction, the common limiting twist must satisfy the segment constraint on the segment side:
\[
\omega_s=\kappa R d_r.
\]
The support discriminator therefore has zero first derivative at that junction. A point-side approach with nonzero transversal discriminator derivative cannot be joined to a positive-duration segment interval with a continuous common twist.

A piecewise-\(C^1\) convention allowing a one-sided velocity corner is a different path class. Grazing transitions require separate higher-order analysis. Neither local tangency nor the scalar-flow reduction alone proves global continuation or endpoint-preserving homotopy.

## 7. Open obligations

1. Re-derive the tie curve and all four arcs from the support minima.
2. Re-derive the vector field and its smoothness/nonvanishing on the entire closed curve.
3. Derive the first integral and period independently, including elliptic-parameter conventions.
4. Re-derive the orientation lift and spinor cycle sign.
5. Independently evaluate the translation integral and verify frame/yaw/phase/reversal laws.
6. Define admissible junctions and prove continuation conditions for each regularity class.
7. Compose segment arcs with point-mode pieces and prove endpoint preservation where claimed.
8. Determine whether proposed invariants are both homotopy-invariant and complete, or find counterexamples.

**Conclusion:** this document records a candidate exact segment-flow reduction and the archived holonomy claims. It does not state or prove a complete global hybrid contact-path classification.
