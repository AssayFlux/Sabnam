# F0 Convention Freeze and F4 Thin-Lamina Independent Check

**Programme:** SABNAM theorem research  
**Branch:** `Publication/Novel-Theorem/v0.1.2`  
**Audit date:** 2026-12-08  
**Source snapshot:** `Publication/Cryptographic-Capabilities/v0.1.1` archived in this branch  
**Source file:** `provenance/Publication-Cryptographic-Capabilities-v0.1.1/research/SABNAM_OLOID_REDUCED_LAGRANGIAN.md`  
**Source blob:** `4b213bfffa486fb190b2936ce95b9ab9c6440dd4`  
**Classification:** internal independent algebraic check; not external peer review.

## 1. Result summary

This audit freezes the principal pose/twist conventions used by subsequent formula checks and independently recomputes selected thin-lamina reduced-model expressions by symbolic differentiation and direct inertia accounting.

| Item | Result | Status |
|---|---|---|
| Spatial pose/twist convention | Consistent with ẋR=hat(ω_s)R and ẋp=ω_s×p+v_s | Conditionally verified |
| Body/spatial twist conversion | v_b=Rᵀv_s and ω_b=Rᵀω_s | Verified algebraically |
| Quaternion multiplication side | Body angular velocity acts on right; spatial angular velocity on left | Convention frozen |
| Two-lamina inertia tensor | MR² diag(5/8,1/4,5/8) | Verified by direct parallel-axis calculation |
| Thin-lamina generalized inertia A(θ) | Closed form reproduced; A(0)=29MR²/128 | Symbolically verified |
| A'(θ) | Source expression reproduced exactly | Symbolically verified |
| Corrected gravitational potential derivative | Source expression reproduced exactly | Symbolically verified |
| Euler–Lagrange equation | Follows from L=½Aθ̇²−V | Verified algebraically |
| Physical model / literature match | Not established by symbolic algebra | Open |

“Verified” here means the stated algebraic identity has been independently recomputed under the source's explicit model assumptions. It does not certify the physical assumptions or novelty.

## 2. Frozen rigid-motion conventions (F0)

Let a body-to-world pose be
[
T=\begin{pmatrix}R&p\\0&1\end{pmatrix}\in SE(3),
\qquad R\in SO(3).
]
For a vector a, \hat a is the skew matrix satisfying \hat a b=a×b.

The spatial twist is defined by
[
\dot T T^{-1}
=\begin{pmatrix}\widehat{\omega_s}&v_s\\0&0\end{pmatrix}.
]
Therefore
[
\dot R=\widehat{\omega_s}R,
\qquad
\dot p=\omega_s\times p+v_s.
]
For a body-fixed point b, x=Rb+p and
[
\dot x=\omega_s\times x+v_s.
]
This is the identity used to impose spatial no-slip (v_s+\omega_s\times x=0).

The body twist is defined by (T^{-1}\dot T). Direct block multiplication gives
[
\omega_b=R^T\omega_s,\qquad v_b=R^Tv_s,
]
and
[
\dot R=R\widehat{\omega_b},\qquad
\dot p=Rv_b.
]
These are not interchangeable component conventions: a formula written in body coordinates must use body components and the right multiplication convention.

For a scalar-first unit quaternion q mapping body vectors to world vectors:
[
\dot q=\tfrac12q\otimes(0,\omega_b)
       =\tfrac12(0,\omega_s)\otimes q.
]
The first equality uses body angular velocity; the second uses spatial angular velocity. A source equation must state which angular velocity it uses.

For the Pauli convention (sigma=(\sigma_1,\sigma_2,\sigma_3)), the standard lift generator associated with spatial angular velocity is
[
\Omega_s=-\tfrac i2\omega_s\cdot\sigma.
]
If (dot U=\Omega_sU), then (U) is the left/spatial propagator in the matching representation convention. This is standard SU(2) representation theory, not a new SABNAM algebra.

### F0 acceptance boundary

The convention is internally consistent provided every implementation and derivation identifies:
- whether angular velocity is spatial or body-fixed;
- whether a twist is represented by (dot TT^{-1}) or (T^{-1}dot T);
- whether a quaternion derivative multiplies on the left or right;
- the direction of the quaternion/SU(2) map;
- the sign convention for (widehat a b=a×b).

A repository-wide occurrence audit is still required before F0 can be closed. This document freezes the reference convention; it does not claim every historical file follows it.

## 3. Independent inertia calculation for two thin laminae

Each disk has mass (M/2). For a uniform thin disk of radius R, its centroidal moments are (mR^2/4) about either in-plane diameter and (mR^2/2) about its normal.

