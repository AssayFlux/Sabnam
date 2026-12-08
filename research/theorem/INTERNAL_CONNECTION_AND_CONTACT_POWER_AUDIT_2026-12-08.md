# Internal SU(2) connection, conditional transport, contact power and impact audit

**Date:** 2026-12-08  
**Controlled branch:** `Publication/Novel-Theorem/v0.1.2`  
**Source:** frozen `Publication/Cryptographic-Capabilities/v0.1.1`, commit `482483f56dfe1ac756e8b1e6987c8b63e32e7830`  
**Review class:** independent elementary proof audit; no external specialist review  
**Disposition:** conditional contact-power proposition verified; single-contact impact identity verified; geometry-only internal SU(2) connection non-uniqueness verified. No internal connection is implemented or physically selected.

## 1. Scope separation

Three different mathematical objects must not be conflated:

1. **Spatial/body pose kinematics:** the \(SE(3)\) twist and the standard lift of an orientation path to \(SU(2)\).
2. **Translational rolling connection:** the local point-contact one-form in `rolling_holonomy.py`, whose holonomy is a translation in the support plane.
3. **Internal \(SU(2)\) gauge connection:** a separate connection on a principal \(SU(2)\) bundle over configuration space, which would define additional path-sensitive internal transport.

The F9 one-form is object 2. The F7 propagator is the standard lift/transport associated with object 1. Neither selects object 3. In particular, the F9 translational curvature and rectangle displacement are not an internal \(SU(2)\) curvature or holonomy.

## 2. CONTACT-001 — conditional non-positive power of maximum-dissipation Coulomb traction

Let \(\Lambda\) be a nonnegative normal-contact measure on the active contact set \(C(T)\). Suppose a tangential traction density \(t=d\Tau/d\Lambda\) exists and obeys
\[
\|t\|\le\mu.
\]
Under the maximum-dissipation selection,
\[
t=
\begin{cases}
-\mu\,u_t/\|u_t\|,&u_t\ne0,\\
\text{any }z\text{ with }\|z\|\le\mu,&u_t=0.
\end{cases}
\]
Assume persistent contact and zero normal velocity \(\Lambda\)-almost everywhere. The normal traction then does no work. At nonzero slip,
\[
u_t\cdot t=-\mu\|u_t\|\le0,
\]
and at zero slip the power is zero for every admissible \(t\). Integration against \(\Lambda\) gives
\[
\boxed{P_c=\int_{C(T)}u_t\cdot d\Tau\le0.}
\]

This is a conditional energy statement. It does not establish existence, uniqueness, regularity or persistence of the contact measure, and it does not prove global well-posedness of the hybrid oloid contact system. The finite-site compliant ODE audited in F5 is a different, single-valued regularization and must not be presented as an implementation of this measure-valued Coulomb law.

**Frozen-source map:** `research/HYBRID_CONTACT_AND_COUPLING_COMPLETION.md`, lines 187–205, blob `628a81ed7e6bbcd73d9aece5cefaee42d6735f98`; preliminary manuscript lines 408–424, blob `505aa389e61ff6e50513be6c192aff4e3a671291`. There is no active code implementation of the general traction-measure law and no test is claimed for it.

## 3. IMP-002 — single frictionless normal-impact energy identity

For a single frictionless normal impact, let \(m_{\rm eff}>0\), pre-impact closing speed \(v_n^-<0\), and Newton restitution \(e\in[0,1]\). The scalar impulse and post-impact speed are
\[
j_n=-(1+e)m_{\rm eff}v_n^-,
\qquad
v_n^+=-e\,v_n^-.
\]
The change in normal kinetic energy is
\[
\begin{aligned}
\Delta K_n
&=\frac12m_{\rm eff}\big((v_n^+)^2-(v_n^-)^2\big)\\
&=\boxed{-\frac12m_{\rm eff}(1-e^2)(v_n^-)^2\le0.}
\end{aligned}
\]
The inequality follows from \(e\in[0,1]\). This is a single-contact, frictionless, normal-impact result. It is not a proof for arbitrary simultaneous frictional impacts or arbitrary reset maps; those require the separate multi-contact LCP model and hypotheses audited under IMP-001.

