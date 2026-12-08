# Hybrid Segment-Contact Stratum: Independent Orbit Audit

**Branch:** `Publication/Cryptographic-Capabilities/v0.1.1`  
**Date:** 2026-12-07  
**Status:** positive kinematic result; not a cryptographic candidate  
**Scope:** exact geometry of the ideal oloid point/segment support model already specified in Stage 2

## 1. Result

The segment-contact tie set is not merely a switching boundary with an instantaneous compatibility test. It contains a one-dimensional closed support-direction curve, and the segment no-slip constraint induces a tangent vector field on that curve. Thus nontrivial segment-contact rolling paths are kinematically admissible when their angular velocity is parallel to the active segment.

This closes a geometric question left implicit in the earlier transition discussion. It does **not** establish a new cryptographic invariant, a force-driven trajectory, or additional hardness. The orbit is a mechanics-derived one-dimensional degree of freedom and must not be promoted to a security parameter.

## 2. Exact tie-set parameterization

Use the unit support direction (q=(x,y,z)=R^Tn), with
[
\rho_1=\sqrt{x^2+y^2},\qquad \rho_2=\sqrt{y^2+z^2}.
]
The tie condition (m_1=m_2) is
[
\rho_2-\rho_1=y.
]
Set (A=\rho_1), (B=\rho_2). Since (B-A=y), while
[
A^2+B^2=x^2+z^2+2y^2=1+y^2,
]
we obtain
[
A+B=\sqrt{2+y^2},\qquad
A=\frac{\sqrt{2+y^2}-y}{2},\quad
B=\frac{\sqrt{2+y^2}+y}{2}.
]
The remaining coordinates are
[
x=\varepsilon_x\sqrt{A^2-y^2},\qquad
z=\varepsilon_z\sqrt{B^2-y^2},
\qquad \varepsilon_x,\varepsilon_z\in\{-1,+1\}.
]
The nonnegative radicands require and are equivalent to
[
-\frac12\le y\le\frac12.
]
The four sign arcs join at their endpoints (where respectively (z=0) or (x=0)), giving a closed tie curve on the unit sphere. This parameterization is exact; the only square roots are the geometric coordinates themselves.

## 3. Segment direction and admissible vector field

The active body-frame support generators are
[
b_1=\left(-\frac{x}{A},-\frac12-\frac{y}{A},0\right),\qquad
b_2=\left(0,\frac12-\frac{y}{B},-\frac{z}{B}\right).
]
Their difference is
[
d=b_2-b_1=
\left(\frac{x}{A},1+\frac{y}{A}-\frac{y}{B},-\frac{z}{B}\right).
]
Because (AB=\tfrac12), this simplifies to
[
d=\left(\frac{x}{A},1+2y^2,-\frac{z}{B}\right),\qquad \|d\|=\sqrt3.
]

For spatial angular velocity parallel to the world segment, write
[
\omega_s=\kappa R d.
]
Differentiating (q=R^Tn), with fixed (n), gives
[
\dot q=-R^T(\omega_s\times n)
       =-\kappa(d\times q).
]
The segment direction is therefore not an arbitrary control: once the scalar rate \(\kappa\) is selected, the support direction follows this vector field.

The tie constraint is preserved by the field. On the positive-sign arc, for example,
[
\dot y=\kappa xz\left(\frac1A+\frac1B\right),
]
and the other sign arcs give the corresponding sign through (xz). Substitution of the expressions above yields the first integral
[
\boxed{\left(\frac{\dot y}{\kappa}\right)^2
=2-7y^2-4y^4.}
]
The right-hand side is positive for (|y|<1/2) and vanishes at the two endpoints. The full vector field remains tangent there and joins adjacent sign arcs; the zero of \(\dot y\) is a turning point of this coordinate, not a zero of the geometric vector field.

For constant nonzero \(\kappa\), the support direction traverses the closed tie curve periodically. Its period in the normalized parameter \(\tau=\int\kappa\,dt\) is
[
P=4\int_{-1/2}^{1/2}\frac{dy}{\sqrt{2-7y^2-4y^4}},
]
which is finite because the endpoint zeros are simple. Reversing the sign of \(\kappa\) reverses traversal. This is a kinematic orbit statement, not a force law.

## 4. What is newly established here—and what is not

**Positive result:** the point/segment support tie admits a closed one-dimensional support-direction orbit compatible with the exact segment no-slip condition. The transition constraints are therefore geometrically integrable along this stratum; the segment mode is not limited to an isolated static configuration.

**Not established:**
- a unique force-driven or friction-selected time law;
- a nontrivial net pose holonomy after one complete orbit;
- an observable independent of the existing endpoint after gauge reduction;
- a scalable family, secret/public boundary, sampler, or hardness assumption;
- a cryptographic primitive or post-quantum security.

