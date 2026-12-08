# F8 contact-axis topology and sampled winding audit

**Controlled branch:** Publication/Novel-Theorem/v0.1.2  
**Audit date:** 2026-12-08  
**Primary source:** A. S. Kuleshov, M. Hubbard, D. L. Peterson, G. Gede, “Motion of the oloid on the horizontal plane,” *Russian Journal of Nonlinear Dynamics* 7(4) (2011), 825–835, DOI: https://doi.org/10.20537/nd1104006  
**Frozen implementation:** Cryptographic Capabilities v0.1.1, commit 482483f56dfe1ac756e8b1e6987c8b63e32e7830  
**Review class:** independent algebraic reduction and source comparison; not external review  
**Status:** published Kuleshov path and the separate signed extended-chart cycle have zero winding under their stated hypotheses; generic sampled winding is only the polygonal-sample degree

## 1. Published contact trajectory and contact-axis vector

Kuleshov et al. give the two contact-point ground trajectories on pp. 832–834. The implementation in `src/sabnam/rolling.py` reproduces their \(x_A,y_A,x_B,y_B\) formulas. The body contact points and separation are also reproduced from their Eqs. (9) and the fixed separation \(AB=R\sqrt3\) (pp. 830–831).

Subtracting the two published trajectory formulas cancels the common logarithmic term. With
\[
u=\sin^2(\theta/2),\quad
c=\cos\theta=1-2u,\quad
0\le u\le\frac34,
\]
the contact-axis difference \(\Delta=(x_B-x_A,y_B-y_A)\) becomes
\[
\Delta_x=-\frac{2R\sqrt3}{9}
\frac{\sqrt{u(3-4u)}(3-2u)}{1-u},
\]
\[
\Delta_y=\frac{R\sqrt3}{9}
\frac{9-15u+8u^2}{1-u}.
\]
These are exactly the expressions implemented in `oloid_contact_axis_direction`, with the sign of \(\Delta_x\) tracking the sign of \(\sin(\theta/2)\). Since the published separation is \(\|\Delta\|=R\sqrt3\), the unit axis is \(a=\Delta/(R\sqrt3)\).

The second component is strictly positive because \(9-15u+8u^2>0\) and \(1-u>0\) on \([0,3/4]\). Thus the direction remains in the upper open semicircle.

## 2. Exact lower bound for the normalized second component

The ratio of squared horizontal to vertical components is
\[
\rho(u):=\frac{\Delta_x^2}{\Delta_y^2}
=\frac{4u(3-4u)(3-2u)^2}{(9-15u+8u^2)^2}.
\]
Differentiation gives
\[
\rho'(u)=
-\frac{324(u-1)(2u-3)(2u-1)}
{(8u^2-15u+9)^3}.
\]
On \(0\le u\le3/4\), the denominator is positive and \((u-1)(2u-3)>0\). Therefore \(\rho\) increases on \([0,1/2]\) and decreases on \([1/2,3/4]\). Its maximum is
\[
\rho(1/2)=\frac{32}{49}.
\]
Consequently
\[
a_y=\frac{1}{\sqrt{1+\rho(u)}}\ge
\frac{1}{\sqrt{1+32/49}}=\boxed{\frac79}.
\]
Equality occurs at \(u=1/2\), i.e. \(|\theta|=\pi/2\). This confirms the test's \(7/9\) value as a bound on the **normalized direction component**, not merely on the unnormalized separation component.

At both closed endpoints \(\theta=\pm2\pi/3\), \(u=3/4\), \(\Delta_x=0\) and \(a=(0,1,0)\). The full parameter path is closed and lies in the contractible arc \(a_y\ge7/9\). It is therefore null-homotopic in the support-plane unit circle, and its continuous winding number is exactly zero. This is a negative result for the proposed winding observable on this published contact branch.

## 3. Generic sampled winding routine: precise meaning

The function `contact_axis_winding_number`:
1. normalizes each nonzero input vector;
2. checks that every sample lies in the plane orthogonal to the supplied plane normal;
3. checks that the first and last normalized samples agree;
4. joins consecutive samples by the shorter oriented circular arc, rejecting an antipodal adjacent pair;
5. sums the principal signed angle increments and rounds the total divided by \(2\pi\) to an integer within a numeric tolerance.

For a closed list of non-antipodal unit samples, this computes the degree of the **polygonal circular interpolation determined by those samples**. It does not, by itself, recover the winding of an unknown continuous curve between samples. To identify the winding of an underlying physical trajectory, the caller must separately justify that the sampling is sufficiently fine (for example, by a derivative/curvature bound or a certified homotopy between the continuous path and the sample polygon).

The implementation's docstring says “three distinct samples plus closure,” but the code checks only the sample count, not pairwise distinctness. Repeated samples do not invalidate the polygonal degree; the wording should be understood as a minimum sample count, not a distinctness validation. This is a minor documentation mismatch, not a change to the degree calculation.

## 4. Source and regression mapping

- Frozen implementation: `src/sabnam/rolling.py`, blob `9e40b11b9bf893c06634a98e5a24abbc1f21c2bc`.
- Frozen tests: `tests/test_contact_topology.py`, blob `7fc6c6dbf9700991d2c990143a58089b85de624`.
- Primary source equations: Kuleshov et al. (2011), body contact geometry and fixed separation pp. 830–831; contact trajectories pp. 832–834.