**Frozen-source map:** `research/HYBRID_CONTACT_AND_COUPLING_COMPLETION.md`, lines 248–270, blob `628a81ed7e6bbcd73d9aece5cefaee42d6735f98`; preliminary manuscript lines 425–437, blob `505aa389e61ff6e50513be6c192aff4e3a671291`. **Implementation/test map:** active `src/sabnam/rigid_impact.py`, blob `d344ab399a7b6a1c3ed0f5ac5e03c3aed1741a51`, with the central single-contact regression at `tests/test_rigid_impact.py` line 10, blob `c0e42648747f2f05f414e4ab10764ce14ed9dd01`. The proof is the scalar identity; the test is corroboration.

## 4. CONN-004 — geometry-only data do not select a unique internal SU(2) connection

Let \(Q\) be a nonempty positive-dimensional smooth configuration manifold and \(P\to Q\) a fixed principal \(SU(2)\) bundle. The set of connections on \(P\) is an affine space modelled on
\[
\Omega^1(Q;\operatorname{ad}P).
\]
If \(A\) is a connection and \(\alpha\) is any adjoint-bundle-valued one-form, \(A+\alpha\) is another connection. There exist nonzero such \(\alpha\): choose a bundle-trivializing coordinate neighborhood, a nonzero \(X\in\mathfrak{su}(2)\), a nonzero smooth compactly supported scalar function \(f\), and a coordinate one-form \(dx^1\); then \(f\,dx^1\otimes X\) defines a nonzero local adjoint-valued one-form, extended by zero. Thus the affine space contains distinct connections.

Consequently, if the model data specify only \(Q\), rigid-body geometry and contact constraints, with no additional selection rule, they cannot determine a unique internal connection \(A\). Since
\[
F_A=dA+A\wedge A
\]
and parallel transport depend on \(A\), those data also do not determine a unique internal curvature or holonomy prediction. An additional constitutive, variational, symmetry, calibration or other independently stated principle is required.

This is an underdetermination result, not a no-go theorem against a future coupling derived from additional structure. It is an application of the standard affine-space structure of connections, not a claim of a new differential-geometric theorem.

### 4.1 Gauge-covariance requirement

For the convention \(D=d+A\), a local gauge transformation \(g:Q\to SU(2)\) acts by
\[
A^g=g^{-1}Ag+g^{-1}dg,\qquad X^g=g^{-1}Xg.
\]
Then \(D^gX^g=g^{-1}(DX)g\). Any proposed internal transport law must respect this covariance. The standard baseline equation
\[
\dot X=[\Omega(t),X],\qquad
\Omega(t)=-\frac{i}{2}\omega_s(t)\cdot\sigma
\]
is the ordinary \(SU(2)\) lift of the spatial orientation path; it is not evidence that a new configuration-space gauge connection has been selected.

**Frozen-source map:** `research/HYBRID_CONTACT_AND_COUPLING_COMPLETION.md`, lines 298–331, blob `628a81ed7e6bbcd73d9aece5cefaee42d6735f98`; preliminary manuscript lines 438–459, blob `505aa389e61ff6e50513be6c192aff4e3a671291`. There is no selected internal-connection implementation or test because no such physical/model selection principle has been supplied.

## 5. Audit disposition

| ID | Claim | Status |
|---|---|---|
| CONTACT-001 | Maximum-dissipation Coulomb traction has non-positive contact power under persistent-contact hypotheses | Proved conditionally |
| IMP-002 | Single frictionless normal restitution impact has non-positive normal kinetic-energy change for \(0\le e\le1\) | Proved; implementation corroborates |
| CONN-004 | Geometry/contact data alone do not select a unique internal \(SU(2)\) connection on a fixed bundle over positive-dimensional \(Q\) | Proved as standard affine-space fact |
| Gauge covariance | Connection and adjoint state transform consistently under \(D=d+A\) | Standard transformation law; no candidate internal law implemented |
| F9 translational connection | Local translation-valued rolling holonomy | Separate object; not an internal \(SU(2)\) connection |
| Global hybrid contact dynamics | Existence, uniqueness, event regularity, non-Zeno and impact accumulation | Open |