The first disk lies in the (e_1e_2)-plane and the second in the (e_2e_3)-plane. Summing their centroidal tensors gives
[
I_{G,centroidal}
=MR^2\,\operatorname{diag}(3/8,1/4,3/8).
]
Their centres are displaced from the assembly centre by (pm(R/2)e_2). For each disk, the parallel-axis contribution is
[
\frac M2\left(\frac{R^2}{4}I
-\frac{R^2}{4}e_2e_2^T\right).
]
Summing both contributions gives
[
I_{shift}=MR^2\,\operatorname{diag}(1/4,0,1/4).
]
Thus
[
\boxed{I_b=MR^2\,\operatorname{diag}(5/8,1/4,5/8).}
]
This confirms the source tensor for the declared two-lamina assembly. It says nothing about the inertia tensor of a homogeneous solid convex hull.

## 4. Independent symbolic check of generalized inertia

The source defines (c=\cos\theta) and
[
A(\theta)=MR^2\,a(c),\qquad
a(c)=\frac{(2+2c-c^2)(5c^2+12c+12)}
{32(1+c)^2(1+2c)}.
]
Differentiating the rational function with respect to c and applying (dc/d\theta=-\sin\theta) gives
[
\boxed{
A'(\theta)=MR^2\,
\frac{\sin\theta(5c^5+20c^4+37c^3+77c^2+74c+24)}
{16(1+c)^3(1+2c)^2}.
}
]
This is exactly the source expression. At (c=1),
[
\boxed{A(0)=\frac{29}{128}MR^2.}
]

On the declared open interval (-2\pi/3<\theta<2\pi/3), one has (-1/2<c\le1). The denominator is positive. The factor (5c^2+12c+12) is positive for every real c because its discriminant is negative and its leading coefficient is positive. The factor (2+2c-c^2) is positive throughout ([-1/2,1]), since its roots are (1\pm\sqrt3). Hence (A(\theta)>0) on the declared open branch.

The divergence as (c\downarrow-1/2) is a coordinate-boundary issue already identified in the source. This check does not provide a continuation law through the endpoint.

## 5. Independent potential and Euler–Lagrange check

The corrected normalized centre-of-mass height in the source is
[
h_G(\theta)=\frac{R(2+\cos\theta)}{4\cos(\theta/2)}.
]
With (V=Mgh_G), direct differentiation gives
[
V'(\theta)=-
\frac{MgR\cos\theta\sin(\theta/2)}
{4(1+\cos\theta)}.
]
This confirms the corrected source expression. It also confirms that the earlier unnormalized support-plane offset must remain withdrawn.

For
[
L(\theta,\dot\theta)=\tfrac12A(\theta)\dot\theta^2-V(\theta),
]
the Euler–Lagrange expression is
[
\frac d{dt}\frac{\partial L}{\partial\dot\theta}
-\frac{\partial L}{\partial\theta}
=A\ddot\theta+\tfrac12A'\dot\theta^2+V'.
]
Substituting the verified (V') gives precisely the equation in the source:
[
A\ddot\theta+\tfrac12A'\dot\theta^2
-\frac{MgR\cos\theta\sin(\theta/2)}
{4(1+\cos\theta)}=0.
]
Because L has no explicit time dependence, the associated energy
[
E=\tfrac12A(\theta)\dot\theta^2+V(\theta)
]
is conserved along every smooth solution within this ideal one-coordinate model.

## 6. Explicit exclusions

This audit does not establish:
1. that a manufactured oloid has the two-lamina mass distribution;
2. that the thin-lamina model and homogeneous-solid model can share an inertia tensor (they cannot be conflated);
3. feasibility of the required contact forces for a specified friction coefficient;
4. validity at or beyond the singular coordinate endpoints;
5. reproduction of any external published trajectory;
6. physical specimen validation;
7. novelty of the reduced Lagrangian or its ingredients.

## 7. Remaining F4 obligations

The following work remains open:
- independently derive the homogeneous-solid inertia from its volume integrals and compare with the cited primary source;
- independently derive the general diagonal-inertia reduced (A(\theta)) expression;
- verify the endpoint asymptotic coefficient;
- audit reconstruction of angular acceleration, centre acceleration and reaction wrench;
- verify the one-dimensional self-stress parameterization and minimax friction calculation;
- inspect endpoint regularized coordinate transformations and signed continuation;
- compare the reduced equations against primary literature under exactly matched mass and initial conditions.

## 8. Next gate

Proceed to F1/F2 source-occurrence extraction and then F3 switching geometry. The present convention and thin-lamina checks are prerequisites, not substitutes for the full formula inventory.
