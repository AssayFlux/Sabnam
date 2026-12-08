# Independent segment-stratum derivation — audit pass 1

**Controlled branch:** Theorem

**Series designation:** SABNAM Hybrid Path Classification Theorem II  
**Audit date:** 2026-12-08  
**Source snapshot:** Cryptographic Capabilities v0.1.1, commit 482483f56dfe1ac756e8b1e6987c8b63e32e7830  
**Scope:** support tie geometry, segment vector field, scalar first integral, normalized period, horizontal-lift angular rate, and one positive-lobe translation integral  
**Status:** exact identities re-derived for the stated ideal kinematic model, including four-lobe translation assembly; explicit source/code boundary mapped; global hybrid classification and a code-level pathwise spinor lift remain open

## 1. Conventions and scope

Let \(q=(x,y,z)=R^Tn\in S^2\), with fixed world support normal \(n\). Define
\[
A=\sqrt{x^2+y^2},\qquad B=\sqrt{y^2+z^2}.
\]
The support minima are
\[
m_1=-\frac y2-A,\qquad m_2=\frac y2-B.
\]
The tie set is \(m_1=m_2\), equivalently \(B-A=y\). The geometric radius is \(r>0\). The scalar \(\kappa(t)\) is a prescribed kinematic control; no force law or friction-selection rule is assumed.

The spatial pose and segment no-slip conventions are
\[
\dot R=\widehat{\omega_s}R,\qquad
\dot p=-\omega_s\times Rb_1,\qquad
\omega_s=\kappa R(rd),
\]
where \(b_1\) is the first active body-frame support point and \(d=b_2-b_1\) is the unit-radius segment vector.

## 2. Exact tie-set parameterization

On the unit sphere,
\[
A^2+B^2=x^2+z^2+2y^2=1+y^2,\qquad B-A=y.
\]
Consequently,
\[
A+B=\sqrt{2+y^2}=:S,\qquad AB=\frac{S^2-y^2}{4}=\frac12,
\]
and
\[
A=\frac{S-y}{2},\qquad B=\frac{S+y}{2}.
\]
The remaining coordinates are
\[
x=\varepsilon_x\sqrt{A^2-y^2},\qquad
z=\varepsilon_z\sqrt{B^2-y^2}.
\]
The two radicands are nonnegative exactly when \(-1/2\le y\le1/2\). For example, when \(y\ge0\), the restrictive inequality is \(A\ge y\), equivalent to \(S\ge3y\), hence \(2+y^2\ge9y^2\), or \(y\le1/2\); the case \(y\le0\) is symmetric.

For each fixed sign pair \((\varepsilon_x,\varepsilon_z)\), this gives one arc. At \(y=1/2\), \(A=1/2\) and \(x=0\), so adjacent arcs join by changing \(\varepsilon_x\). At \(y=-1/2\), \(B=1/2\) and \(z=0\), so adjacent arcs join by changing \(\varepsilon_z\). Their interiors are disjoint because the signs of the nonzero \(x,z\) coordinates distinguish them. Thus the four arcs form one simple closed tie curve.

## 3. Segment vector and nonvanishing tangent field

The active support points are
\[
b_1=\left(-\frac{x}{A},-\frac12-\frac yA,0\right),\qquad
b_2=\left(0,\frac12-\frac yB,-\frac zB\right).
\]
Their difference is
\[
d=\left(\frac{x}{A},1+\frac yA-\frac yB,-\frac zB\right)
 =\left(\frac{x}{A},1+2y^2,-\frac zB\right),
\]
using \(AB=1/2\). Direct substitution gives
\[
d\cdot q=0,\qquad \|d\|^2=3.
\]
For the norm identity, use \(x^2=A^2-y^2\), \(z^2=B^2-y^2\), and
\[
\frac1{A^2}+\frac1{B^2}
=\frac{A^2+B^2}{A^2B^2}=4(1+y^2);
\]
the terms in \(y^2\) and \(y^4\) cancel, leaving \(3\).