No new physical coupling, unique internal connection, cryptographic property or global hybrid existence theorem is claimed.


## 6. ALG-005 — endpoint-factorized adjoint transport cannot retain closed-path history

For the baseline transport law
\[
\dot U=\Omega(t)U,\qquad X(t)=U(t)X_0U(t)^\dagger,
\]
the endpoint \(X(T)\) depends on the path only through the endpoint propagator \(U(T)\). If the orientation path is closed, the lift endpoint is central, \(U(T)=\pm I\), and
\[
X(T)=U(T)X_0U(T)^\dagger=X_0.
\]
More generally, two paths with the same adjoint propagator produce the same \(X(T)\). The central sign is discarded because
\[
(-U)X(-U)^\dagger=UXU^\dagger.
\]
Thus the existing adjoint-only state cannot retain a path-history bit that is absent from its endpoint conjugation action. This is a no-go result for the declared endpoint-factorized observable, not for a future enlarged state that explicitly stores a spinor lift or a separately selected connection.

**Source map:** frozen `research/SABNAM_M1_M5_MATHEMATICAL_RESOLUTION.md`, lines 171–177, blob `431f7ff4798a6800ef43221237d40a94055490c2`; frozen `research/HYBRID_CONTINUOUS_SPINOR_LIFT_AUDIT.md`, lines 64–76, blob `d2301635ceac0f0161018d3766dd9781109a205d`. This is standard endpoint factorization and the SU(2) centre, not a novel result.

## 7. CONN-005 — conditional connection-transport well-posedness and continuous dependence

Let \(q:[0,T]\to Q\) be a prescribed piecewise-\(C^1\) path and let
\(A\in\Omega^1(Q;\mathfrak{su}(2))\) be continuous along its image. Set
\[
B(t)=-A_{q(t)}(\dot q(t))\in\mathfrak{su}(2),\qquad
\dot U=B(t)U,\quad U(0)=I.
\]
Then \(B\) is piecewise continuous and bounded on each compact smooth segment. Standard linear-ODE theory gives a unique absolutely continuous solution on \([0,T]\). Since \(B^\dagger=-B\) and \(\operatorname{tr}B=0\),
\[
\frac{d}{dt}(U^\dagger U)=0,\qquad
\frac{d}{dt}\det U=\det U\,\operatorname{tr}(U^{-1}BU)=0.
\]
With \(U(0)=I\), \(U(t)\in SU(2)\). The induced adjoint state
\(X=UX_0U^\dagger\) is the unique solution of \(\dot X=[B,X]\).

For two integrable generators \(B,\widetilde B\in\mathfrak{su}(2)\) with identity initial conditions, variation of constants gives
\[
U(T)-\widetilde U(T)
=\int_0^T U(T,s)\,[B(s)-\widetilde B(s)]\,\widetilde U(s)\,ds.
\]
The propagators are unitary, so
\[
\boxed{\|U(T)-\widetilde U(T)\|_F
\le\int_0^T\|B(t)-\widetilde B(t)\|_F\,dt.}
\]
The reverse-path propagator is the inverse of the forward propagator. These are conditional results for a specified connection and prescribed regular path; they do not prove that the oloid mechanics selects \(A\), or resolve contact-mode creation/loss, impacts, or force-driven reachability.

**Source map:** frozen `research/SABNAM_M1_M5_MATHEMATICAL_RESOLUTION.md`, lines 87–111 and 203–238, blob `431f7ff4798a6800ef43221237d40a94055490c2`. No physical connection or general path integrator is implemented.

