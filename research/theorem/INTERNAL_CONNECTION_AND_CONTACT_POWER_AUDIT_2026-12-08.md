# Internal SU(2) connection, contact power and single-impact audit

**Date:** 2026-12-08  
**Controlled branch:** \`Publication/Novel-Theorem/v0.1.2\`  
**Source:** frozen \`Publication/Cryptographic-Capabilities/v0.1.1\`, commit \`482483f56dfe1ac756e8b1e6987c8b63e32e7830\`  
**Review class:** independent elementary proof audit; no external specialist review  
**Disposition:** conditional contact-power proposition verified; single-contact impact identity verified; geometry-only internal SU(2) connection non-uniqueness verified. No internal connection is implemented or physically selected.

## 1. Scope separation

Three different mathematical objects must not be conflated:

1. **Spatial/body pose kinematics:** the \(SE(3)\) twist and the standard lift of an orientation path to \(SU(2)\).
2. **Translational rolling connection:** the local point-contact one-form in \`rolling_holonomy.py\`, whose holonomy is a translation in the support plane.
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

**Frozen-source map:** \`research/HYBRID_CONTACT_AND_COUPLING_COMPLETION.md\`, lines 187–205, blob \`628a81ed7e6bbcd73d9aece5cefaee42d6735f98\`; preliminary manuscript lines 408–424, blob \`505aa389e61ff6e50513be6c192aff4e3a671291\`. There is no active code implementation of the general traction-measure law and no test is claimed for it.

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

**Frozen-source map:** \`research/HYBRID_CONTACT_AND_COUPLING_COMPLETION.md\`, lines 248–270, blob \`628a81ed7e6bbcd73d9aece5cefaee42d6735f98\`; preliminary manuscript lines 425–437, blob \`505aa389e61ff6e50513be6c192aff4e3a671291\`. **Implementation/test map:** active \`src/sabnam/rigid_impact.py\`, blob \`d344ab399a7b6a1c3ed0f5ac5e03c3aed1741a51\`, with the central single-contact regression at \`tests/test_rigid_impact.py\` line 10, blob \`c0e42648747f2f05f414e4ab10764ce14ed9dd01\`. The proof is the scalar identity; the test is corroboration.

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

**Frozen-source map:** \`research/HYBRID_CONTACT_AND_COUPLING_COMPLETION.md\`, lines 298–331, blob \`628a81ed7e6bbcd73d9aece5cefaee42d6735f98\`; preliminary manuscript lines 438–459, blob \`505aa389e61ff6e50513be6c192aff4e3a671291\`. There is no selected internal-connection implementation or test because no such physical/model selection principle has been supplied.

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
