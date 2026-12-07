# Stage 2 — Global Contact and Admissible Path Model

**Controlled branch:** `Publication/Cryptographic-Capabilities/v0.1.1`  
**Repository:** `AssayFlux/Sabnam`  
**Date:** 2026-12-07  
**Status:** **PASSED** for the prescribed-control kinematic path model and software regression gate; not a force-driven hybrid dynamics theorem.

## 1. Scope and decision

Stage 2 is a global, mode-aware **kinematic path model** for the stated oloid convex hull rolling without slip on a fixed plane. It is not a general rigid Coulomb contact simulator. The compliant finite-site ODE and frictionless instantaneous impact map remain separate models.

The object specified below closes the contact state, support-mode classification, no-slip compatibility, point/segment transition semantics, path continuity, frame covariance and path invariants. Force selection, frictional stick/slip, impact dynamics, Zeno behaviour and physical reachability require additional laws and are not inferred from geometry.

No existing rolling or transport formula is replaced. The local point-contact connection remains a local chart expression of no-slip, not the global model.

## 2. Geometry and contact state

Let the radius-`r` oloid be \(B_r=\operatorname{conv}(C_1\cup C_2)\), where
\[
C_1=\{(x,y,0):x^2+(y+r/2)^2=r^2\},\quad
C_2=\{(0,y,z):(y-r/2)^2+z^2=r^2\}.
\]
A pose is \(T=(R,p)\in SE(3)\), \(R\in SO(3)\), and the fixed plane is \(n\cdot x=0\), \(\|n\|=1\). Put \(q=R^Tn\), \(\|q\|=1\), and
\[
\rho_1=(q_x^2+q_y^2)^{1/2},\quad
\rho_2=(q_y^2+q_z^2)^{1/2},
\]
\[
m_1(q)=-\frac r2q_y-r\rho_1,\qquad
m_2(q)=\frac r2q_y-r\rho_2.
\]
The support function and signed gap are
\[
h^-_{B_r}(q)=\min(m_1(q),m_2(q)),\qquad
g(T;n)=n\cdot p+h^-_{B_r}(R^Tn).
\]
The contact state space is
\[
\mathcal C_n=\{(R,p)\in SE(3):g(T;n)=0\}.
\]
Nonpenetrating states satisfy \(g\geq0\). This definition covers all orientations and does not depend on one Euler-angle chart.

Define \(\Delta(R;n)=m_1(R^Tn)-m_2(R^Tn)\). The mode is derived from the support function, not stored as an independent hidden state:
- \(\Delta<0\): the unique support point is on \(C_1\);
- \(\Delta>0\): the unique support point is on \(C_2\);
- \(\Delta=0\): both unique circle minimizers are active and their convex hull is the support segment.

For every unit \(q\), the active support face is a point or a segment. A vanishing projected radius can make one generating circle's minimum non-unique, but that circle is strictly inactive for this oloid and nonzero \(q\). On the segment stratum the endpoint separation is \(\sqrt3r\).

## 3. No-slip law and mode constraints

Use the spatial-twist convention:
\[
\dot R=\widehat{\omega_s}R,\qquad
\dot p=\omega_s\times p+v_s.
\]
For a body point \(b\), \(x=Rb+p\) and \(\dot x=\omega_s\times x+v_s\). No slip at a support point \(b_*\) gives
\[
v_s=-\omega_s\times(Rb_*+p),\qquad
\boxed{\dot p=-\omega_s\times Rb_*.}
\]
This is the same spatial no-slip relation used by the existing implementation and local connection derivation.

On a point-contact interval, any prescribed spatial angular velocity is instantaneously compatible; translation is fixed by the equation above.

On a segment interval, let \(b_0,b_1\) be the body endpoints and \(d=R(b_1-b_0)\ne0\). No slip at both endpoints is possible if and only if
\[
\boxed{\omega_s\times d=0.}
\]
Thus \(\omega_s\) is parallel to the segment. Translation is fixed by either endpoint, and the residual is affine along the segment, so endpoint compatibility implies no slip everywhere on it.

## 4. Hybrid path and transition semantics