Inspected tests cover positive/reverse/multiple winding for sample loops, a contractible loop, open and nonplanar rejection, antipodal sampling rejection, rotated support planes, positive second component, zero winding for the published full parameter cycle, radius independence, equality with normalized contact-trajectory differences, and the \(7/9\) equality case.

The tests were inspected, not executed in this audit pass. The algebraic derivative and bound above are the proof; the sampled tests are regression evidence.

## 5. Disposition and scope

| Claim | Status |
|---|---|
| Reproduction of Kuleshov contact point parameterization | Matched to cited primary source |
| Fixed segment length \(R\sqrt3\) | Published and code-consistent |
| Exact contact-axis component formulas | Re-derived from published trajectories |
| Bound \(a_y\ge7/9\) | Proved by exact derivative sign |
| Zero winding of the published one-parameter contact-axis path | Proved by containment in a contractible semicircle arc |
| Generic sample winding equals underlying continuous-curve winding | **Not automatic**; requires a sampling/homotopy certificate |
| Nonzero winding for arbitrary admissible hybrid paths | Not established |
| Physical reachability or a new global topological invariant | Not established |

The zero-winding result applies only to the published one-parameter two-contact trajectory family. It does not rule out other contact-axis paths in a larger prescribed-control hybrid path space, and it does not prove the global classification theorem.


## 6. Conditional continuous-path sampling certificate

A new helper, certified_contact_axis_winding_number, has been added to the active implementation. It accepts actual sample times and a caller-supplied global angular-speed bound ||a_dot|| <= L. It rejects any interval for which L*dt >= pi/2. Under the stated continuity, unit-vector, common-plane and genuine-bound hypotheses, the true subarc remains in the open hemisphere centred at its first sample; the shortest-geodesic polygon edge does too. Geodesic interpolation inside that hemisphere gives a homotopy, so the polygonal degree equals the continuous path degree.

Tests cover a unit circle with its exact speed bound, rejection of an insufficient sampling rate, and rejection of a non-increasing time grid. The helper verifies the numerical inequality only. It cannot prove that a caller's supplied derivative bound is true or that the samples correspond to the asserted physical path. A global physical-path winding claim therefore still requires an independently derived bound for the trajectory family under study.

**Disposition:** the generic sampled-winding limitation is now addressed conditionally by an explicit certificate API; the published Kuleshov path remains independently zero-winding by the exact 7/9 semicircle bound. No arbitrary hybrid-path winding claim is made.


## 7. TOP-002 — zero net turning of the full signed contact-axis cycle

This is a second, distinct zero-turning result, for the signed two-contact continuation chart; it is not the Kuleshov one-parameter trajectory proved in §§1–2.

Let \(\widehat d_b(\chi)\) be the unit body contact-segment axis, \(n_b(\chi)\) the unit body support normal, and \(R(\chi)\) any no-slip pose lift on the signed chart. The body angular velocity per unit \(\chi\) is parallel to the contact axis:
\[
R_\chi=R\widehat{K(\chi)\widehat d_b(\chi)}.
\]
For the world contact axis \(\widehat d_w=R\widehat d_b\),
\[
\widehat d_w'
=R\big(K\widehat d_b\times\widehat d_b+\widehat d_b'\big)
=R\widehat d_b'.
\]
Since \(R^T e_z=n_b\), its ground-plane angular turning density is
\[
\rho(\chi)
=e_z\cdot(\widehat d_w\times\widehat d_w')
=n_b\cdot(\widehat d_b\times\widehat d_b')
=\boxed{\frac{2(3\sin^2\chi-2)}{3\sin^2\chi-4}}
=2-\frac{4}{4-3\sin^2\chi}.
\]
The last expression has an elementary full-cycle integral:
\[
\int_0^{2\pi}\frac{d\chi}{4-3\sin^2\chi}
=\frac{2\pi}{\sqrt{4(4-3)}}=\pi,
\]
and therefore
\[
\boxed{\int_0^{2\pi}\rho(\chi)\,d\chi=4\pi-4\pi=0.}
\]
The world axis is a unit vector in the fixed horizontal plane, so \(\rho\) is the derivative of its azimuth. Its total azimuthal change over the \(2\pi\)-periodic signed chart is zero; the resulting closed contact-axis path has degree zero. This conclusion is independent of mass, gravity and time reparameterization, but depends on the specified signed two-contact kinematic lift.

The density formula was independently simplified from the explicit \(\widehat d_b(\chi)\) and \(n_b(\chi)\) expressions; symbolic reduction gives the displayed rational trigonometric expression identically. Implementation: \`src/sabnam/dynamics.py\`, \`oloid_extended_contact_axis_turning_density\`, lines 1278–1292, blob \`e82fcbfe1606303b7f924581acc741cadec6dc05\`. The active test numerically integrates the density over one full cycle: \`tests/test_oloid_extended_contact_branch.py\`, lines 249–262, blob \`4135ddc04b8f25f08cdbb582936f2c3cb9bf689b\`. The analytic integral above, not the trapezoidal test, proves the zero-turning result.

**Scope:** this does not prove zero winding for arbitrary prescribed-control hybrid contact paths, nor does it establish a global classification.
