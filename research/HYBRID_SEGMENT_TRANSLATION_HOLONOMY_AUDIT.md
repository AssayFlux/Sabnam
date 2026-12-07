# Hybrid Segment-Contact Translational Holonomy: Exact Scaling and Phase Audit

**Branch:** \`Publication/Cryptographic-Capabilities/v0.1.1\`  
**Date:** 2026-12-07  
**Status:** exact structural results; translation vector closed-form evaluation remains open  
**Scope:** the existing ideal oloid segment-contact stratum; no new mechanics or coupling

## 1. Executive result

This audit advances the one-orbit translation problem without changing the SABNAM support geometry or no-slip equations.

Established:
1. The normalized orbit period has the exact complete-elliptic-integral form \(P=2\sqrt2\,K(-1/8)\).
2. A full-orbit translation is independent of the phase at which the same horizontal lift is declared to start. Changing the initial world yaw rotates the displacement vector by that yaw.
3. For an oloid whose geometric radius is \(r>0\), the one-cycle displacement scales linearly with \(r\).
4. Reversing traversal reverses the displacement; \(N\) repeated same-direction circuits give \(N\) times the one-cycle displacement because the SO(3) orientation returns after each circuit.
5. The one-cycle translation is already part of the full SE(3) endpoint. It is a genuine translational geometric phase, but not an additional independent coordinate beyond the complete pose.

Not established:
- a closed form for the two components of the translation vector or its magnitude;
- an elliptic-integral reduction of the weighted vector development integral;
- an additional path-history observable after the complete SE(3) endpoint is fixed;
- a cryptographic candidate or hardness assumption.

## 2. Exact orbit period

The quartic first integral is
\[
\left(\frac{dy}{d\tau}\right)^2=2-7y^2-4y^4,
\qquad \tau=\int\kappa\,dt,
\]
for unit radius and the normalized segment vector field. A full circuit traverses the four sign arcs, hence
\[
P=4\int_{-1/2}^{1/2}\frac{dy}{\sqrt{2-7y^2-4y^4}}.
\]
Set \(y=\tfrac12\sin\theta\). Then
\[
2-7y^2-4y^4
=\tfrac14\cos^2\theta\,(8+\sin^2\theta),
\quad
\frac{dy}{\sqrt{2-7y^2-4y^4}}
=\frac{d\theta}{\sqrt{8+\sin^2\theta}}.
\]
Therefore
\[
P=8\int_0^{\pi/2}\frac{d\theta}{\sqrt{8+\sin^2\theta}}
=\frac{8}{\sqrt8}K(-\tfrac18)
=\boxed{2\sqrt2\,K(-\tfrac18)},
\]
where \(K(m)=\int_0^{\pi/2}(1-m\sin^2\theta)^{-1/2}d\theta\) uses the parameter \(m\), not the modulus.
Numerically \(P=4.313031294999288\ldots\), matching the previous Simpson benchmark.

For radius \(r\), the segment vector and angular velocity scale by \(r\), so physical time period under the same scalar \(\kappa\) scales as \(P/(\kappa r)\) for positive constant \(\kappa\). The normalized geometric orbit itself is unchanged.

## 3. Starting-point and frame dependence

Let \(s\mapsto(q(s),R(s))\) be the horizontal lift around the tie curve, with \(R(s)^Tn=q(s)\), \(\dot R=R\widehat d\), and \(R(s+P)=R(s)\) in SO(3), as established by the equal-area holonomy result.

The translation one-form along the orbit is
\[
dp_\parallel=h(q(s))R(s)q'(s)\,ds.
\]
Its integral over one period is invariant under a phase shift \(s\mapsto s+s_0\), because the integrand is periodic and integration covers one complete period:
\[
\int_{s_0}^{s_0+P}h(q)R q'\,ds
=\int_0^P h(q)R q'\,ds.
\]
Thus the vector is independent of the chosen starting phase when the initial orientation is the corresponding point on the same horizontal lift. An independent choice of initial world yaw \(Z_\alpha\) left-multiplies the lift by \(Z_\alpha\), so the horizontal displacement rotates by \(Z_\alpha\). Its magnitude is yaw-invariant.

Numerical DOP853 cross-checks at several phase points and sign arcs gave the same displacement norm, approximately \(4.83679830464\) for unit radius, while components changed with the chosen initial yaw/frame. These are convergence-checked numerical observations, not the proof of phase invariance; the proof is the periodic-integrand argument above.

## 4. Radius scaling

Write the body geometry as \(b_i(r)=r b_i(1)\) and the segment vector as \(d(r)=r d(1)\). The support direction equation is
\[
\dot q=-\kappa r\,d(1)\times q.
\]
Introduce normalized orbit time \(s=\kappa r t\). The translation equation is quadratic in the body lengths:
\[
\frac{dp}{dt}=-\kappa R(d(r)\times b_1(r))
=-\kappa r^2R(d(1)\times b_1(1)).
\]
Dividing by \(ds/dt=\kappa r\) gives
\[
\frac{dp}{ds}=-rR(d(1)\times b_1(1)).
\]
The normalized \(q,R\) orbit is radius-independent; integrating over the same normalized period proves
\[
\boxed{\Delta p_\parallel(r)=r\,\Delta p_\parallel(1).}
\]
This is exact dimensional scaling for the stated geometrically similar oloid family, not an empirical fit.

## 5. Traversal direction and repeated circuits

The translation is a line integral of a one-form along the lifted closed orbit. Reversing the path orientation changes the sign of the integral:
\[
\Delta p_\parallel^{\rm reverse}=-\Delta p_\parallel.
\]
The SO(3) lift returns to its initial orientation after one circuit. Therefore identical same-direction circuits compose by ordinary translation addition:
\[
\Delta p_\parallel^{(N)}=N\Delta p_\parallel.
\]
For \(N\) reverse circuits the sign is negative. A mixed sequence depends only on the signed net circuit count within this one-dimensional orbit model. This is a highly structured and easily described endpoint relation.

## 6. What survives endpoint/gauge reduction?

The translation is nonzero in the numerical full-pose integration and is mathematically represented by the exact integral
\[
\Delta p_\parallel=\oint h(q)R(q)\,dq,
\qquad h(q)=-\tfrac12\sqrt{2+y^2}.
\]
It is therefore a genuine translational geometric phase. However, it is not an extra hidden state: it is exactly the horizontal translation component of the final SE(3) pose. Once the complete pose endpoint is fixed, this displacement supplies no independent path-history coordinate.

For the restricted repeated-orbit family, the endpoint contribution is determined by the signed number of circuits, the radius, and the chosen initial horizontal frame. That structure is not a candidate hardness basis. This conclusion is scoped to the single segment-stratum orbit and does not prove that every possible hybrid point/segment path family has no further observables.

The previous Stage 1 NO-GO for the finite point-contact encoding remains unchanged. The new hybrid geometry has still not passed a separate cryptographic opportunity review; Stage 2 remains blocked.

## 7. Reproducibility and open work

- Existing full-pose RK4 benchmark: \`benchmarks/hybrid_segment_orbit_holonomy.py\`.
- Existing spinor benchmark: \`benchmarks/hybrid_segment_spinor_holonomy.py\`.
- New regression coverage: \`tests/test_hybrid_segment_translation.py\`.

The next mathematical step is to reduce the two-component weighted development integral itself, not merely the orbit period, to standard elliptic integrals or prove that a simpler closed form is unavailable in the relevant function class. Until then, the displacement components and norm remain numerical constants for the unit-radius reference initialization.

No original SABNAM formula was replaced. No arbitrary coupling, secret, new state variable or security parameter was introduced.
