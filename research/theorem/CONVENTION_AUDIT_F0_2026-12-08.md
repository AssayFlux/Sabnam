# F0 convention audit — spatial/body frames, quaternions and SU(2)

**Controlled branch:** Publication/Novel-Theorem/v0.1.2  
**Audit date:** 2026-12-08  
**Frozen source commits:** Alpha 26d10410c1a5a51f8ca1a58b8d2a1ba42921ed1f; Mathematics Foundation v0.1.0 f723ed17b3bcf7cd723f46123cf642fbcc4b31e7; Cryptographic Capabilities v0.1.1 482483f56dfe1ac756e8b1e6987c8b63e32e7830  
**Status:** inspected core implementation conventions reconciled; the F7 noncommuting/central-sign regressions and F2 world-frame covariance regressions have executed successfully; exhaustive occurrence scan and independent reviewer checks remain open

## 1. Source identity and scope

The following seven implementation files have identical Git blob SHAs in all three frozen source branches:

| File | Blob SHA |
|---|---|
| src/sabnam/algebra.py | eabc9362d06403db071b5050b800e9cd87db3e88 |
| src/sabnam/transport.py | 76130c3e18db85c4e61ace2ce5f8efd6c775ec28 |
| src/sabnam/geometry.py | b5fd757827f494c521c1ce2e2d096a85363df6ae |
| src/sabnam/rolling.py | 9e40b11b9bf893c06634a98e5a24abbc1f21c2bc |
| src/sabnam/dynamics.py | e82fcbfe1606303b7f924581acc741cadec6dc05 |
| src/sabnam/compliant_contact.py | 052e9939981aacf2f710886eef2529500c890fce |
| src/sabnam/integration.py | ed8d9df87866ee83228fca4c123b388a66c17774 |

Thus the inspected core implementation convention is the same in Alpha, Mathematics Foundation and Cryptographic Capabilities. This is not yet a scan of every example, benchmark, test, metadata file or formula occurrence.

## 2. Canonical frame and twist convention

The model uses \(T=(R,p)\in SE(3)\), with \(R\) mapping body coordinates to world coordinates. The spatial twist is
\[
\dot T T^{-1}=
\begin{pmatrix}\widehat{\omega_s}&v_s\\0&0\end{pmatrix},
\qquad
\dot R=\widehat{\omega_s}R,\qquad
\dot p=\omega_s\times p+v_s.
\]
For a body-fixed point \(b\), its world position is \(x=Rb+p\), and
\[
\dot x=\omega_s\times x+v_s.
\]
Point no-slip at \(x_c\) therefore gives \(v_s=-\omega_s\times x_c\).

The corresponding body angular velocity is
\[
\omega_b=R^T\omega_s,\qquad
\dot R=R\widehat{\omega_b}.
\]
These are equivalent descriptions of the same rotation derivative. The linear component \(v_s\) of the spatial twist is **not** the centre-of-mass world velocity \(\dot p\); they satisfy \(\dot p=\omega_s\times p+v_s\).

### Code correspondence

- geometry.py validates \(R\in SO(3)\), computes \(q=R^Tn\), and solves \(v_s=-\omega_s\times x_c\) from world contact points (lines 34–38, 108–136, 138–169, 208–242).
- rolling.py takes a supplied **world/spatial** \(\omega_s\), computes the spatial linear twist component, sets \(\dot R=\widehat{\omega_s}R\), and returns \(\dot p=\omega_s\times p+v_s\) (lines 44–94).
- dynamics.py declares world-frame angular velocity and body-frame inertia, forms \(I_w=RI_bR^T\), and evaluates \(\dot\omega_s=I_w^{-1}(\tau_s-\omega_s\times I_w\omega_s)\) for a supplied wrench (lines 1–5, 142–180).
- compliant_contact.py instead stores world position and world linear velocity, but **body-frame** angular velocity and body inertia. Its contact-point velocity is \(\dot p+R(\omega_b\times b)\), and its quaternion derivative is body-trivialized (lines 1–5, 36–59, 104–109, 147–198).

No frame/sign contradiction was found among these inspected core implementations. A frequent misuse to prevent is substituting the compliant solver's centre-of-mass velocity for the rolling kinematics' spatial twist component.

## 3. Quaternion convention in the compliant solver

