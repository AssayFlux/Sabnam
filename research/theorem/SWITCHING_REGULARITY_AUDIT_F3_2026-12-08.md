# F3 point/segment switching and regularity audit

**Controlled branch:** Publication/Novel-Theorem/v0.1.2  
**Audit date:** 2026-12-08  
**Frozen source:** Cryptographic Capabilities v0.1.1 at 482483f56dfe1ac756e8b1e6987c8b63e32e7830  
**Status:** exact first-order junction obstruction and second-order local grazing freedom re-derived; global continuation and multi-switch classification remain open

## 1. Discriminator and tie geometry

Let
\[
\Delta(q)=m_1(q)-m_2(q)=B-A-y,\quad
A=\sqrt{x^2+y^2},\quad B=\sqrt{y^2+z^2},
\quad q=(x,y,z)\in S^2.
\]
On the tie set \(\Delta=0\), the segment direction is
\[
d=\left(\frac{x}{A},1+\frac yA-\frac yB,-\frac zB\right).
\]
Away from zero projected radii, the ambient gradient is
\[
\nabla\Delta=
\left(-\frac{x}{A},\frac yB-\frac yA-1,\frac zB\right).
\]
This is exactly \(-d\) on the tie set. Since \(d\cdot q=0\), the gradient is tangent to the sphere there and equals the intrinsic spherical gradient. Also \(\|d\|=\sqrt3\), so \(\|q\times d\|^2=3\).

For body angular velocity \(w=R^T\omega_s\),
\[
\dot q=-w\times q.
\]
Therefore, at a tie state,
\[
\dot\Delta
=\nabla\Delta\cdot\dot q
=(-d)\cdot(-w\times q)
=w\cdot(q\times d).
\]

## 2. Necessary first-order condition for a globally \(C^1\) point/segment junction

On a positive-duration segment interval, no-slip requires
\[
w=\kappa d
\]
for some scalar \(\kappa\). Thus
\[
\dot\Delta=\kappa d\cdot(q\times d)=0.
\]
If the pose path is globally \(C^1\), its angular velocity has a common limit from both sides of a junction. The common limit must satisfy the segment-side constraint, so the point-side limit must also have \(\dot\Delta=0\).

Consequently, a point-side approach with nonzero transversal \(\dot\Delta\) cannot be joined to a positive-duration segment interval by a globally \(C^1\) pose path. This is a necessary condition; it does not assert that every tangent point-side control has a global continuation.

A piecewise-\(C^1\) path with an allowed one-sided velocity corner is a different admissibility class. An isolated point-to-point switch may retain continuous pose and no pose reset while its one-sided translational derivatives differ. It must not be described as a globally \(C^1\) point/segment junction.

## 3. Second-order grazing departure

At a tie state, choose a point-side control with the segment-compatible initial value
\[
w(0)=\kappa d.
\]
Then \(\dot\Delta(0)=0\). For a \(C^2\) support-direction curve,
\[
\ddot\Delta
=\dot q^T(D^2\Delta)\dot q+\nabla\Delta\cdot\ddot q,
\qquad
\ddot q=-\dot w\times q-w\times(w\times q).
\]
At the tie, \(\nabla\Delta=-d\). The part of \(\ddot\Delta\) that depends linearly on \(\dot w\) is therefore
\[
(-d)\cdot(-\dot w\times q)
=d\cdot(\dot w\times q)
=\dot w\cdot(q\times d).
\]
All other terms at the fixed tie state and fixed \(w(0)\) are independent of the chosen \(\dot w\). If
\[
\dot w(0)=\lambda(q\times d)+\text{any fixed component},
\]
the variable contribution to \(\ddot\Delta(0)\) is
\[
\lambda\|q\times d\|^2=3\lambda.
\]
Because this coefficient is nonzero, choosing sufficiently large positive or negative \(\lambda\) makes the second derivative positive or negative. Thus either local quadratic departure side can be selected while \(w(t)\) remains continuous at the transition. The angular acceleration may jump or be prescribed differently; global \(C^2\) regularity is not asserted.

At \(t=0\), \(w(0)=\kappa d\) is parallel to the tie segment, so both active endpoint no-slip equations give the same translational derivative. For \(t>0\), once \(\Delta\) has a definite sign, the corresponding point generator is uniquely active and the point-contact translation law applies. This establishes local kinematic feasibility of a grazing switch under the prescribed-control model, not global reachability.

## 4. Pose transition and mode semantics

The pose transition map is the identity:
\[
(R^+,p^+)=(R^-,p^-).
\]
There is no orientation reset, translation reset, impulse law or hidden mode coordinate. The mode is recomputed from the sign of \(\Delta(R^Tn)\). A positive-duration segment interval must remain on \(\Delta=0\) and satisfy the segment tangent constraint at every time. A point interval is in the corresponding strict-sign region except at its boundary.

The local switching calculation does not imply that arbitrary tie states can be extended into segment-flow arcs. Such an arc must follow the one-dimensional integral curve of the segment vector field. Nor does local grazing feasibility prove global continuation through multiple switches.

## 5. Source and test mapping

| Object | Frozen source | Lines | Evidence |
|---|---|---:|---|
| Discriminator and tie gradient | HYBRID_POINT_SEGMENT_SWITCHING_AUDIT.md, blob 4bbbde0ee1381c2295ce7dda8b7d2cbcd92c19eb | 12–24 | Exact local identity |
| First derivative and C1 obstruction | same blob | 26–45 | Exact necessary condition |
| Second derivative and grazing freedom | same blob | 47–65 | Exact coefficient; local construction |
| Identity pose transition and mode semantics | same blob | 67–75 | Path definition |
| Multi-switch boundary | same blob | 77–86, 101–104 | Global classification explicitly open |
| Test of tie gradient / directional derivative / C1 obstruction / grazing sign | test_hybrid_segment_stratum.py, blob 19b7312113604c2e0fe8f7dd86bfc22eb45d2ec1 | 120–202 | Numerical regression checks |
| Global path definition and frame covariance | STAGE_2_GLOBAL_CONTACT_PATH_MODEL.md, blob 9da33cec152889c2219c0d036ae7c07c64f21108 | 72–121 | Prescribed-control model semantics |
| Global path regression | test_global_contact_path_model.py, blob 07263c6206564e4c6fd7d9921058060a9bbe342d | 29–147 | Rotation covariance, mode separation and residual checks |

The second-order regression computes a Taylor trial and checks opposite signs for opposite transverse control derivatives. It corroborates the coefficient; it is not the proof of the derivative formula. No test suite was executed during this audit.

## 6. Audit disposition

| Claim | Pass-1 status |
|---|---|
| \(\nabla_{S^2}\Delta=-d\) on the tie set | Re-derived exactly |
| \(\dot\Delta=w\cdot(q\times d)\) | Re-derived exactly |
| C1 point/segment junction requires \(\dot\Delta=0\) | Re-derived as a necessary condition |
| Transversal point-side approach cannot enter segment mode with common C1 twist | Re-derived |
| Either-sign local quadratic grazing departure | Re-derived from the nonzero coefficient \(3\lambda\) |
| Pose transition map is identity | Model definition; no reset |
| Local grazing continuation | Established only locally under prescribed control |
| Arbitrary multi-switch continuation/reachability | Open |
| Positive-duration segment-flow extension of baseline homotopy | Open |
| Global hybrid path classification | Open |

No force-driven switching law, impact/reset theorem, arbitrary mode reachability or complete hybrid path-space classification follows from this local audit.
