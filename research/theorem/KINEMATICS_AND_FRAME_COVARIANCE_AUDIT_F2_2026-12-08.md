# F2 pose kinematics and frame-covariance audit

**Controlled branch:** Publication/Novel-Theorem/v0.1.2  
**Audit date:** 2026-12-08  
**Frozen source:** Alpha, Mathematics Foundation v0.1.0 and Cryptographic Capabilities v0.1.1  
**Status:** instantaneous pose/no-slip and rigid-frame covariance identities re-derived; a seeded 30-frame direct covariance regression now passes; exhaustive occurrence mapping and general plane-offset covariance coverage remain open

## 1. Pose and twist definitions

Let
\[
T=\begin{pmatrix}R&p\\0&1\end{pmatrix}\in SE(3),
\]
where \(R\) maps body coordinates to world coordinates and \(p\) is the world position of the body-frame origin. Define the spatial twist by
\[
\widehat\xi_s=\dot T T^{-1}
=\begin{pmatrix}\widehat{\omega_s}&v_s\\0&0\end{pmatrix}.
\]
Multiplying the block matrices gives
\[
\dot R=\widehat{\omega_s}R,\qquad
v_s=\dot p-\omega_s\times p,
\]
or equivalently
\[
\dot p=\omega_s\times p+v_s.
\]
A body-fixed point \(b\) has world position \(x=Rb+p\). Differentiation gives
\[
\dot x=\dot Rb+\dot p
=\omega_s\times(Rb)+\omega_s\times p+v_s
=\omega_s\times x+v_s.
\]

The body twist is defined by
\[
\widehat\xi_b=T^{-1}\dot T
=\begin{pmatrix}\widehat{\omega_b}&v_b\\0&0\end{pmatrix}.
\]
It follows that
\[
\omega_b=R^T\omega_s,\qquad v_b=R^T\dot p,
\]
and
\[
\omega_s=R\omega_b,\qquad
v_s=Rv_b+p\times\omega_s.
\]
This is the \(SE(3)\) adjoint conversion. In particular, \(v_s\), \(v_b\), and the physical world velocity \(\dot p\) are three different quantities.

## 2. Point-contact no-slip and pose derivative

At a fixed world contact point \(x_0\), ideal no-slip is
\[
0=\dot x_0=\omega_s\times x_0+v_s.
\]
Thus for any supplied instantaneous angular velocity,
\[
v_s=-\omega_s\times x_0.
\]
If \(x_0=Rb_0+p\), substitution into the pose equation gives
\[
\dot p=\omega_s\times p-\omega_s\times(Rb_0+p)
=-\omega_s\times Rb_0.
\]
Therefore the point-contact pose derivative is
\[
\dot R=\widehat{\omega_s}R,\qquad
\dot p=-\omega_s\times Rb_0.
\]
This is a kinematic constraint for a prescribed \(\omega_s(t)\), not a law selecting angular velocity.

## 3. Segment-contact no-slip

Let the world segment be \(x(\lambda)=x_0+\lambda d_w\), \(0\le\lambda\le1\), where \(d_w=x_1-x_0\ne0\). No-slip at both endpoints requires
\[
v_s+\omega_s\times x_0=0,\qquad
v_s+\omega_s\times x_1=0.
\]
Subtracting gives
\[
\omega_s\times d_w=0.
\]
Conversely, if this condition holds and \(v_s=-\omega_s\times x_0\), then
\[
v_s+\omega_s\times x(\lambda)
=(v_s+\omega_s\times x_0)+\lambda(\omega_s\times d_w)=0
\]
for every point of the segment. Hence the condition is necessary and sufficient. Since \(d_w\ne0\), it is equivalent to \(\omega_s\) being parallel to the segment direction, allowing \(\omega_s=0\).

If the body-frame segment direction is \(d_b\), then \(d_w=Rd_b\), so the equivalent body-frame condition is
\[
\omega_b=R^T\omega_s\parallel d_b.
\]
The point and segment modes are therefore different instantaneous constraint sets: point contact permits any supplied angular velocity; segment contact restricts it to the one-dimensional span of the segment.

## 4. Covariance under a fixed change of world frame

