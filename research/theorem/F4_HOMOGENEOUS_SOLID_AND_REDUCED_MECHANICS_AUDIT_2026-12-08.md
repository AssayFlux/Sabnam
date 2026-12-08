# F4 homogeneous-solid inertia and reduced mechanics audit

**Controlled branch:** Publication/Novel-Theorem/v0.1.2  
**Audit date:** 2026-12-08  
**Frozen source:** Cryptographic Capabilities v0.1.1, commit 482483f56dfe1ac756e8b1e6987c8b63e32e7830  
**Primary inertia reference:** S. G. Huisman, *The moment of inertia tensor of an oloid*, arXiv:2603.15145v1 (2026), https://arxiv.org/abs/2603.15145  
**Review class:** internal algebraic/source audit; not external peer review  
**Status:** elliptic-integral constants, mass normalization, axis permutation and reduced-inertia derivative independently checked; full reaction reconstruction and endpoint analysis remain open

## 1. Keep the two mass models separate

The thin-lamina model is two zero-thickness uniform disks, each of mass \(M/2\). Its body-frame inertia is
\[
I_{\rm lamina}=MR^2\operatorname{diag}(5/8,1/4,5/8)
\]
in the repository's frame where the generating-circle planes are \(xy\) and \(yz\), and their centre-to-centre axis is \(e_2\). This is not the inertia tensor of a uniformly filled convex hull.

The homogeneous-solid model uses uniform volume density in the convex hull. Huisman's paper derives the unit-radius, unit-density principal moments (paper Eqs. 22–24):
\[
I_{\parallel}^{(\rho=1,r=1)}
=\frac{32}{45}E(3/4)-\frac{2}{45}K(3/4),
\]
\[
I_{\perp}^{(\rho=1,r=1)}
=\frac{71}{45}E(3/4)-\frac{19}{90}K(3/4),
\]
with
\[
V_{\rm unit}=\frac23K(3/4)+\frac43E(3/4).
\]
The first moment is about the axis common to the two generating-circle planes (the line joining their centres); the second is about either transverse principal axis.

The paper's centre-line axis is its \(x\)-axis. The repository's generating circles lie in \(xy\) and \(yz\), so their common axis is repository \(e_2\). The source-to-code mapping is therefore a coordinate permutation:
\[
I_{e_2}=I_{\parallel},\qquad I_{e_1}=I_{e_3}=I_{\perp}.
\]
This explains why the repository tensor is ordered
\[
I_{\rm solid}=MR^2\operatorname{diag}(j_\perp,j_\parallel,j_\perp),
\]
not in the order printed in the paper. The axis permutation is essential; comparing the diagonal entries without it would falsely suggest a swap.

For fixed total mass \(M\) and radius \(R\), density is \(M/(V_{\rm unit}R^3)\). Since inertia scales as density times \(R^5\), the dimensionless moments used by the code are
\[
j_\parallel=I_\parallel^{(\rho=1,r=1)}/V_{\rm unit},
\qquad
j_\perp=I_\perp^{(\rho=1,r=1)}/V_{\rm unit}.
\]
This is exactly the normalization implemented in `oloid_homogeneous_solid_inertia_tensor`.

## 2. Elliptic integral numerical implementation

The implementation evaluates complete elliptic integrals at parameter \(m=3/4\) by the arithmetic-geometric mean:
\[
a_0=1,\quad b_0=\sqrt{1-m},\quad c_0=\sqrt m,
\]
\[
a_{n+1}=\frac{a_n+b_n}{2},\quad
b_{n+1}=\sqrt{a_nb_n},\quad
c_{n+1}=\frac{a_n-b_n}{2}.
\]
It returns
\[
K(m)=\frac{\pi}{2a_\infty},\qquad
E(m)=K(m)\left(1-\frac12m-\sum_{n=0}^{\infty}2^n c_n^2\right).
\]
The code's coefficient list stores \(\sqrt m\) first, then the arithmetic-geometric differences; its weights \(2^{k-1}\) therefore implement the \(m/2\) term followed by \(c_0^2,2c_1^2,\ldots\). This indexing is consistent with the AGM identity.

Independent high-precision evaluation gives
\[
K(3/4)=2.1565156474996432354386749988\ldots,
\]
\[
E(3/4)=1.2110560275684595248035628995\ldots,
\]
\[
j_\parallel=0.2507356921766397\ldots,\qquad
j_\perp=0.4768392304415990\ldots.
\]
These agree with the archived test's numerical values. The raw unit-density moments are approximately \(0.7653502574931426\) and \(1.4555128734692003\); dividing by the unit volume gives the fixed-mass dimensionless moments above.

## 3. Reduced generalized inertia and derivative