Since \(\omega_s=\kappa r Rd\) and \(q=R^Tn\),
\[
\dot q=-R^T(\omega_s\times n)
      =-\kappa r(d\times q).
\]
Thus, with normalized orbit time
\[
\tau(t)=r\int_{t_0}^{t}\kappa(s)\,ds,
\]
the support direction obeys
\[
\frac{dq}{d\tau}=X(q):=-d(q)\times q.
\]
Because \(d\perp q\), \(\|d\|=\sqrt3\), and \(\|q\|=1\), one has \(\|X(q)\|=\sqrt3\). The vector field has no zero on the tie curve. The segment-mode support path is therefore a scalar reparameterization of this one fixed orbit; changing the sign of \(\kappa\) reverses traversal and \(\kappa=0\) pauses it.

## 4. First integral and period

The second component of the vector field is
\[
\frac{dy}{d\tau}
=xz\left(\frac1A+\frac1B\right)
=2Sxz.
\]
Therefore
\[
\left(\frac{dy}{d\tau}\right)^2
=4(2+y^2)(A^2-y^2)(B^2-y^2)
=2-7y^2-4y^4
=(1-4y^2)(2+y^2).
\]
The last equality follows by inserting \(A=(S-y)/2\), \(B=(S+y)/2\) and simplifying. The right-hand side is positive for \(|y|<1/2\), and has simple zeros at the two turning points. These zeros are coordinate turning points: the full vector field \(X\) remains nonzero there and passes continuously onto the adjacent sign arc.

Each of the four sign arcs traverses the full \(y\)-range once. Hence the normalized period is
\[
P=4\int_{-1/2}^{1/2}\frac{dy}{\sqrt{2-7y^2-4y^4}}.
\]
Set \(y=\frac12\sin\theta\). Then
\[
2-7y^2-4y^4=\frac14\cos^2\theta(8+\sin^2\theta),
\qquad
\frac{dy}{\sqrt{2-7y^2-4y^4}}
=\frac{d\theta}{\sqrt{8+\sin^2\theta}}.
\]
It follows that
\[
P=8\int_0^{\pi/2}\frac{d\theta}{\sqrt{8+\sin^2\theta}}
=2\sqrt2\,K(-1/8),
\]
where \(K(m)=\int_0^{\pi/2}(1-m\sin^2\theta)^{-1/2}d\theta\) uses the parameter \(m\). This derivation fixes the parameter convention and the factor of four from the four arcs. The previously recorded numerical value is a quadrature cross-check, not part of the proof.

## 5. Horizontal-lift angular rate