An admissible path on a compact interval is a continuous pose \(T(t)=(R(t),p(t))\in\mathcal C_n\), piecewise \(C^1\), satisfying on every open mode interval:
1. \(R(t)\in SO(3)\) and \(g(T(t);n)=0\);
2. the mode is determined by the sign of \(\Delta(R(t);n)\);
3. \(\dot R=\widehat{\omega_s}R\) and the point- or segment-contact no-slip conditions in §3 hold;
4. \(\dot p\) is fixed by no slip;
5. the path terminates if contact or required regularity ceases; it is not continued by wrapping an angle or silently changing charts.

The transition set is the global tie set \(\Sigma_n=\{R\in SO(3):\Delta(R;n)=0\}\). At a point/segment transition, \(R\) and \(p\) are continuous and the same support function determines the face on both sides. There is **no pose reset**. For a \(C^1\) pose path, \(\omega_s\) is continuous and must satisfy \(\omega_s\times d=0\) at the tie state. A point-side limiting twist not parallel to the tie segment cannot continue as a \(C^1\), no-slip segment path; that path must terminate or be re-specified.

A segment interval must remain on the tie stratum, \(\Delta(R(t);n)=0\). Its angular velocity must therefore be tangent to the tie stratum as well as parallel to the instantaneous segment. This prevents a solver from enforcing the segment constraint at one instant and then drifting into a point mode while retaining a segment-mode label.

At an isolated transversal switch between the two point-support branches, the pose is continuous and no state/pose reset map is applied. Under the piecewise-C1 convention, the one-sided translational derivatives may differ because the active support point changes; this is a kinematic corner, not an impact law or an inserted finite-duration segment interval. No-slip is imposed on each open mode interval. If the path is required to be globally C1 through a point/segment transition, the common twist must instead be segment-compatible as stated above. Any physical impulse or velocity-reset law belongs to a separately specified impact model.

### 4.1 Exact local geometry of point/segment switching

On the tie set, with \(A=\sqrt{x^2+y^2}\), \(B=\sqrt{y^2+z^2}\), and body segment direction \(d=b_2-b_1\), the support discriminator obeys
\[
\nabla_q\Delta=-d,\qquad d\cdot q=0,\qquad \|d\|=\sqrt3.
\]
For body angular velocity \(w=R^T\omega_s\), \(\dot q=-w\times q\), hence
\[
\dot\Delta=w\cdot(q\times d).
\]
A segment-compatible twist \(w=\kappa d\) therefore has \(\dot\Delta=0\). A transversal point-side limit with nonzero \(\dot\Delta\) cannot be matched to segment mode by a globally \(C^1\) pose path. A continuous-velocity (grazing) switch is locally possible: the common twist is \(\kappa d\), and a transverse derivative of \(w\) along \(q\times d\) controls the sign of the second-order departure. A piecewise-\(C^1\) transversal switch can instead have a one-sided velocity jump, while the pose remains continuous.

The pose transition map remains the identity; the mode is recomputed from sign(Delta). The corrected pairwise homotopy proof for winding 1 and 3 uses isolated transversal point-to-point switches with the allowed one-sided translational-velocity corner; it does not assert a positive-duration segment-flow arc. This does not establish arbitrary switching reachability or force-driven reachability. See FULL_HYBRID_CONSTRAINED_HOMOTOPY_CLASSIFICATION.md. Full local derivation and regression coverage: [Hybrid point/segment switching audit](HYBRID_POINT_SEGMENT_SWITCHING_AUDIT.md), tests/test_hybrid_segment_stratum.py.

## 5. Existence, uniqueness and continuous dependence

This is a prescribed-control kinematic model, not an autonomous force-driven system.

- On a point-contact interval whose active support minimizer remains unique and away from the tie set, the support point is smooth in \(R\). For a prescribed continuous or integrable spatial angular control, \(\dot R=\widehat{\omega_s}R\) has a unique absolutely continuous solution; the no-slip equation then gives a unique \(p(t)\) from its initial value. On compact subdomains separated from the tie and inactive degeneracies, the right-hand side is locally Lipschitz in pose, giving the usual continuous-dependence result.
- On a segment interval, the control must satisfy both \(\omega_s\times d(R)=0\) and tangency to \(\Delta=0\). For any prescribed admissible control satisfying these constraints, the pose ODE and no-slip translation equation determine at most one path from an initial pose. Existence is conditional on the control remaining tangent to the tie stratum; arbitrary angular controls are not admissible.
- Across a transition, a \(C^1\) continuation exists only if the one-sided twist matches and segment compatibility in §4 holds. No general continuation theorem is claimed for arbitrary controls or mode sequences.

