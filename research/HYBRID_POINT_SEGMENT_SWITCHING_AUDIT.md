# Hybrid Point/Segment Switching: Exact Local Transition Audit

**Branch:** \`Publication/Cryptographic-Capabilities/v0.1.1\`  
**Date:** 2026-12-07  
**Status:** exact local switching geometry derived; global multi-switch endpoint classification remains open  
**Scope:** existing ideal oloid support geometry and prescribed-control no-slip model; no new force law or coupling

## 1. Main result

The support-mode transition set is not crossed arbitrarily by a \(C^1\) no-slip pose path. Its exact local geometry is controlled by the segment direction.

Let \(q=R^Tn=(x,y,z)\), \(A=\sqrt{x^2+y^2}\), \(B=\sqrt{y^2+z^2}\), and
\[
\Delta(q)=m_1(q)-m_2(q)=B-A-y.
\]
On the tie set \(\Delta=0\), the body-frame segment direction is
\[
d=\left(\frac{x}{A},1+\frac yA-\frac yB,-\frac zB\right).
\]
Direct differentiation gives the exact identity
\[
\boxed{\nabla_q\Delta=-d\quad\text{on }\Delta=0.}
\]
Since \(d\cdot q=0\), this is also the intrinsic gradient on the unit sphere, and \(\|d\|=\sqrt3\).

For body angular velocity \(w=R^T\omega_s\), the support direction obeys
\[
\dot q=-w\times q.
\]
Consequently the exact one-sided mode derivative at a tie state is
\[
\boxed{\dot\Delta=w\cdot(q\times d).}
\]

## 2. Necessary condition for a \(C^1\) switch

Segment no-slip requires \(w=\kappa d\). Hence
\[
\dot\Delta=\kappa d\cdot(q\times d)=0.
\]
A \(C^1\) pose path has a continuous angular velocity. Therefore, at a point/segment transition, its common limiting angular velocity must be segment-compatible and the support discriminator must have zero first derivative.

A transversal point-side approach with \(\dot\Delta\ne0\) cannot be matched to a segment-side no-slip path as a \(C^1\) pose path. It can only be represented in the stated piecewise-\(C^1\) model by allowing a one-sided velocity jump at the transition, with the pose itself continuous and no reset.

This is a necessary first-order condition, not a claim that every tangent point-side control admits a global continuation.

## 3. Smooth grazing transitions are possible locally

The zero first derivative does not mean that a \(C^1\) path must remain on the tie set forever. A point-side control can share the segment-compatible value \(w(0)=\kappa d\), then acquire a transverse derivative.

For a \(C^2\) support-direction curve,
\[
\ddot\Delta
=\dot q^T(D^2\Delta)\dot q
+\nabla\Delta\cdot\ddot q,
\qquad
\ddot q=-\dot w\times q-w\times(w\times q).
\]
At a tie state with \(w(0)=\kappa d\), the coefficient of the transverse control derivative is
\[
d\cdot(\dot w\times q)=\dot w\cdot(q\times d).
\]
Because \(q\times d\ne0\) and \(\|q\times d\|^2=3\), choosing the component of \(\dot w\) along \(q\times d\) changes \(\ddot\Delta\) with nonzero coefficient. Thus either sign of a local quadratic departure can be selected while keeping \(w\) continuous at the transition. The pose and angular velocity can remain continuous; acceleration need not.

For \(t>0\), once \(\Delta\) has a definite sign, the corresponding point generator is uniquely active and its point no-slip translation law applies. At \(t=0\), the common value \(w(0)=\kappa d\) is compatible with both segment endpoints, so the one-sided translation derivatives agree there. This establishes local kinematic feasibility of a grazing switch, subject to the prescribed-control model.

## 4. Pose transition map

The transition map on pose is the identity:
\[
(R^+,p^+)=(R^-,p^-).
\]
There is no contact reset, orientation reset, translation reset, or hidden mode coordinate. The mode is recomputed from \(\operatorname{sign}\Delta(R^Tn)\). At the tie itself both support generators are active and the segment no-slip constraint applies to any segment-side interval. The translational state remains continuous; its one-sided derivative is determined by the active point/segment no-slip equations.

A mode label must never be carried independently through the tie set. A segment interval must stay on \(\Delta=0\), with \(w\parallel d\); a point interval must lie on its corresponding strict-sign side except at its boundary.

## 5. Implications for multi-switch paths

A hybrid path can contain:
- transversal switches with a velocity corner (piecewise-\(C^1\), not globally \(C^1\));
- grazing switches with a continuous angular velocity and a second-order departure from the tie set;
- segment-stratum excursions, whose complete one-cycle pose effect is the already-derived pure translation plus the SU(2) central sign.

The switching geometry does not itself create a new endpoint coordinate. Any accumulated translation and rotation are already components of the final \(SE(3)\) pose. A spinor lift can additionally record the path's \(SU(2)\) sheet, but for the isolated segment orbit its sign is the public parity of the circuit count and disappears under adjoint matrix conjugation.

The next audit must compare distinct admissible switching schedules with identical complete pose endpoints and, separately, identical spinor lifts if the fundamental representation is considered. No claim of additional surviving path information is made here.

## 6. Regression coverage and limits

\`tests/test_hybrid_segment_stratum.py\` now checks:
- \(\nabla\Delta=-d\) on all four tie arcs;
- the exact directional derivative \(\dot\Delta=w\cdot(q\times d)\);
- zero first-order discriminator velocity for every segment-compatible twist;
- a transverse point-side twist has \(|\dot\Delta|=3\) for the normalized test direction and therefore cannot be \(C^1\)-matched to segment mode.

The second-order grazing argument is an analytic local controllability calculation; the the tests also include a second-order Taylor regression showing that opposite transverse angular-control derivatives produce opposite signs of the quadratic support-discriminator departure, with the predicted coefficient \(3\) per unit derivative along \(q\times d\). Global multi-switch integration remains future work.

This is a positive exact transition-geometry result, not a force-driven switching theorem, a unique physical trajectory law, a cryptographic candidate, or a security claim. Stage 1's existing finite point-contact NO-GO is unchanged; Stage 2 remains the prescribed-control kinematic model, not a general frictional dynamics solver.


## 7. Pairwise homotopy clarification

The local switching results above do not by themselves prove that a generic tie crossing can be replaced by a positive-duration segment-flow arc. Such an arc must lie on one integral curve of the segment vector field; arbitrary tie points need not satisfy that relation. The winding-1 versus winding-3 homotopy is instead proved in [FULL_HYBRID_CONSTRAINED_HOMOTOPY_CLASSIFICATION.md](FULL_HYBRID_CONSTRAINED_HOMOTOPY_CLASSIFICATION.md) using isolated transversal point-to-point switches permitted by the piecewise-C1 path definition. At each isolated switch, pose is continuous, the one-sided point no-slip laws hold on their open intervals, and the translational derivative may have a corner. No positive-duration segment interval is asserted. Global reachability or homotopy classification for paths with positive-duration segment intervals remains open.
