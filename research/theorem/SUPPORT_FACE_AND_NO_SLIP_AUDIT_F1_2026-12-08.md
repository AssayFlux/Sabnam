# F1 support-face classification and no-slip audit

**Controlled branch:** Publication/Novel-Theorem/v0.1.2  
**Audit date:** 2026-12-08  
**Frozen source:** Alpha / Mathematics Foundation / Cryptographic Capabilities share the same core geometry and rolling implementation blobs  
**Status:** exact support-face and instantaneous no-slip results re-derived for the stated convex-hull model; tolerance behavior and exhaustive occurrence scan remain implementation-audit items

## 1. Geometric model

For unit radius, let
\[
C_1=\{(x,y,0):x^2+(y+\tfrac12)^2=1\},\qquad
C_2=\{(0,y,z):(y-\tfrac12)^2+z^2=1\},
\]
and \(B=\operatorname{conv}(C_1\cup C_2)\). The body-to-world pose is \((R,p)\), with \(R\in SO(3)\), and the support-plane normal \(n\) is a unit world vector. Put \(q=R^Tn\), so \(\|q\|=1\).

For radius \(r>0\), define
\[
\rho_1=\sqrt{q_x^2+q_y^2},\qquad
\rho_2=\sqrt{q_y^2+q_z^2}.
\]

## 2. Support minima from first principles

The first circle has centre \(c_1=(0,-r/2,0)\) and lies in the \(xy\)-plane. The projection of \(q\) into that plane is \((q_x,q_y,0)\). If \(\rho_1>0\), the unique point minimizing the linear functional \(b\mapsto q\cdot b\) on the circle is
\[
b_1=\left(-\frac{rq_x}{\rho_1},-\frac r2-\frac{rq_y}{\rho_1},0\right),
\]
and its value is
\[
m_1=-\frac r2q_y-r\rho_1.
\]
If \(\rho_1=0\), then \(q_x=q_y=0\), the functional is constant on the entire first circle, and its value there is \(m_1=0\).

The second circle has centre \(c_2=(0,r/2,0)\) and lies in the \(yz\)-plane. If \(\rho_2>0\), its unique minimizer and minimum are
\[
b_2=\left(0,\frac r2-\frac{rq_y}{\rho_2},-\frac{rq_z}{\rho_2}\right),\qquad
m_2=\frac r2q_y-r\rho_2.
\]
If \(\rho_2=0\), the functional is constant on that circle and \(m_2=0\).

A linear functional has the same minimum over a set and its convex hull. Hence
\[
h_B^-(q)=\min(m_1,m_2).
\]
This derivation is positively homogeneous in \(q\). In contact calculations \(q\) is unit because \(R\) is a rotation and \(n\) is unit.

## 3. Exact exposed-face classification, including degenerate projections

Assume \(q\ne0\).

If \(\rho_1=0\), then \(q=(0,0,q_z)\) with \(q_z\ne0\). Thus \(m_1=0\) while \(m_2=-r|q_z|<0\). The first whole circle is not active; the second circle has a unique minimizer because \(\rho_2=|q_z|>0\).

If \(\rho_2=0\), then \(q=(q_x,0,0)\) with \(q_x\ne0\). Thus \(m_2=0\) while \(m_1=-r|q_x|<0\). The second whole circle is not active; the first circle has a unique minimizer.

If both projected lengths are positive, each generating circle has exactly one minimizer. A strict inequality \(m_1<m_2\) or \(m_2<m_1\) selects one point. Equality selects the convex hull of the two distinct minimizers, which is their closed line segment. The endpoints cannot coincide because \(b_1\) lies in the plane \(z=0\) and \(b_2\) in the plane \(x=0\), and a coincident point would require \(x=z=0\); on the unit sphere and tie condition this is impossible.

Therefore every nonzero support direction exposes exactly a point or a segment. A whole generating circle is never an active exposed face for a nonzero direction. The zero vector \(q=0\) is excluded and would make the entire body minimizing.

## 4. Segment length

On the tie set \(m_1=m_2\), one has
\[
\rho_2-\rho_1=q_y.
\]
The unit-sphere identity gives
\[
\rho_1^2+\rho_2^2=1+q_y^2.
\]
Subtracting \((\rho_2-\rho_1)^2=q_y^2\) yields \(2\rho_1\rho_2=1\), hence
\[
\rho_1\rho_2=\frac12.
\]
For the unit-radius endpoint difference \(d=b_2-b_1\),
\[
d=\left(\frac{q_x}{\rho_1},
1+\frac{q_y}{\rho_1}-\frac{q_y}{\rho_2},
-\frac{q_z}{\rho_2}\right).
\]
Using \(q_x^2=\rho_1^2-q_y^2\), \(q_z^2=\rho_2^2-q_y^2\), \(\rho_2-\rho_1=q_y\), and \(\rho_1\rho_2=1/2\), direct expansion reduces to
\[
\|d\|^2
=3-q_y^2\left(\frac1{\rho_1}-\frac1{\rho_2}\right)^2
+\frac{q_y^4}{\rho_1^2\rho_2^2}
=3-4q_y^4+4q_y^4=3.
\]
For radius \(r\), both support endpoints scale by \(r\), so the segment length is exactly \(r\sqrt3\). This is a reproduced oloid property, not a novelty claim.