Let \(e=Rd\). Then \(e\perp n\), \(\|e\|^2=3\), and
\[
\dot e=R\dot d,
\]
because the term \(R(d\times d)\) vanishes. If \(\alpha\) is the oriented planar angle of \(e\) in the fixed support plane, then
\[
\frac{d\alpha}{d\tau}
=\frac{n\cdot(e\times de/d\tau)}{\|e\|^2}
=\frac{q\cdot(d\times d')}{3},
\]
where \(d'=dd/d\tau\). Differentiating the explicit \(A,B,x,z,d\) expressions on the interior of each sign arc gives
\[
q\cdot(d\times d')=12y,
\qquad\text{hence}\qquad
\frac{d\alpha}{d\tau}=4y.
\]
For this differentiation one may use
\[
A'=\frac12\left(\frac yS-1\right),\quad
B'=\frac12\left(\frac yS+1\right),\quad
x'=\frac{AA'-y}{x},\quad
z'=\frac{BB'-y}{z},
\]
together with \(y'=2Sxz\). The identity extends to the arc endpoints by continuity of the geometric vector field and segment direction. This verifies the local angular-rate identity used by the translation calculation.

## 6. One positive-lobe translation integral

The common support value on the tie set is
\[
h=q\cdot b_1=m_1=m_2=-A-\frac y2=-\frac12\sqrt{2+y^2}.
\]
Write \(b_1=hq+t\) with \(t\perp q\). Since \(d,t\in q^\perp\), the vector \(d\times t\) is parallel to \(q\), so
\[
\Pi_{q^\perp}(d\times b_1)=h(d\times q).
\]
Using \(\dot q=-\kappa r(d\times q)\), \(Rq=n\), and the pose translation equation gives the exact projected identity
\[
\Pi_{n^\perp}\dot p=hR\dot q.
\]
Thus the horizontal displacement is the line integral \(\oint hR\,dq\).

On a positive \(y\)-lobe, let \(\beta(y)=\arcsin((8y^2+7)/9)\) and \(\beta_0=\arcsin(7/9)\). The angular-rate identity and the first integral give \(d\alpha/dy=4y/\sqrt{Q(y)}=\beta'(y)\) on the rising half, where \(Q(y)=(1-4y^2)(2+y^2)\). On the falling half the sign reverses. Pairing the two halves yields
\[
e^{i(\alpha_\uparrow-\alpha_0)}
+e^{i(\alpha_\downarrow-\alpha_0)}
=2i e^{-i\beta_0}\sin\beta(y).
\]
The contribution of this paired positive lobe is consequently
\[
\Delta p_{\mathrm{lobe}}
=-2\sqrt3\,e^{i(\alpha_0-\beta_0)}
\int_0^{1/2}\frac{h(y)\sin\beta(y)}{\sqrt{Q(y)}}\,dy.
\]
Since
\[
h(y)\sin\beta(y)
=-\frac{(8y^2+7)\sqrt{2+y^2}}{18},
\]
the integral reduces to
\[
-\frac1{18}\int_0^{1/2}\frac{8y^2+7}{\sqrt{1-4y^2}}\,dy
=-\frac{\pi}{9}.
\]
Therefore
\[
\Delta p_{\mathrm{lobe}}
=\frac{2\pi\sqrt3}{9}e^{i(\alpha_0-\beta_0)}.
\]

**Initial boundary of pass 1:** the derivation above first established only one paired positive-lobe contribution. The four-lobe phase assembly is now supplied independently in §10 below; the full-cycle vector is promoted only after that exact assembly, not from the archived numerical benchmark.

## 7. Geometric orientation holonomy

The tie curve is a simple closed curve. The proper rotation
\[
S(x,y,z)=(z,-y,x)
\]
has determinant \(+1\) and exchanges the two support branches, so it maps the discriminator to its negative and exchanges the two complementary regions bounded by the tie curve. Since it preserves spherical area and the two regions partition the unit sphere, each region has area \(2\pi\).

The segment lift satisfies \(d\cdot q=0\), so it is the standard horizontal/parallel-transport lift of the support-direction curve on the unit sphere. The standard spherical holonomy theorem gives a rotation by the enclosed solid angle modulo \(2\pi\). The one-cycle \(SO(3)\) holonomy is therefore the identity, with continuous \(SU(2)\) lift \(-I\). This is a standard geometric consequence under the stated simple-loop and connection hypotheses, not a new algebraic identity. The adjoint action erases the central sign:
\[
(-U)X(-U)^\dagger=UXU^\dagger.
\]

## 8. Audit disposition

| Claim | Pass-1 disposition |
|---|---|
| Tie-set parameterization and four-arc closure | Re-derived for the stated unit-sphere support model |
| \(d\cdot q=0\), \(\|d\|=\sqrt3\) | Re-derived algebraically |
| Segment scalar-flow reduction | Re-derived for prescribed-control segment no-slip |
| Quartic first integral | Re-derived algebraically |
| Elliptic period and parameter convention | Re-derived, including four-arc factor |
| Angular-rate identity \(d\alpha/d\tau=4y\) | Re-derived on arc interiors; endpoint extension by continuity |
| \(SO(3)\) identity and \(SU(2)\) lift \(-I\) | Follows from standard spherical holonomy theorem after equal-area argument |
| One paired positive-lobe translation | Re-derived |
| Full four-lobe translation vector | Verified by the explicit phase assembly in §10 |
| Point/segment junction theorem | Not addressed by this derivation |
| Global hybrid path classification | Open |

No force-driven reachability, friction law, global hybrid homotopy classification, cryptographic hardness, or novelty claim follows from this audit.


## 9. Independent algebraic and quadrature cross-checks

A separate symbolic-algebra pass on the interior of a fixed sign arc used the explicit positive-root chart \(A=(\sqrt{2+y^2}-y)/2\), \(B=(\sqrt{2+y^2}+y)/2\), \(x=\sqrt{A^2-y^2}\), \(z=\sqrt{B^2-y^2}\). After substituting \(q_\tau=-d\times q\) and differentiating \(d\) along that vector field, the following exact residuals simplify identically to zero:
\[
q\cdot d=0,\qquad d\cdot d-3=0,
\]
\[
\left(\frac{dy}{d\tau}\right)^2-(2-7y^2-4y^4)=0,
\qquad
q\cdot(d\times d')-12y=0.
\]
This is an independent algebraic consistency check on the hand derivation; the proof obligations remain the displayed substitutions and endpoint-continuity argument, not the output of a computer algebra system.

A separate high-precision quadrature comparison gives
\[
2\sqrt2K(-1/8)=4.3130312949992864708773499976006441\ldots
\]
and evaluates the quartic period integral to the same displayed precision (the residual at the working quadrature precision is approximately \(2.6\times10^{-22}\)). The paired-lobe scalar integral evaluates to
\[
-0.3490658503988659153847\ldots=-\frac{\pi}{9}.
\]
These numerical values are cross-checks only; the exact substitutions above establish the closed forms.


## 10. Independent four-lobe phase assembly and exact full-cycle translation

The missing step is not merely that the scalar integrand depends on \(y^2\): the world-frame phase of each lobe must also be tracked. Let
\[
Q(y)=(1-4y^2)(2+y^2),\qquad
\beta(u)=\arcsin\!\left(\frac{8u^2+7}{9}\right),\qquad
\beta_0=\arcsin(7/9),
\]
for \(0\le u\le1/2\), and put
\[
\delta_0=\frac\pi2-\beta_0.
\]
The segment-orbit identities give \(d\alpha/d\tau=4y\) and \(|dy/d\tau|=\sqrt{Q(y)}\). The world horizontal differential is
\[
R\,dq=(n\times e)\,d\tau,
\qquad e=Rd=\sqrt3(\cos\alpha,\sin\alpha,0),
\]
so in complex horizontal coordinates it is \(i\sqrt3e^{i\alpha}d\tau\). The support height \(h=-\tfrac12\sqrt{2+y^2}\) is even in \(y\).

For a positive lobe starting at phase \(\alpha_0\), the rising and falling phases at the same value \(u=y\) are
\[
\alpha_+(u)=\alpha_0+\beta(u)-\beta_0,
\qquad
\alpha_-(u)=\alpha_0+\pi-\beta(u)-\beta_0.
\]
Their exponential sum is
\[
e^{i\alpha_+(u)}+e^{i\alpha_-(u)}
=2i e^{i(\alpha_0-\beta_0)}\sin\beta(u).
\]
Multiplication by \(i\sqrt3\), followed by \(d\tau=du/\sqrt{Q(u)}\) on each half, gives the positive-lobe displacement already calculated in §6:
\[
D_+(\alpha_0)
=-2\sqrt3e^{i(\alpha_0-\beta_0)}
\int_0^{1/2}\frac{h(u)\sin\beta(u)}{\sqrt{Q(u)}}du
=\frac{2\pi\sqrt3}{9}e^{i(\alpha_0-\beta_0)}.
\]

For the following negative lobe, put \(u=-y\). Its starting phase is
\[
\alpha_s=\alpha_0+2\delta_0
=\alpha_0+\pi-2\beta_0,
\]
because the preceding positive lobe increases \(\alpha\) by \(2\delta_0\). On the negative lobe \(d\alpha/d\tau=-4u\). At a fixed \(u\), the two half-lobe phases are
\[
\widetilde\alpha_+(u)=\alpha_s-\beta(u)+\beta_0,
\qquad
\widetilde\alpha_-(u)=\alpha_s-\pi+\beta(u)+\beta_0.
\]
Hence
\[
e^{i\widetilde\alpha_+(u)}
+e^{i\widetilde\alpha_-(u)}
=-2i e^{i(\alpha_s+\beta_0)}\sin\beta(u).
\]
The factor from \(R\,dq=i\sqrt3e^{i\alpha}d\tau\) is therefore
\[
2\sqrt3e^{i(\alpha_s+\beta_0)}
\int_0^{1/2}\frac{h(u)\sin\beta(u)}{\sqrt{Q(u)}}du.
\]
Since \(\alpha_s+\beta_0=\alpha_0+\pi-\beta_0\), one has
\[
e^{i(\alpha_s+\beta_0)}
=-e^{i(\alpha_0-\beta_0)}.
\]
The negative-lobe displacement is consequently exactly
\[
D_-(\alpha_s)
=-2\sqrt3e^{i(\alpha_0-\beta_0)}
\int_0^{1/2}\frac{h(u)\sin\beta(u)}{\sqrt{Q(u)}}du
=D_+(\alpha_0).
\]
The negative lobe returns \(\alpha\) to \(\alpha_0\). The next positive and negative lobes therefore repeat the same two phases and the same two displacement vectors. All four lobe contributions are equal, with no unproved phase assumption.

Using the exact scalar integral from §6,
\[
\int_0^{1/2}\frac{h(u)\sin\beta(u)}{\sqrt{Q(u)}}du=-\frac\pi9,
\]
the full-cycle displacement is
\[
\boxed{
\Delta p_\parallel
=4D_+(\alpha_0)
=\frac{8\pi\sqrt3}{9}
\begin{pmatrix}
\cos(\alpha_0-\beta_0)\\
\sin(\alpha_0-\beta_0)\\
0
\end{pmatrix}.
}
\]
For the reference lift \(q_0=(1/\sqrt2,0,1/\sqrt2)\), \(R_0=R_y(-\pi/4)\), the initial segment direction is \(e_0=(\sqrt2,1,0)\), so \(\alpha_0=\arctan(1/\sqrt2)\). Exact trigonometric simplification gives
\[
\cos(\alpha_0-\beta_0)=\frac5{3\sqrt3},
\qquad
\sin(\alpha_0-\beta_0)=-\frac{\sqrt2}{3\sqrt3},
\]
and hence
\[
\boxed{
\Delta p_\parallel=
\left(\frac{40\pi}{27},-\frac{8\pi\sqrt2}{27},0\right),
\qquad
\|\Delta p_\parallel\|=\frac{8\pi\sqrt3}{9}.
}
\]

This closes the exact four-lobe phase assembly for the stated unit-radius prescribed-control segment orbit. Radius scaling, reversal and repetition remain as stated in the archived translation audit; the displacement is part of the full \(SE(3)\) endpoint, not an independent extra invariant. This does not prove the global hybrid path classification.


## 11. Active implementation correspondence and non-implementation boundary

The exact segment-stratum derivation is an analytical reduction; it must not be confused with an implemented segment-orbit integrator.

| Mathematical object | Active implementation correspondence | Boundary |
|---|---|---|
| Support minima and point/segment exposed-face classification | src/sabnam/geometry.py, lines 82–140; src/sabnam/rolling.py, lines 44–69 | Evaluates the instantaneous support face; does not integrate the tie-orbit ODE |
| Instantaneous segment no-slip compatibility | src/sabnam/rolling.py, lines 71–94; src/sabnam/geometry.py, lines 154–205 | Accepts a supplied angular velocity; it is not a force law or orbit solver |
| Contact-axis sample degree | src/sabnam/rolling.py, lines 165–214 | Polygonal degree; continuous-path equality is conditional on a separately justified bound |
| SU(2) rotation-vector increment and chronological product | src/sabnam/transport.py, lines 13–52 | Generic algebra helper; no continuous segment trajectory is wired into it |
| Segment tie-orbit vector field, normalized period and full-cycle translation | This document, §§2–6 and 10 | Analytically derived; no matching production integrator or end-to-end numerical regression currently exists |
| One-cycle SU(2) lift -I | Standard spherical holonomy argument in §7 | Analytic lift under the stated horizontal-lift convention; not encoded in the finite endpoint and not accumulated by active rolling code |

The spatial convention is Rdot = hat(omega_s) R, with omega_s = kappa r R d and q = R^T n. The generic transport helper uses U(r) = exp(-i r·sigma/2) and left chronological composition U_new U_old. These conventions are mathematically compatible as a chosen double-cover representation only after fixing the Pauli-to-angular-velocity sign convention; the repository has not yet added a test that feeds an integrated rolling angular-velocity path into this SU(2) helper and compares the induced SO(3) action. Therefore this mapping is documentary and exposes the remaining integration proof/test rather than claiming that it is closed.