In particular, a closed loop in (q=R^Tn) does not imply that (R) returns to its initial value. The possible orientation/translation displacement after one orbit must be computed separately before claiming a holonomy. That calculation is the next mathematical gate.

## 5. Independent regression coverage

`tests/test_hybrid_segment_stratum.py` checks:
1. unit norm and exact support tie across all four sign arcs;
2. constant segment length \(\sqrt3\);
3. tangency of the segment no-slip vector field to the tie curve;
4. the quartic first integral for \(\dot y/\kappa\).

These tests are numerical regression checks of the derived identities. They do not replace the algebraic derivation above or constitute external specialist review.

## 6. Stage implications

- **Stage 1:** the current finite point-contact cryptographic candidate remains NO-GO. This is a new mechanics-derived object outside that candidate's interface and merits a separate mathematical review; it does not retroactively change the prior Stage 1 decision.
- **Stage 2:** the prescribed-control contact model remains as specified. This audit sharpens the segment-stratum geometry but does not claim force-driven dynamics.
- **Stage 3:** the prior gauge-reduction result remains scoped to the smooth point-contact chart. Hybrid segment paths are not yet included in its information map.
- **Next gate:** derive and independently verify the full (SE(3)) displacement after one closed support-direction orbit, including dependence on the initial yaw/fiber coordinate and the scalar traversal. Only if a well-defined path observable survives endpoint/gauge reduction should a new Stage 1 review be opened.

No previous reports or negative evidence are replaced.


## 7. Follow-up: full SE(3) orbit experiment (2026-12-07)

The full segment-mode lift was integrated numerically:
\[
\dot R=R\widehat d,\qquad
\dot p=-R(d\times b_1),\qquad
\dot q=-d\times q,
\]
with \(\kappa=1\), initial \(q_0=(1/\sqrt2,0,1/\sqrt2)\), \(R_0=R_y(-\pi/4)\), and the initial contact height set by the support function. A pure-Python RK4 reproduction is committed at `benchmarks/hybrid_segment_orbit_holonomy.py`.

At 10,000 and 20,000 RK4 steps over the Simpson-evaluated period, the numerical results agree to the displayed precision:
- period: \(P\approx4.313031294999276\);
- final support direction returns to \(q_0\) (20k-step Euclidean error about \(3.4\times10^{-14}\));
- final orientation returns to \(R_0\) (maximum matrix-entry residual about \(3.4\times10^{-14}\));
- net translation is approximately \((4.6542113386516,-1.3164097594543,0)\);
- maximum sampled contact-gap drift is about \(6.8\times10^{-15}\).

Repeating the 10k-step integration with initial world yaw \(0.4\) rad rotates the horizontal displacement by the same yaw; the covariance residual is about \(1.1\times10^{-14}\). This is strong numerical evidence for a pure-translation one-cycle displacement for the selected initial condition and expected world-frame covariance.

**Qualification:** this is not an exact proof that rotational closure holds for every starting point on the tie curve, nor a closed-form evaluation of the translation. Closure of \(q=R^Tn\) alone does not imply closure of \(R\). The exact one-cycle holonomy and its dependence on starting point, yaw, radius and traversal direction remain open. The previous point-contact cryptographic NO-GO is unchanged.


## 8. Geometric phase and SU(2) lift (2026-12-07)

The segment angular-velocity axis is exactly horizontal relative to the support direction:
\[
d\cdot q=0.
\]
Indeed, using \(x^2=A^2-y^2\), \(z^2=B^2-y^2\), \(B-A=y\), and \(AB=1/2\),
\[
d\cdot q
=\frac{x^2}{A}+y(1+2y^2)-\frac{z^2}{B}
=A-B+y+2y^3+y^2\left(\frac1B-\frac1A\right)=0.
\]
Thus \(\dot R=R\widehat d\), \(q=R^Tn\), and \(\dot q=-d\times q\) describe the horizontal (parallel-transport) lift of the support-direction curve for the standard connection \(d\cdot q=0\) on the unit sphere.

The tie curve is a single simple closed curve: its four sign arcs \((\varepsilon_x,\varepsilon_z)\) join pairwise at \(y=\pm1/2\) to form one four-edge cycle. The proper rotation
\[
S(x,y,z)=(z,-y,x)
\]
has determinant +1 and exchanges the two support values, hence sends \(\Delta=m_1-m_2\) to \(-\Delta\). It therefore exchanges the two regions bounded by the tie curve while preserving spherical area. Since the total sphere area is \(4\pi\), each region has area \(2\pi\).