## 5. Signed support gap

For the plane \(n\cdot x=0\), a body point has world position \(x=Rb+p\). The minimum signed normal coordinate over the body is
\[
g(R,p;n)=n\cdot p+h_B^-(R^Tn).
\]
With the convention that positive \(g\) means separation, nonpenetration is \(g\ge0\) and contact is \(g=0\). The code normalizes a nonzero plane normal before evaluating this expression. For a plane \(n\cdot x=c\), the corresponding normalized gap is \(n\cdot p-c+h_B^-(R^Tn)\).

## 6. Point and segment no-slip compatibility

The spatial twist convention is
\[
\dot R=\widehat{\omega_s}R,\qquad
\dot p=\omega_s\times p+v_s.
\]
For a material body point \(b\), \(x=Rb+p\) and
\[
\dot x=\omega_s\times x+v_s.
\]
At one point contact \(x_0\), no-slip determines
\[
v_s=-\omega_s\times x_0
\]
for any supplied instantaneous \(\omega_s\).

For a segment with endpoints \(x_0,x_1\), imposing no-slip at both endpoints gives
\[
v_s+\omega_s\times x_0=0,\qquad
v_s+\omega_s\times x_1=0.
\]
Subtracting yields the necessary condition
\[
\omega_s\times(x_1-x_0)=0.
\]
Conversely, if this condition holds and \(v_s=-\omega_s\times x_0\), then for \(x(\lambda)=x_0+\lambda(x_1-x_0)\),
\[
v_s+\omega_s\times x(\lambda)
=(v_s+\omega_s\times x_0)+\lambda\omega_s\times(x_1-x_0)=0.
\]
Thus the condition is necessary and sufficient for no-slip over the entire straight segment. Since the segment length is nonzero, \(\omega_s\) must be parallel to its direction (including the zero angular-velocity case).

These are instantaneous kinematic constraints. They do not determine \(\omega_s(t)\), friction forces, or force-driven reachability.

## 7. Implementation comparison and limitations

The inspected source modules are identical across Alpha, Mathematics Foundation and Cryptographic Capabilities:

- geometry.py, blob b5fd757827f494c521c1ce2e2d096a85363df6ae: support minimizers and minima at lines 67–106; rotation and support gap at 108–136; no-slip velocity at 138–169 and 185–205; pose derivative at 208–242.
- rolling.py, blob 9e40b11b9bf893c06634a98e5a24abbc1f21c2bc: face classification at 44–69; prescribed-angular-rate rolling constraint at 71–94.
- contact-closure proof, blob ab505b10ac6317eb052921d1bf64ee3462dd0b70: support minima at 14–39; exposed-face theorem at 41–49; segment length at 51–68; no-slip theorems at 70–108.
- tests/test_oloid_geometry.py, blob 15e05b8e037023ae40353703364d4843204b72ee: homogeneity, gap and degeneracy checks at 6–29; no-slip checks at 31–68; published segment length checks at 72–79.
- tests/test_rolling_constraints.py, blob 85a10af6a3522969e06bb11fc8a7262093b8e975: point/segment classification and compatibility at 16–57; inactive whole-circle case at 59–66; nonzero-\(q_y\) segment and tangent/normal twist checks at 107–120.

The implementation is tolerance-based. geometry.py treats minima within tol as simultaneously active (lines 91–106), and contact_geometry treats \(|g|\le tol\) as contact (lines 122–136). Therefore a near-tie can be classified numerically as a segment even when the exact mathematical minima differ. The theorem is about exact equality; the code is a finite-precision classifier with a tolerance band. Tests inspect representative cases but do not prove a uniform error bound for that band.

The OloidContactFace dataclass docstring in rolling.py mentions “point, segment, circle, or whole body” (lines 8–15), although the exact nonzero-direction theorem for this convex hull excludes an active whole circle and whole body. This is a stale/overbroad description, not a counterexample to the classifier.

No source branch or provenance file is modified. Tests were inspected but not executed in this pass.

## 8. Audit disposition

| Result | Pass-1 status |
|---|---|
| Circle support minima and minimizers | Re-derived exactly |
| Convex-hull support minimum | Re-derived exactly |
| Point/segment exposed-face classification | Re-derived for every nonzero direction, including zero-projection cases |
| Constant segment length \(r\sqrt3\) | Re-derived exactly |
| Signed support gap | Re-derived under normalized plane convention |
| Point no-slip compatibility | Re-derived exactly |
| Segment no-slip iff angular velocity is parallel to segment | Re-derived exactly |
| Floating-point tolerance classifier | Behavior documented; uniform numerical error analysis open |
| All source occurrences and call sites | Not yet scanned |

No force-driven dynamics, friction law, impact law, hybrid path classification, novelty or cryptographic claim follows from this audit.
