# F0 conventions and F4 thin-lamina model — independent audit

**Source:** archived Cryptographic Capabilities v0.1.1, \`SABNAM_OLOID_REDUCED_LAGRANGIAN.md\`, blob \`4b213bfffa486fb190b2936ce95b9ab9c6440dd4\`  
**Status:** selected algebraic identities independently checked; repository-wide convention audit remains open  
**Review class:** internal derivation, not external peer review

## 1. Spatial and body conventions

Let
\[
T=\begin{pmatrix}R&p\\0&1\end{pmatrix}\in SE(3),\qquad R\in SO(3),
\]
and define \(\widehat a b=a\times b\). The spatial twist is
\[
\dot T T^{-1}=
\begin{pmatrix}\widehat{\omega_s}&v_s\\0&0\end{pmatrix}.
\]
Therefore
\[
\dot R=\widehat{\omega_s}R,\qquad
\dot p=\omega_s\times p+v_s.
\]
For a body-fixed point \(b\), \(x=Rb+p\) and
\[
\dot x=\omega_s\times x+v_s.
\]
Spatial no-slip at that point is \(v_s+\omega_s\times x=0\).

The body twist is \(T^{-1}\dot T\). Direct block multiplication gives
\[
T^{-1}\dot T=
\begin{pmatrix}
R^T\dot R & R^T\dot p\\
0&0
\end{pmatrix},
\]
so
\[
\omega_b=R^T\omega_s,\qquad v_b=R^T\dot p
=R^T(v_s+\omega_s\times p),
\]
\[
\dot R=R\widehat{\omega_b},\qquad \dot p=Rv_b.
\]
In particular, \(v_b=R^Tv_s\) is **not** the body-twist conversion in general: it omits the spatial-adjoint translation term. The spatial twist linear component \(v_s\), the body twist linear component \(v_b\), and the physical origin velocity \(\dot p\) are distinct quantities.

For a scalar-first unit quaternion mapping body vectors to world vectors,
\[
\dot q=\frac12q\otimes(0,\omega_b)
      =\frac12(0,\omega_s)\otimes q.
\]
The right product uses body angular velocity; the left product uses spatial angular velocity. This convention must be checked at every call site.

For Pauli matrices \(\sigma=(\sigma_1,\sigma_2,\sigma_3)\), the standard spatial SU(2) generator is
\[
\Omega_s=-\frac{i}{2}\omega_s\cdot\sigma.
\]
This is standard representation theory, not a new SABNAM algebra.

## 2. Thin-lamina inertia

The declared body consists of two uniform zero-thickness circular laminae of radius \(R\), each of mass \(M/2\), in perpendicular planes. Each disk has centroidal moments \(mR^2/4,mR^2/4,mR^2/2\) along its two in-plane diameters and normal.

The sum of centroidal contributions is
\[
I_{\mathrm{centroidal}}=MR^2\operatorname{diag}(3/8,1/4,3/8).
\]
The parallel-axis contributions from the two disk centres are
\[
I_{\mathrm{shift}}=MR^2\operatorname{diag}(1/4,0,1/4).
\]
Hence
\[
\boxed{I_b=MR^2\operatorname{diag}(5/8,1/4,5/8).}
\]
This is verified for the declared two-lamina assembly only. It is not the inertia tensor of a homogeneous solid convex hull.

## 3. Generalized inertia and derivative

For \(c=\cos\theta\), the source expression is
\[
A(\theta)=MR^2
\frac{(2+2c-c^2)(5c^2+12c+12)}
{32(1+c)^2(1+2c)}.
\]
Differentiating with \(dc/d\theta=-\sin\theta\) gives
\[
A'(\theta)=MR^2
\frac{\sin\theta(5c^5+20c^4+37c^3+77c^2+74c+24)}
{16(1+c)^3(1+2c)^2}.
\]
At \(\theta=0\),
\[
A(0)=\frac{29}{128}MR^2.
\]
On \(-2\pi/3<\theta<2\pi/3\), one has \(-1/2<c\le1\); both numerator factors and the denominator are positive, so \(A>0\) on this open branch.

These are algebraic checks of the stated expression. They do not independently derive the published contact kinematics used to construct \(A\).

## 4. Corrected potential and Euler–Lagrange equation

The support-plane normal must be normalized. The corrected centre-of-mass height is
\[
h_G(\theta)=\frac{R(2+\cos\theta)}{4\cos(\theta/2)}.
\]
Thus
\[
V(\theta)=\frac{MgR(2+\cos\theta)}{4\cos(\theta/2)},\qquad
V'(\theta)=-\frac{MgR\cos\theta\sin(\theta/2)}
{4(1+\cos\theta)}.
\]
For
\[
L(\theta,\dot\theta)=\frac12A(\theta)\dot\theta^2-V(\theta),
\]
the Euler–Lagrange equation is
\[
A\ddot\theta+\frac12A'\dot\theta^2+V'=0,
\]
and the conserved energy along smooth solutions is
\[
E=\frac12A(\theta)\dot\theta^2+V(\theta).
\]
Calculations using the earlier unnormalized support-plane offset are withdrawn.

## 5. What this audit does not prove

It does not establish that a manufactured body has the assumed mass distribution, that either model is experimentally accurate, that contact reactions are friction-feasible, or that the singular coordinate endpoints admit a physical continuation. It also does not establish novelty.

## 6. Remaining F0/F4 obligations

- Scan all three frozen source branches and the current implementation for convention conflicts.
- Audit the homogeneous-solid inertia and its primary-source attribution separately.
- Derive the general diagonal-inertia reduction independently.
- Verify endpoint asymptotics and regularized charts.
- Audit reaction reconstruction, self-stress and friction minimax.
- Compare with prior literature only under matched mass and initial-condition assumptions.
