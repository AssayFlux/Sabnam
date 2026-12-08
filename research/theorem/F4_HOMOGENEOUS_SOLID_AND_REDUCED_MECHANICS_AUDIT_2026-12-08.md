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

## 5. Reaction reconstruction — analytical derivation closed; implementation validation remains

The source computes a required body-frame force and torque from the reduced trajectory, then solves the two-contact wrench equations with a one-dimensional self-stress parameter. The virtual-power derivation in §7.2 proves the exact compatibility scalar vanishes for an exact solution of the reduced Euler–Lagrange equation. The compatibility scalar is
\[
\chi=d\cdot(r_b\times F-\tau).
\]
An exact two-contact force split exists only when \(\chi=0\). The code reports this residual; its baseline split exactly satisfies the moment equation only in the compatible case. The normal-force positivity branch is checked before calculating a finite Coulomb demand.

For a compatible split, the remaining self-stress changes the two tangential forces by opposite components parallel to the segment. The code minimizes the maximum of the two Coulomb ratios over the interval between zero and the second contact's segment-parallel tangential component. The objective is the maximum of two convex norm functions; outside that interval both relevant magnitudes are no smaller than at the nearest interval endpoint. Ternary search is therefore a plausible numerical minimizer for the convex one-dimensional objective, but the fixed 96-iteration floating-point result is not an exact optimizer certificate.

**Remaining:** dense/adversarially test every contact-kinematic derivative, compatibility residual and endpoint regime; quantify floating-point minimax error and specify a rejection tolerance. Do not treat the returned force split as an exact reaction solution when the compatibility residual is nonzero.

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
| Endpoint metric limit | Re-derived; full pose integration and extended-frame continuation remain open |
| Experimental validity and material friction feasibility | Not established |

No formula in this audit establishes that a manufactured oloid has either assumed mass distribution. No friction feasibility claim follows without a measured material coefficient. The thin-lamina and homogeneous-solid models remain separate throughout.


## 7. Two-contact reaction reconstruction and endpoint-regularized metric

### 7.1 Contact kinematics

For the body-frame contacts,
\[
r_a=R(\sin\theta,-(1/2+\cos\theta),0),
\]
\[
r_b=R\left(0,\frac12-\frac{\cos\theta}{1+\cos\theta},
-\frac{\sqrt{1+2\cos\theta}}{1+\cos\theta}\right),
\qquad d=r_b-r_a.
\]
The exact identities are
\[
\|d\|=\sqrt3R,\qquad d\cdot n=0,
\]
where
\[
n=\frac{(-\sin\theta,\cos\theta,\sqrt{1+2\cos\theta})}
{2\cos(\theta/2)}
\]
is the unit body support normal on \(-2\pi/3<\theta<2\pi/3\).

Write \(\widehat d=d/(\sqrt3R)\) and \(q=\sqrt{1+2\cos\theta}\). Differentiating the support normal gives the exact kinematic relation
\[
\boxed{
\frac{\sqrt3}{2q}\widehat d\times n=-n'(\theta).
}
\]
Thus the body angular velocity required by the two-contact rolling branch is
\[
\omega_b=\kappa\dot\theta\widehat d,
\qquad \kappa=\frac{\sqrt3}{2q}.
\]
The no-slip condition at A gives \(v_C^b=-\omega_b\times r_a\); since \(\omega_b\parallel d\), the B contact velocity is also zero. The derivative of the body-frame COM velocity is not just its componentwise derivative: the inertial acceleration expressed in body coordinates includes the transport term \(\omega_b\times v_C^b\). This is the origin of the final cross-product term in the implementation's `a_com` formula.

The angular acceleration is
\[
\alpha_b=\frac{d}{dt}\omega_b
=\dot\theta^2\frac{d}{d\theta}(\kappa\widehat d)
+\ddot\theta\kappa\widehat d.
\]
The derivative \(\widehat d'\) and \(\kappa'=\sqrt3\sin\theta/(2q^3)\) in the source agree with direct differentiation.

### 7.2 Required wrench and exact compatibility

For the chosen reduced trajectory, Newton–Euler requires
\[
F=m(a_C^b+g n),\qquad
\tau=I_b\alpha_b+\omega_b\times(I_b\omega_b).
\]
The gravity sign is positive in this expression because the body-frame gravity vector is \(-gn\). These are the total contact force and torque about the centre of mass.