These are conditional ODE/kinematic statements. They do not establish existence or uniqueness for rigid Coulomb friction, distributed traction, simultaneous frictional impacts or force-driven oloid trajectories.

## 6. Frame covariance

For a fixed world rotation \(S\in SO(3)\), transform
\[
R'=SR,\quad p'=Sp,\quad n'=Sn,\quad \omega_s'=S\omega_s.
\]
Then \(q'=R'^Tn'=R^Tn=q\), so \(m_1,m_2,\Delta\), the contact mode and body-frame support generators are unchanged. World contact points and segment direction transform by \(S\). Since rotations preserve cross products,
\[
\dot p'=-\omega_s'\times R'b_*=S(-\omega_s\times Rb_*).
\]
Therefore support classification and the no-slip path law are covariant under simultaneous rotation of world frame and support plane. Chart boundaries do not change the global state space or authorize a mode reset.

## 7. Invariants and non-invariants

- The signed gap \(g\), discriminator \(\Delta\), support-face dimension and segment length are intrinsic to pose relative to the plane.
- Under simultaneous world rotation, \(g,\Delta\) are unchanged; contact points, twists and translation derivatives rotate covariantly.
- Segment length is \(\sqrt3r\) on the segment stratum.
- Contact-axis winding is defined only for a closed, continuous, nonzero segment-axis loop remaining in the support plane. It is invariant under orientation-preserving reparameterization and homotopies preserving closure and non-vanishing. It is undefined through point contact, where the segment axis ceases to exist.
- Local connection coefficients depend on chart and gauge. Curvature/holonomy claims must state their connection and domain; they do not follow from support geometry alone.

## 8. Verification contract

Software acceptance requires:
1. support classification agrees with the analytic \(m_1,m_2\) branch selection, including point and tie modes;
2. accepted point-contact twists have zero no-slip residual at the active support point;
3. accepted segment twists have zero residual at both endpoints (hence along the segment), while nonparallel twists are rejected;
4. the contact gap has zero first derivative under the no-slip translation law;
5. simultaneous world rotations preserve mode and transform contact points and twist derivatives covariantly;
6. a nonparallel limiting point-side twist is not accepted as a \(C^1\) segment continuation;
7. the local point-contact connection is not extrapolated across the tie set.

Existing tests cover support classification, point/segment constraints, incompatible segment twists, non-contact rejection, segment length and mode-specific mechanics. The new regression tests add frame covariance and support-mode boundary checks. Tests validate finite code paths only, not a theorem or cryptographic security.

## 9. Non-claims and exit rule

This model does not claim a force-driven rigid contact solver, Coulomb friction or unique sticking traction, global impact/reset law, non-Zeno theorem, arbitrary path reachability, arbitrary mode switching, a globally smooth connection, a geometry-selected SU(2) connection, or any cryptographic/post-quantum security.

**Stage 2 exit:** §§2–7 specify one mathematical object with explicit transition semantics. The implementation tests in §8 must pass on the exact branch commit. Independent review remains separate; any failing regression or contradicted condition keeps Stage 2 open.


## 10. Exact-commit verification record

Code/test commit: `453064dced0ba9d3a6d7d100525d6669e6a056f1`.

GitHub Actions run [47765320681](https://github.com/AssayFlux/Sabnam/actions/runs/47765320681) completed the full test suite and worked examples successfully on Python 3.10, 3.11, 3.12 and 3.13. The added Stage 2 tests passed in each matrix job. The same workflow subsequently completed successfully overall. Its designated Python 3.12 research campaign, manuscript SVG generation, distribution build and distribution validation also passed; these are additional evidence, not prerequisites for the Stage 2 exit gate.

**Stage 2 result:** PASS for the specified global prescribed-control kinematic path model and tested software implementation. This does not close Stage 1's independent symbolic equation audit, establish a force-driven rigid Coulomb hybrid solver, or establish any cryptographic security property.