Let a new world frame be related to the old one by a fixed rigid transform \(G=(Q,a)\), where \(Q\in SO(3)\). Coordinates transform as
\[
x'=Qx+a,\quad R'=QR,\quad p'=Qp+a.
\]
A world angular velocity transforms as \(\omega_s'=Q\omega_s\). Since
\[
v_s=\dot p-\omega_s\times p,
\]
the transformed spatial linear component is
\[
v_s'=Q\dot p-(Q\omega_s)\times(Qp+a)
=Qv_s+a\times(Q\omega_s).
\]
Thus
\[
\xi_s'=\operatorname{Ad}_{G}\xi_s,\qquad
\omega_s'=Q\omega_s,\quad
v_s'=Qv_s+a\times Q\omega_s.
\]
The affine term \(a\times Q\omega_s\) is essential: the spatial twist linear component is not a free vector under a change of world origin.

For a world support normal and plane offset,
\[
n'=Qn,\qquad c'=c+n'\cdot a.
\]
Then
\[
q'=R'^Tn'=R^TQ^TQn=R^Tn=q.
\]
The signed support gap is invariant:
\[
g'=n'\cdot p'-c'+h_B^-(R'^Tn')
=n\cdot p-c+h_B^-(R^Tn)=g.
\]

The no-slip residual is covariant:
\[
v_s'+\omega_s'\times x'
=Qv_s+a\times Q\omega_s
+Q\omega_s\times(Qx+a)
=Q(v_s+\omega_s\times x).
\]
Consequently zero no-slip residual remains zero under any fixed rigid change of world frame. Segment direction transforms as \(d_w'=Qd_w\), so
\[
\omega_s'\times d_w'=Q(\omega_s\times d_w);
\]
the segment compatibility condition is also frame-covariant.

## 5. Implementation mapping

The following core implementation blobs are identical across Alpha, Mathematics Foundation and Cryptographic Capabilities:

| File | Blob SHA | Relevant lines |
|---|---|---|
| geometry.py | b5fd757827f494c521c1ce2e2d096a85363df6ae | 34–38, 108–136, 138–169, 185–242 |
| rolling.py | 9e40b11b9bf893c06634a98e5a24abbc1f21c2bc | 44–94 |
| contact-closure proof | ab505b10ac6317eb052921d1bf64ee3462dd0b70 | 70–108 |
| test_oloid_geometry.py | 15e05b8e037023ae40353703364d4843204b72ee | 25–68 |
| test_rolling_constraints.py | 85a10af6a3522969e06bb11fc8a7262093b8e975 | 16–57, 107–120 |

The implementation agrees with the spatial-twist derivation: it computes a world contact point, obtains \(v_s=-\omega_s\times x_0\), evaluates \(\dot R=\widehat{\omega_s}R\), and returns \(\dot p=\omega_s\times p+v_s\). The compliant-contact solver uses a separate state convention with world COM velocity and body angular velocity, as documented in the F0 audit.

The inspected tests cover point and segment no-slip, compatible and incompatible segment angular rates, and sample pose derivatives. They do not directly test the full \(SE(3)\) adjoint transformation or arbitrary rigid-frame covariance. A dedicated property-based covariance test should be added before the implementation correspondence gate is closed. No source test suite was run during this audit.

## 6. Audit disposition

| Claim | Pass-1 status |
|---|---|
| Spatial twist block formula and pose derivative | Re-derived exactly |
| Body/spatial twist adjoint conversion | Re-derived exactly |
| Point-contact no-slip and translation derivative | Re-derived exactly |
| Segment-contact iff condition and affine interpolation | Re-derived exactly |
| Body/world segment compatibility | Re-derived exactly |
| Fixed rigid world-frame covariance | Re-derived exactly |
| Existing core implementation correspondence | Consistent in inspected modules |
| Direct covariance regression tests | Missing; recommended |
| All formula occurrences/call sites | Not yet scanned |

These results concern instantaneous ideal kinematics. They do not establish a force-driven angular-velocity law, friction feasibility, nonsmooth transition regularity, or global hybrid path classification.


## 7. Direct world-frame covariance regression (2026-12-08)

The theorem branch adds a deterministic seeded 30-case regression in `tests/test_oloid_geometry.py`. Each case applies a general axis-angle world rotation (Q) and a translation tangent to the transformed support plane (so the API's plane-through-origin representation remains unchanged). It checks:
[
\omega_s'=Q\omega_s,\qquad
v_s'=Qv_s-(Q\omega_s)\times a,
\]
[
\dot p'=Q\dot p,\qquad
\dot R'=Q\dot R,
]
and the transformed contact generators (x_i'=Qx_i+a). These are direct tests of the spatial (SE(3)) adjoint term and pose-derivative covariance, not just a test that zero residual remains zero.

- Test file blob: `e092965f2b2c95031eff88e5d2ee40658bab8655`.
- Commit: `0de5848216de43397f7b06296880f90f24e23641`.
- CI run: `48030071801`, success on the configured Python matrix.

Scope limitation: the geometry API represents planes through the origin. The regression therefore uses translations tangent to the transformed plane; it does not exercise arbitrary normal translations together with the corresponding transformed plane offset (c'=c+n'cdot a). The mathematical covariance identity is general, but this particular API-level test does not cover that offset parameter because the API does not expose it.