The compliant solver explicitly declares scalar-first quaternions and body-frame angular velocity. Its Hamilton product is
\[
(a_w,\mathbf a)\otimes(b_w,\mathbf b)
=(a_wb_w-\mathbf a\cdot\mathbf b,\;
a_w\mathbf b+b_w\mathbf a+\mathbf a\times\mathbf b).
\]
The quaternion rotates body vectors into world vectors. Its derivative is
\[
\dot q=\frac12q\otimes(0,\omega_b).
\]
This is the body-trivialized form corresponding to \(\dot R=R\widehat{\omega_b}\). The conjugate quaternion implements the inverse rotation. The integration error metric uses \(|q_1\cdot q_2|\), correctly identifying \(q\) and \(-q\) as the same \(SO(3)\) orientation.

The quaternion representation in compliant_contact.py is not the same data structure as the \(2\times2\) complex SU(2) matrix used by transport.py. Their relationship must be made through an explicit representation map; do not equate their component order or multiplication syntax implicitly.

## 4. Pauli and SU(2) convention

The implementation uses
\[
\sigma_x=\begin{pmatrix}0&1\\1&0\end{pmatrix},\quad
\sigma_y=\begin{pmatrix}0&-i\\i&0\end{pmatrix},\quad
\sigma_z=\begin{pmatrix}1&0\\0&-1\end{pmatrix}.
\]
They satisfy
\[
\sigma_i\sigma_j=\delta_{ij}I+i\sum_k\epsilon_{ijk}\sigma_k,\qquad
[\sigma_i,\sigma_j]=2i\sum_k\epsilon_{ijk}\sigma_k.
\]
For a real spatial rotation vector \(\theta\hat a\), the selected lift is
\[
U=\exp\!\left(-\frac i2\theta\,\hat a\cdot\sigma\right)
=\cos(\theta/2)I-i\sin(\theta/2)\hat a\cdot\sigma.
\]
With
\[
\Omega=-\frac i2\omega_s\cdot\sigma,\qquad
\dot U=\Omega U,\qquad
\dot X=[\Omega,X],
\]
and \(X=aI+\mathbf w\cdot\sigma\), the Pauli commutator gives
\[
\dot a=0,\qquad \dot{\mathbf w}=\omega_s\times\mathbf w.
\]
The sign convention in transport.py's exponential and the left evolution are consistent with this active spatial rotation convention.

The transport map \(X\mapsto UXU^\dagger\) is insensitive to \(U\mapsto-U\). Thus the fundamental spinor sign is not observable in the adjoint matrix action.

The compose_lifts function left-multiplies each new increment, so increments supplied in chronological application order \(U_1,\ldots,U_n\) produce \(U_n\cdots U_1\), consistent with \(\dot U=\Omega U\). The implementation does not validate that arbitrary matrices passed to transport_matrix or compose_lifts are in \(SU(2)\); that is a caller precondition. Added theorem-branch tests now directly verify noncommuting chronological composition and the 2π/4π central sign. CI run `48025647091` passed the configured Python 3.10–3.13 matrix.

## 5. Source occurrence map

| Object | Frozen source | Lines | Interpretation |
|---|---|---:|---|
| Pose and spatial twist | research/SABNAM_COMPLETE_MATHEMATICAL_REFERENCE.md, blob 96f8d5874504861e854c48162c36ae4d2847821a | 20–38 | Body-to-world pose; spatial twist |
| Segment/point no-slip | same reference blob | 92–115 | Spatial twist compatibility |
| Pauli decomposition and adjoint action | same reference blob | 117–132 | Standard SU(2)/SO(3) action |
| Time-dependent spinor transport | same reference blob | 134–165 | Left-trivialized spatial generator |
| Pauli basis and decomposition | algebra.py, blob eabc9362d06403db071b5050b800e9cd87db3e88 | 23–26, 54–74 | Standard Pauli basis |
| SU(2) exponential and transport | transport.py, blob 76130c3e18db85c4e61ace2ce5f8efd6c775ec28 | 13–30, 32–48 | Negative exponential sign; chronological left composition |
| Body quaternion and contact velocity | compliant_contact.py, blob 052e9939981aacf2f710886eef2529500c890fce | 1–5, 36–59, 147–198 | Scalar-first Hamilton quaternion; body angular velocity |
| Spatial pose derivative | geometry.py and rolling.py, blobs above | geometry 208–242; rolling 71–94 | Spatial angular velocity |
| World Euler equation | dynamics.py, blob e82fcbfe1606303b7f924581acc741cadec6dc05 | 142–180 | World angular velocity, body inertia transformed to world |
| Sign-invariant orientation error | integration.py, blob ed8d9df87866ee83228fca4c123b388a66c17774 | 55–60, 132–134 | \(q\) and \(-q\) represent same \(SO(3)\) state |
| Pauli commutator / exponential regression | test_algebra_transport.py, blob dd0414957f269e53eafd2be6b54c2b3ba35154f8 | 14–46 | Regression coverage, not proof |
| Point/segment rolling constraints | test_rolling_constraints.py, blob 85a10af6a3522969e06bb11fc8a7262093b8e975 | 16–57, 107–120 | Regression coverage, not proof |