The two stationary contact points imply that the total contact wrench does zero instantaneous power on the admissible rolling twist:
\[
F\cdot v_C^b+\tau\cdot\omega_b=0.
\]
Using \(v_C^b=-\omega_b\times r_a\) and \(\omega_b\parallel d\), this becomes
\[
d\cdot(\tau-r_a\times F)=0.
\]
Since \(d=r_b-r_a\) and \(d\cdot(d\times F)=0\), it is equivalent to the code's compatibility condition
\[
\boxed{\chi=d\cdot(r_b\times F-\tau)=0.}
\]
The reduced Euler–Lagrange equation is the scalar virtual-work equation that enforces this condition for the exact reduced trajectory. This is a structural proof for the ideal one-degree-of-freedom model, not a numerical tolerance statement.

### 7.3 Two-contact force split

Put
\[
b=r_b\times F-\tau.
\]
Force and torque balance require
\[
F_a+F_b=F,\qquad
r_a\times F_a+r_b\times F_b=\tau,
\]
equivalently
\[
d\times F_a=b.
\]
When \(d\cdot b=0\), the complete solution is
\[
F_{a,0}=-\frac{d\times b}{\|d\|^2},\qquad
F_a=F_{a,0}+\lambda\widehat d,\qquad
F_b=F-F_a.
\]
The free scalar \(\lambda\) is the one-dimensional internal self-stress. If the compatibility residual is nonzero, the displayed particular solution only solves the projection of the moment equation perpendicular to \(d\); it does not close the full wrench. The implementation returns \(\chi\) as a diagnostic but still returns the projected split. Therefore consumers must require a sufficiently small compatibility residual before interpreting the reported forces as a valid reaction solution.

### 7.4 Coulomb minimax and numerical solver

Let \(N_a=F_{a,0}\cdot n\), \(N_b=F_{b,0}\cdot n\), and let \(t_a,t_b\) be their tangential components. If either normal is nonpositive, no compressive two-contact solution exists and the code returns infinite friction demand.

For a compatible split, \(t_a\cdot\widehat d=0\) and
\[
t_a(\lambda)=t_a+\lambda\widehat d,\qquad
t_b(\lambda)=t_b-\lambda\widehat d.
\]
With \(p=t_b\cdot\widehat d\),
\[
\|t_a(\lambda)\|^2=\|t_a\|^2+\lambda^2,
\]
\[
\|t_b(\lambda)\|^2
=\|t_b-p\widehat d\|^2+(p-\lambda)^2.
\]
The objective
\[
f(\lambda)=\max\left(
\frac{\|t_a(\lambda)\|}{N_a},
\frac{\|t_b(\lambda)\|}{N_b}
\right)
\]
is convex. Outside the interval with endpoints 0 and \(p\), both component magnitudes are no smaller than at the nearest interval endpoint. A global minimizer therefore lies in \([\min(0,p),\max(0,p)]\), the interval used by the implementation. Ternary search is valid for this one-dimensional convex/unimodal objective; after 96 iterations its ideal interval width is at most \((2/3)^{96}|p|\). Floating-point rounding and ill-conditioning are not covered by that exact contraction factor.

**Disposition:** the contact kinematics, required wrench, compatibility identity, force-split family and convex minimax interval are algebraically justified for the ideal two-contact reduced branch. The implementation is a floating-point minimizer and diagnostic; it does not enforce a compatibility tolerance before returning projected forces. Earlier frozen-source tests checked wrench closure at one interior state for each mass model. The theorem branch subsequently added a 42-state reduced-domain force/moment closure grid for both mass models and a separate near-endpoint compatibility/force-closure stress test (both signs, four endpoint distances and three bounded-angular-rate scalings); CI runs 48026123987 and 48029622515 passed Python 3.10–3.13. These tests improve coverage but do not constitute a dense full-domain proof or a binary64 minimax error certificate.

### 7.5 Endpoint-regularized metric