For the unit sphere, Gauss-Bonnet / the standard parallel-transport holonomy theorem gives a rotation by the enclosed solid angle modulo \(2\pi\). The one-cycle rotational holonomy is therefore \(2\pi\) (up to orientation), which is the identity in \(SO(3)\). Its continuous lift to \(SU(2)\), however, is the central element
\[
\boxed{U_{\mathrm{cycle}}=-I.}
\]
This is a topological \(\mathbb Z_2\) sign for one traversal; reversing the loop gives the same central sign, and repeating it \(N\) times gives \((-I)^N\).

A separate pure-Python quaternion integration is provided in `benchmarks/hybrid_segment_spinor_holonomy.py`. For 10k, 20k and 40k RK4 steps it numerically returns the final unit quaternion as the negative of its initial value, while the support direction closes. This is a numerical cross-check of the exact geometric argument above.

**Representation boundary:** the sign is visible in the fundamental spinor lift, but it disappears under the adjoint action on a matrix:
\[
(-U)X(-U)^\dagger=UXU^\dagger.
\]
Therefore the already-defined SABNAM matrix-conjugation transport cannot read out this \(\mathbb Z_2\) sign. Exposing it requires an actual spinor/fundamental-representation state, not the adjoint matrix observable. No new coupling has been introduced.

**Cryptographic boundary:** the sign is determined by the public geometry and the number of completed cycles. It is efficiently predictable and is not a secret, one-way map, hardness assumption, or cryptographic primitive. It is a positive mechanics-derived topological transport result and a candidate observable for further mathematical study only.


## 9. Exact reduction of the translational holonomy integrand

The numerical translation can be reduced to a compact exact line integral. Let \(h(q)=q\cdot b_1=q\cdot b_2\) be the common support value, and decompose
\[
b_1=hq+t,\qquad t\cdot q=0.
\]
Since \(d=b_2-b_1\) also satisfies \(d\cdot q=0\), both \(d\) and \(t\) lie in the tangent plane \(q^\perp\). Therefore \(d\times t\) is parallel to \(q\), and
\[
\Pi_{q^\perp}(d\times b_1)
=\Pi_{q^\perp}(d\times(hq+t))
=h(d\times q).
\]
For arbitrary scalar rate \(\kappa\), the no-slip equations give
\[
\dot p=-\kappa R(d\times b_1),\qquad
\dot q=-\kappa(d\times q).
\]
Projecting onto the fixed support plane \(n^\perp\), using \(Rq=n\), yields the exact identity
\[
\boxed{\Pi_{n^\perp}\dot p=h(q)R\dot q.}
\]
The support value on the tie set simplifies to
\[
h(q)=m_1(q)=m_2(q)=-\frac12\sqrt{2+y^2}.
\]
Consequently the one-cycle horizontal translation is exactly
\[
\boxed{\Delta p_\parallel
=\oint_{\text{tie curve}}h(q)R(q)\,dq,}
\]
where \(R(q)\) is the horizontal lift determined by the segment no-slip connection. This formula is invariant under reparameterization of the orbit. Its weighted development integral has since been evaluated in elementary closed form in §10 and the companion [translational holonomy audit](HYBRID_SEGMENT_TRANSLATION_HOLONOMY_AUDIT.md): the unit-radius magnitude is \(8\pi\sqrt3/9\), and the reference vector is \((40\pi/27,-8\pi\sqrt2/27,0)\).

The regression test test_exact_horizontal_translation_integrand checks the body-frame projection identity on all four sign arcs. The full-pose benchmark independently checks the exact vector against the coupled ODE.


## 10. Follow-up: exact translational holonomy evaluation (2026-12-07)

The open integral in §9 has now been evaluated exactly in the companion [Hybrid Segment-Contact Translational Holonomy Audit](HYBRID_SEGMENT_TRANSLATION_HOLONOMY_AUDIT.md).

The normalized orbit period is \(P=2\sqrt2 K(-1/8)\). Differentiating the world-frame segment direction gives the exact angular-rate identity \(\dot\alpha=4y\). This reduces the weighted translation integral to elementary functions and yields
\[
\|\Delta p_\parallel\|=\frac{8\pi\sqrt3}{9}.
\]
For the reference initial frame \(R_0=R_y(-\pi/4)\), the exact vector is
\[
\Delta p_\parallel=
\left(\frac{40\pi}{27},-\frac{8\pi\sqrt2}{27},0\right).
\]
The result scales linearly with oloid radius, is invariant under a phase shift along the same horizontal lift, rotates covariantly under world yaw, and reverses sign under reversed traversal.

This is a positive exact geometric result, not an additional independent path-history coordinate beyond the complete SE(3) endpoint and not a cryptographic hardness basis. The previous point-contact Stage 1 NO-GO remains unchanged; broader hybrid path families have not been promoted to Stage 2.