## 6. Data-quality finding in a frozen source document

The frozen consolidated reference document (blob 96f8d5874504861e854c48162c36ae4d2847821a) contains literal control characters in mathematical text. The scan found:
- backspace U+0008 at lines 33, 63, 67 and 147;
- form-feed U+000C at lines 58, 59, 139, 147, 175, 176, 203 and 207;
- vertical-tab U+000B at lines 171 and 176.

These positions coincide with TeX command prefixes such as begin, boxed, frac and varphi, so the affected equations are corrupted in the frozen Markdown text representation. The frozen source and provenance snapshot are not edited; theorem-branch derivations and code are used for independent reconciliation. This finding must be included in the source-quality ledger rather than silently normalized.

## 7. Audit disposition

| Convention | Pass-1 status |
|---|---|
| Body-to-world rotation matrix and spatial twist | Consistent in inspected reference and core code |
| Spatial vs body angular velocity | Correctly distinguished in rolling/dynamics vs compliant solver |
| Spatial twist linear component vs COM world velocity | Distinct; explicit conversion identified |
| Scalar-first Hamilton quaternion | Consistent with active body-to-world rotation |
| Pauli basis and \(-i/2\) SU(2) exponential | Consistent with active spatial rotation |
| Left chronological SU(2) composition | Consistent with \(\dot U=\Omega U\); noncommuting and central-sign regressions passed CI |
| Arbitrary-matrix transport preconditions | Not enforced by helper functions; caller must supply SU(2) |
| Frozen consolidated-reference TeX text | Corrupted at listed control-character positions |
| All formula occurrences across all files | High-recall line and Python-AST extraction now covers the frozen inventory; semantic disposition and complete source-to-claim mapping remain open |

No frozen source branch was changed. The theorem-branch CI matrix has executed the convention, noncommuting-composition, central-sign and frame-covariance regressions successfully (runs 48025647091 and 48036262914). These are regression evidence, not proof; the AST/line candidate indexes still require semantic review.


## 8. Correction to the formula ledger's body-twist linear component

The earlier ledger transcription \(v_b=R^Tv_s\) is incorrect for the declared spatial twist \(v_s=\dot p-\omega_s\times p\). From
\[
T^{-1}\dot T=
\begin{pmatrix}R^T\dot R&R^T\dot p\\0&0\end{pmatrix},
\]
the correct body twist is
\[
\omega_b=R^T\omega_s,\qquad
v_b=R^T\dot p
=R^T(v_s+\omega_s\times p).
\]
Equivalently, \(v_s=Rv_b+p\times\omega_s\). The shortcut \(v_b=R^Tv_s\) omits the translational adjoint term and is valid only in special cases. The frozen source reference states the spatial convention; this correction is derived from \(T^{-1}\dot T\), not attributed to an explicit erroneous equation in that source.


## 9. Cross-family notation collision resolved

The frozen preliminary manuscript used \(v_s\) in two unrelated roles: the linear component of the spatial twist in the \(SE(3)\) convention, and the positive slip-regularization speed in the compliant-contact law. The theorem-branch F5 audit now denotes the latter by \(v_{\mathrm{reg}}\), consistent with the implementation field `slip_regularization_speed`). The spatial-twist symbol \(v_s\) retains its F0 meaning. Formula matching must preserve this distinction rather than treating the identical printed symbol as a shared variable.