## 8. CONN-006 — curvature criterion and an explicitly nonphysical example

With \(D=d+A\) and transport convention \(\dot U=-A_q(\dot q)U\), the curvature is
\[
F_A=dA+A\wedge A,\qquad
(F_A)_{ij}=\partial_iA_j-\partial_jA_i+[A_i,A_j].
\]
For a sufficiently small positively oriented loop spanning area bivector \(\Sigma\),
\[
U_\gamma=I-F_A(q_0)(\Sigma)+O(\varepsilon^3),
\]
with the sign fixed by the stated convention. Nonzero curvature on a tangent two-plane therefore produces nontrivial leading-order holonomy for sufficiently small generic loops; when the resulting element is noncentral, its adjoint action changes some matrices.

For an existence example only, on a coordinate patch \((x,y)\) take
\[
T_3=-\frac{i}{2}\sigma_3,\qquad A=\kappa xT_3\,dy,\qquad \kappa\in\mathbb R.
\]
Then \(A\wedge A=0\) and
\[
F_A=\kappa T_3\,dx\wedge dy.
\]
The loop transport around a positively oriented rectangle of signed area \(S\) is
\(U_\gamma=\exp(-\kappa S T_3)\). This proves that a connection can encode path dependence. The chosen \(A\), \(\kappa\) and coordinate patch are **not** an oloid constitutive law or a physical SABNAM prediction.

**Source map:** frozen `research/SABNAM_M1_M5_MATHEMATICAL_RESOLUTION.md`, lines 112–152 and 179–185, blob `431f7ff4798a6800ef43221237d40a94055490c2`.

## 9. INV-001 / INV-002 — unitary invariants and general co-moving derivative identities

For \(X=UX_0U^\dagger\) with \(U\) unitary, trace, determinant, characteristic polynomial, eigenvalues, singular values, Frobenius norm and \(\operatorname{tr}(X^k)\) are preserved. These are standard unitary-similarity invariants; they do not become new invariants merely because \(U\) is path-dependent.

For a differentiable general co-moving state \(\dot Y=F(t,Y)\), cyclicity of trace gives
\[
\frac{d}{dt}\operatorname{tr}(Y^k)
=k\operatorname{tr}(Y^{k-1}F(t,Y)),
\qquad
\frac{d}{dt}\|Y\|_F^2
=2\operatorname{Re}\operatorname{tr}(Y^\dagger F(t,Y)).
\]
The condition
\[
\operatorname{Re}\operatorname{tr}(Y^\dagger F(t,Y))=0
\]
is sufficient for Frobenius-norm preservation; a nonpositive right-hand side gives a non-increasing norm. It does not by itself imply spectral preservation. A Lax form \(\dot Y=[B(Y,t),Y]\) is a standard sufficient structure for isospectrality.

**Source map:** frozen `research/SABNAM_M1_M5_MATHEMATICAL_RESOLUTION.md`, lines 263–296, blob `431f7ff4798a6800ef43221237d40a94055490c2`. No new nonlinear co-moving term is selected or implemented.

## 10. Audit disposition update

| ID | Claim | Status |
|---|---|---|
| ALG-005 | Endpoint-factorized adjoint transport cannot retain closed-path history when the endpoint action is central/trivial | Proved for the declared observable |
| CONN-005 | A specified continuous \(\mathfrak{su}(2)\) connection along a prescribed piecewise-\(C^1\) path gives unique global unitary transport and the stated generator-stability bound | Proved conditionally |
| CONN-006 | Curvature controls leading small-loop holonomy; the displayed abelian example has nonzero curvature | Proved as standard differential geometry; example is nonphysical |
| INV-001 | Unitary conjugation preserves standard spectral and norm invariants | Proved as standard linear algebra |
| INV-002 | General co-moving derivative identities and sufficient norm-preservation/dissipation conditions | Proved by differentiation; conditions are not a selected physical law |

All of these results are conditional/standard mathematical foundations. The physical connection-selection problem remains open.
