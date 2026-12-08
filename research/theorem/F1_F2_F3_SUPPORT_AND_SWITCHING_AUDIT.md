# F1–F3 support geometry, no-slip kinematics and switching

**Sources:** frozen v0.1.1 support reference and switching audit; exact blob SHAs are recorded in the source provenance and formula ledger  
**Status:** core identities re-derived under the declared ideal oloid model; global arc and continuation work remains open

## 1. Generating circles and support minima

For radius \(r>0\), let
\[
C_1=\{(x,y,0):x^2+(y+r/2)^2=r^2\},
\]
\[
C_2=\{(0,y,z):(y-r/2)^2+z^2=r^2\},\qquad
B_r=\operatorname{conv}(C_1\cup C_2).
\]
For a nonzero support covector \(q=(q_x,q_y,q_z)\), define
\[
\rho_1=\sqrt{q_x^2+q_y^2},\qquad
\rho_2=\sqrt{q_y^2+q_z^2}.
\]
Direct minimization over the two circles gives
\[
m_1(q)=-\frac r2q_y-r\rho_1,\qquad
m_2(q)=\frac r2q_y-r\rho_2,
\]
and linearity over a convex hull gives
\[
h^-_{B_r}(q)=\min(m_1(q),m_2(q)).
\]

When both projected radii are nonzero, the minimizers are
\[
b_1=\left(-r\frac{q_x}{\rho_1},-\frac r2-r\frac{q_y}{\rho_1},0\right),
\]
\[
b_2=\left(0,\frac r2-r\frac{q_y}{\rho_2},-r\frac{q_z}{\rho_2}\right).
\]
A strict inequality selects one point; equality selects the segment joining the two minimizers.

If \(\rho_1=0\), then \(q_x=q_y=0\) and \(q_z\ne0\), so \(m_2<m_1\). If \(\rho_2=0\), then \(q_y=q_z=0\) and \(q_x\ne0\), so \(m_1<m_2\). Thus no nonzero support direction exposes an entire generating circle as the active minimum face.

## 2. Tie identities and segment direction

For unit \(q=(x,y,z)\), set
\[
A=\sqrt{x^2+y^2},\qquad B=\sqrt{y^2+z^2}.
\]
The tie equation is \(B-A=y\). Since \(A^2+B^2=1+y^2\), it follows that
\[
AB=\frac12,\qquad A+B=\sqrt{2+y^2}.
\]
On the tie set, \(A,B>0\).

For unit radius, define
\[
d(q)=b_2-b_1=
\left(\frac{x}{A},1+\frac yA-\frac yB,-\frac zB\right).
\]
Using \(AB=1/2\),
\[
d(q)\cdot q=0,\qquad \|d(q)\|^2=3.
\]
For geometric radius \(r\), the segment vector is \(r\,d(q)\), with length \(\sqrt3\,r\). This is a classical geometric identity, not a novelty claim.

## 3. Tie-set gradient

Define the normalized discriminator
\[
\delta(q)=\frac{m_1(q)-m_2(q)}r=B-A-y.
\]
Differentiation on the tie set gives
\[
\nabla\delta=
\left(-\frac xA,\frac yB-\frac yA-1,\frac zB\right)=-d.
\]
Since \(d\cdot q=0\), this gradient is tangent to \(S^2\). Since \(\|d\|=\sqrt3\ne0\), zero is a regular value along the tie locus. For the unnormalized discriminator \(\Delta=r\delta\), the gradient is \(\nabla\Delta=-r\,d\).

This proves local regularity. Global connectedness and the four-arc joining structure require the separate sign-arc proof.

## 4. Pose kinematics and segment compatibility

For fixed world normal \(n\), \(q=R^Tn\), and body angular velocity \(w=R^T\omega_s\),
\[
\dot q=-w\times q.
\]
At two distinct world contact endpoints \(x_0,x_1\), no slip requires
\[
v_s+\omega_s\times x_0=0,\qquad
v_s+\omega_s\times x_1=0.
\]
Subtracting gives
\[
\omega_s\times(x_1-x_0)=0.
\]
Conversely, this relation together with the first endpoint equation makes the velocity vanish at every point of the segment by affine interpolation. Thus it is necessary and sufficient for instantaneous rigid-body no-slip along the full segment.

## 5. Discriminator derivative and junction condition

On the tie set,
\[
\dot\delta=\nabla\delta\cdot\dot q
=(-d)\cdot(-w\times q)=w\cdot(q\times d).
\]
Segment compatibility requires \(w=\kappa d\), hence \(\dot\delta=0\). Therefore a point-side approach with nonzero limiting transversal \(\dot\delta\) cannot enter a positive-duration segment interval with a common continuous twist.

A piecewise-\(C^1\) path allowing a one-sided velocity corner is a different admissibility class. The archived switching note gives a local second-order grazing mechanism by varying the transverse component of \(\dot w\), but this does not prove a global continuation theorem for every tie state and every control.

## 6. Status and open obligations

The support minima, exposed-face rule, zero-projection cases, tie identities, segment orthogonality/length, normalized discriminator gradient, first derivative and necessary \(C^1\) transversal-junction obstruction are derived under the stated model.

Still open:
- complete global four-sign-arc parameterization and joins;
- full source/code occurrence map across all three branches;
- frame covariance checks for every implementation;
- higher-order junction continuation theorem;
- global hybrid path-space topology and endpoint-preserving classification.

No all-path theorem follows from these local identities alone.


## 7. Implementation and regression correspondence

The active theorem-branch root source files are:
- `src/sabnam/geometry.py`, blob `b5fd757827f494c521c1ce2e2d096a85363df6ae`;
- `src/sabnam/rolling.py`, blob `9e40b11b9bf893c06634a98e5a24abbc1f21c2bc`.

Inspected regression files:
- `tests/test_oloid_geometry.py`, blob `15e05b8e037023ae40353703364d4843204b72ee`;
- `tests/test_rolling_constraints.py`, blob `85a10af6a3522969e06bb11fc8a7262093b8e975`.

The geometry implementation matches the support minima, minimizer points, whole-circle degeneracy flags, signed support gap, world contact generators, finite-contact no-slip translation solve, segment endpoint sufficiency and spatial pose derivative derived above. The rolling module uses the same contact-face classifier and checks the supplied angular velocity against the point/segment compatibility conditions.

Inspected tests cover positive support scaling, contact gap, support degeneracy, one-point and incompatible multi-point no-slip, invalid rotations, point/segment classification, segment length and rate parallelism, published contact separation and the analytic ground-contact trajectory relations.

**Scope of regression evidence:** these tests are present in the frozen Alpha suite and passed in its historical CI run. They were inspected, not executed again on the theorem branch. The tests do not prove global path continuation or classify every hybrid path.