The extended coordinate is defined by
\[
\sin(\theta/2)=a_0\sin\chi,\qquad a_0=\sqrt3/2.
\]
Then
\[
1+2\cos\theta=3\cos^2\chi,
\qquad
\theta'(\chi)=
\frac{2a_0\cos\chi}{\sqrt{1-a_0^2\sin^2\chi}}.
\]
For either diagonal-inertia mass model, the reduced coefficient has endpoint asymptotic
\[
A(\theta)(1+2\cos\theta)
\longrightarrow
MR^2\frac{3(4j_\perp+12j_\parallel+9)}{64}.
\]
Since \(\sqrt{1-a_0^2}=1/2\) at \(\cos\chi=0\), the product
\[
s'(\chi)=\sqrt{A(\theta)}\,|\theta'(\chi)|
\]
has the finite endpoint value
\[
\boxed{
s'(\chi_*)=
\frac{\sqrt M R}{4}
\sqrt{3(4j_\perp+12j_\parallel+9)}.
}
\]
This is the analytic limit implemented at \(\chi=(2k+1)\pi/2\). The regularized first-order system
\[
\dot\chi=\frac{v}{s'(\chi)},\qquad
\dot v=-\frac{V'(\theta)\theta'(\chi)}{s'(\chi)}
\]
is the standard energy-coordinate form with \(v=ds/dt\). It regularizes the reduced one-coordinate chart; it does not introduce a contact-mode switch or prove a new hybrid continuation theorem.

## 8. Updated F4 disposition

| Claim | Status |
|---|---|
| Thin-lamina and homogeneous-solid inertia models | Separately checked |
| Reduced inertia and analytic derivative | Symbolically checked |
| Two-contact kinematic twist and body acceleration | Re-derived |
| Required Newton–Euler wrench and virtual-power compatibility | Re-derived for exact reduced E-L motion |
| General two-contact force split | Exact when compatibility holds |
| Coulomb minimax interval | Convexity and interval restriction proved |
| 96-step floating ternary minimizer | Numerically plausible; no rigorous floating-point error certificate |
| Endpoint-regularized metric and finite limit | Re-derived |
| Reaction solver across full parameter domain and near endpoints | Still requires independent dense/adversarial tests |


## 9. Endpoint-focused reaction regression update (2026-12-08)

The theorem branch added a deterministic near-endpoint stress test for both mass models. It samples both signs of (	heta), four geometrically spaced distances (10^{-2},3\times10^{-3},10^{-3},3\times10^{-4}) from the excluded endpoints (pm2\pi/3), and three rates scaled as (\dot\theta=\alpha\sqrt{1+2\cos\theta}) with (alpha\in\{-0.2,0,0.2}). This scaling keeps the contact angular-rate magnitude bounded while the reduced (	heta)-chart degenerates.

The test checks finite reaction vectors, force closure, and the scale-normalized virtual-power compatibility residual. It passed the configured Python 3.10–3.13 CI matrix in run `48029622515` at commit `d182868501b1f16ad75b5f9323bc13ea2cca95e6`.

This closes one endpoint-focused numerical regression gap; it does not certify the full binary64 minimax optimizer error, every admissible rate scaling, or the reaction solver at the exact excluded endpoints. The exact endpoint remains outside the (	heta)-chart and must be treated in the signed (chi)-chart.


## 10. Regression evidence reconciliation

The original §7.4 statement about a single interior-state test describes the frozen-source baseline only and is superseded for the theorem branch by:

- a 42-state reduced-domain force/moment closure grid for both thin-lamina and homogeneous-solid mass models (commit a8e046d2320e5d728eb02b06e9492e965d8f3213; CI run 48026123987);
- near-endpoint compatibility and force-closure stress cases for both mass models, both endpoint signs, four chart distances and three bounded-angular-rate scalings (commit d182868501b1f16ad75b5f9323bc13ea2cca95e6; CI run 48029622515).

Both runs passed Python 3.10–3.13. The solver's compatibility policy still requires consumers to gate reaction interpretation on the reported residual. The minimax ternary search has an ideal interval contraction bound, but a floating-point objective/argmin error certificate, endpoint-uniform analysis and complete parameter-domain validation remain open.


### 7.4.1 Explicit ideal-arithmetic ternary-search objective bound

The objective has a per-instance Lipschitz constant
[
L=max(N_a^{-1},N_b^{-1}),
]
because (lambdamapsto|t_a+lambdawidehat d|) and
(lambdamapsto|t_b-lambdawidehat d|) are 1-Lipschitz when
(|widehat d|=1), and the maximum of two (L)-Lipschitz functions is
(L)-Lipschitz. If (lambda_*) is a minimizer in the retained interval,
96 exact-real ternary iterations leave width at most
[
W_{96}=|p|(2/3)^{96}.
]
The returned midpoint is at most (W_{96}/2) from (lambda_*), so the
ideal-arithmetic objective gap is bounded by
[
0le f(\widehat\lambda)-f(\lambda_*)
le \frac12\max(N_a^{-1},N_b^{-1})|p|(2/3)^{96}.
]
Since ((2/3)^{96}\approx1.245200053456032\times10^{-17}), this is a
useful per-instance mathematical contraction bound. It is not a binary64
forward-error certificate: rounded interval updates and rounded objective
comparisons can perturb the retained interval. There is no uniform bound as
either normal force approaches zero, because (L) then diverges. A rigorous
floating-point certificate would require interval arithmetic or a separate
backward-error analysis and an explicit positive lower bound on both normal
forces.



## 8. DYN-005 — affine endpoint normal loads and unilateral speed interval

For fixed extended-chart coordinate \(\chi\), radius, mass model and positive metric \(g_m(\chi)\), let \(u=ds/dt\) be signed arc speed and \(G\ge0\) the gravitational acceleration. The reduced equations are
\[
\dot\chi=\frac{u}{g_m(\chi)},\qquad
\dot u=-\frac{V_\theta(\theta(\chi))\theta_\chi}{g_m(\chi)}.
\]
The potential is linear in \(G\), so \(\dot u\) is linear in \(G\), while
\[
\ddot\chi=\frac{\dot u}{g_m}
-\frac{u^2g_m'(\chi)}{g_m^3}
\]
is a sum of a term linear in \(G\) and a term linear in \(u^2\). The body angular velocity is linear in \(u\), and angular/translational accelerations and the required Newton–Euler wrench are consequently affine in \(G\) and \(u^2\). The normal component of the two-contact self-stress is zero because the segment direction is tangent to the support plane. Hence each endpoint normal load has the form
\[
\boxed{N_i(\chi,u,G)=G A_i(\chi)+u^2B_i(\chi),\qquad i\in\{A,B\}.}
\]
The coefficients are obtained without fitting by evaluating the reaction equations at \((G,u)=(1,0)\) and \((0,1)\), respectively.

Put \(s=u^2\ge0\). Unilateral normal feasibility is the intersection of the two scalar half-lines
\[
G A_i+B_i s\ge0.
\]
For \(B_i>0\), this gives a lower bound \(s\ge-GA_i/B_i\); for \(B_i<0\), it gives an upper bound \(s\le GA_i/(-B_i)\) and requires a nonnegative right-hand side; for \(B_i=0\), it requires \(GA_i\ge0\). Intersecting these inequalities with \(s\ge0\) gives an interval (possibly empty or unbounded) for \(|u|=\sqrt{s}\). This is an exact algebraic reduction for the stated reduced two-contact branch. The active floating-point helper applies explicit tolerances to near-zero coefficients and negative loads; it is therefore a numerical feasibility diagnostic, not a uniform exact-arithmetic certificate near degenerate coefficients.

Implementation: `src/sabnam/dynamics.py`, `oloid_extended_unilateral_speed_interval`, lines 1303–1361, blob `e82fcbfe1606303b7f924581acc741cadec6dc05`. Tests: `tests/test_oloid_extended_contact_branch.py`, lines 264–312, blob `4135ddc04b8f25f08cdbb582936f2c3cb9bf689b`; both mass models are checked against direct reaction evaluations and a finite contact-loss threshold.

**Scope:** this is normal-load feasibility only. It does not certify Coulomb friction feasibility, contact persistence under perturbations, impacts, or experimental material behavior.


## 11. Adverse rotated-SPD numerical result preserved

The frozen `NUMERICAL_ASSESSMENT_REPORT.md` records a 4.6313% relative error for a rotated SPD inertia family at condition number \(10^8\). This is an adverse observation and is not erased by the later positive closure-grid tests.

The available report blob contains only a section-9 reconciliation note; the original matrices, error metric definition, solver configuration and raw benchmark artifact are missing. The cited historical benchmark commit contains a manifest and analytical benchmark note but not the underlying rotated-SPD result. The observation is therefore preserved as unreproduced, not accepted as a verified measurement and not treated as solved.

See `FROZEN_SOURCE_UNDELIMITED_MATH_REVIEW_2026-12-08.md`, §5. Closure requires recovering the original artifact or rebuilding the rotated-SPD family, defining the error metric, and rerunning against independent high-precision references over a condition-number sweep.