The homogeneous-solid generalized inertia is coded as a rational function of \(c=\cos\theta\), the two dimensionless principal moments \(j_\perp,j_\parallel\), and \(MR^2\). The analytic derivative in the source was independently differentiated symbolically with respect to \(c\), using \(dc/d\theta=-\sin\theta\); the difference between the differentiated expression and the implemented polynomial formula simplifies identically to zero.

As a cross-model consistency check, substituting the thin-lamina principal moments
\[
j_\perp=5/8,\qquad j_\parallel=1/4
\]
into the general solid reduced-inertia rational expression reproduces exactly the separate thin-lamina formula
\[
A_{\rm lamina}(\theta)=MR^2
\frac{(2+2c-c^2)(5c^2+12c+12)}
{32(1+c)^2(1+2c)}.
\]
This checks the algebraic dependence on the two principal moments. It does not independently derive the original one-coordinate rolling kinematics.

The gravitational potential and derivative are common to the two mass models under the same normalized support-plane convention:
\[
V(\theta)=\frac{MgR(2+\cos\theta)}{4\cos(\theta/2)},\qquad
V'(\theta)=-\frac{MgR\cos\theta\sin(\theta/2)}
{4(1+\cos\theta)}.
\]
The one-coordinate Lagrange equation is
\[
A(\theta)\ddot\theta+\frac12A'(\theta)\dot\theta^2+V'(\theta)=0.
\]
This equation is conditional on the stated reduced kinematic branch and mass model; it is not a full unconstrained rigid-body equation.

## 4. Source and regression mapping

Frozen implementation: `src/sabnam/dynamics.py`, blob `e82fcbfe1606303b7f924581acc741cadec6dc05`. Relevant source families include the two-lamina tensor and reduced coefficient, the AGM and homogeneous-solid tensor, the solid reduced coefficient/derivative, and the reaction/pose reconstruction functions.

Frozen tests: `tests/test_oloid_reduced_dynamics.py`, blob `a3c825d9c50cacef1dd87398cac48de579a01ea4`. Inspected tests check:
- thin-lamina inertia and symmetry of the reduced coefficient;
- analytic derivative against finite differences;
- the Lagrange residual and potential derivative;
- solid inertia values against the elliptic constants;
- solid reduced derivative against finite differences;
- endpoint asymptotic coefficient;
- contact-plane, no-slip, energy and refinement behavior of reconstructed 3-D trajectories;
- reaction wrench closure and a grid comparison for the self-stress friction objective.

The tests are regression evidence, not derivations and were not executed in this audit pass.

## 5. Reaction reconstruction — not yet closed

The source computes a required body-frame force and torque from the reduced trajectory, then solves the two-contact wrench equations with a one-dimensional self-stress parameter. The compatibility scalar is
\[
\chi=d\cdot(r_b\times F-\tau).
\]
An exact two-contact force split exists only when \(\chi=0\). The code reports this residual; its baseline split exactly satisfies the moment equation only in the compatible case. The normal-force positivity branch is checked before calculating a finite Coulomb demand.

For a compatible split, the remaining self-stress changes the two tangential forces by opposite components parallel to the segment. The code minimizes the maximum of the two Coulomb ratios over the interval between zero and the second contact's segment-parallel tangential component. The objective is the maximum of two convex norm functions; outside that interval both relevant magnitudes are no smaller than at the nearest interval endpoint. Ternary search is therefore a plausible numerical minimizer for the convex one-dimensional objective, but the fixed 96-iteration floating-point result is not an exact optimizer certificate.

**Open:** independently derive every contact-kinematic derivative in the reaction function, prove exact wrench compatibility for the reduced trajectory, establish the minimax interval and uniqueness/flat-case behavior, and quantify numerical optimization error. Do not treat the returned force split as an exact reaction solution when the compatibility residual is nonzero.

## 6. Audit disposition

| Claim | Status |
|---|---|
| Primary-source homogeneous-solid elliptic moments | Matched to Huisman (2026), including coordinate-axis permutation |
| Unit-density to fixed-total-mass scaling | Re-derived |
| AGM evaluation of \(K,E\) at \(3/4\) | Independently numerically cross-checked |
| Homogeneous-solid tensor values | Matched to published values and regression test |
| Solid reduced-inertia derivative | Symbolically checked against implemented expression |
| Thin-lamina formula as a special case of general inertia expression | Exact algebraic identity |
| Shared normalized gravitational potential derivative | Re-derived |
| Reaction kinematics, wrench compatibility and minimax self-stress | Partial; not closed |
| Endpoint regularization and full pose dynamics | Regression inspected; independent derivation remains open |
| Experimental validity and material friction feasibility | Not established |

No formula in this audit establishes that a manufactured oloid has either assumed mass distribution. No friction feasibility claim follows without a measured material coefficient. The thin-lamina and homogeneous-solid models remain separate throughout.
