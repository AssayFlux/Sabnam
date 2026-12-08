# Proven-results catalogue and mathematical boundaries

This catalogue records results already present in the repository and the exact limits of their claims. "Proved" here means an internal derivation/audit exists in the repository; it does not mean an independent specialist has certified the manuscript.

## A. Support geometry

### A1. Support minima

For \(q=(x,y,z)\in S^2\), define \(A=\sqrt{x^2+y^2}\) and \(B_*=\sqrt{y^2+z^2}\). The minima over the generating circles are
\[
m_1(q)=-\frac y2-A,\qquad m_2(q)=\frac y2-B_*.
\]
Because a linear functional on the convex hull has minimum equal to the minimum over its generating set,
\[
h^-_B(q)=\min\{m_1(q),m_2(q)\}.
\]
The support discriminator is \(\Delta=B_*-A-y\). Strict signs select a point on one generating circle; equality gives the convex hull of the two active minimizers, a segment, with zero-projection edge cases handled separately.

**Status:** internally derived for the stated equal-radius perpendicular-circle model. Not a new general theorem of convex analysis.

### A2. Tie geometry and segment direction

On \(\Sigma=\{\Delta=0\}\),
\[
A+B_*=\sqrt{2+y^2},\qquad AB_*=\frac12,
\]
and \(-1/2\le y\le1/2\). The four sign arcs in the \(x,z\) coordinates join to form a simple closed tie curve.

For \(d=b_2-b_1\) at unit radius, the audited identities are
\[
d\cdot q=0,\qquad \|d\|=\sqrt3.
\]
These are model-specific identities; the constant segment length is also part of the established oloid geometry literature.

### A3. Segment-mode vector field and first integral

With spatial angular velocity \(\omega_s=\kappa R(rd)\),
\[
\dot q=-\kappa r(d\times q).
\]
For normalized time \(\tau=r\int\kappa(t)\,dt\),
\[
\frac{dq}{d\tau}=-d(q)\times q.
\]
The scalar coordinate satisfies
\[
\left(\frac{dy}{d\tau}\right)^2
=(1-4y^2)(2+y^2).
\]
The normalized orbit period is
\[
P=2\sqrt2\,K(-1/8),
\]
where \(K(m)=\int_0^{\pi/2}(1-m\sin^2\theta)^{-1/2}\,d\theta\) uses the parameter convention \(m\).

### A4. Segment-cycle holonomy

Under the exact spatial-twist and phase conventions recorded in FOUNDATIONS_AND_CONVENTIONS.md, one complete segment-stratum orbit returns the orientation to the identity in \(SO(3)\), while the continuous \(SU(2)\) lift ends at \(-I\). The translation displacement is
\[
\Delta p_\parallel=
\left(\frac{40\pi}{27},-\frac{8\pi\sqrt2}{27},0\right)
\]
for unit radius and the chosen initial phase/frame. The displacement scales linearly with radius.

This is a model-specific holonomy calculation. It is not a general result about every rolling body, nor a force-driven dynamics law.

## B. Instantaneous kinematic propositions

### B1. Segment no-slip compatibility

For a straight contact segment \(x(s)=x_0+sd\), simultaneous no-slip at its two endpoints requires
\[
\omega_s\times d=0.
\]
Conversely, if \(\omega_s\) is parallel to \(d\) and \(v_s=-\omega_s\times x_0\), then the no-slip residual vanishes at every point of the segment. This is a necessary-and-sufficient instantaneous twist condition for a nondegenerate straight segment. It does not determine the time evolution of \(\omega_s\).

### B2. Contact preservation on point modes

On a strict point mode, the contact translation lift
\[
\dot p=-\omega_s\times Rb_i(q)
\]
preserves the support-gap equation under the stated spatial convention and differentiability of the active support point. At ties, the proof must separately justify continuity and the chosen segment/junction rule.

## C. Endpoint-preserving homotopy result already in the branch

### C1. Winding-1/winding-3 pairwise theorem

For the specifically constructed based loops in the strict \(C_1\) point mode, with the fixed initial pose and support normal specified in BASELINE_HOMOTOPY_INDEPENDENT_PROOF_AUDIT_2026-12-08.md, the loops of fibre winding 1 and 3:
- have identical complete \(SE(3)\) endpoints;
- have the same continuous \(SU(2)\) terminal lift \(-I\);
- are homotopic through the stated prescribed-control hybrid no-slip contact paths;
- preserve the complete endpoints throughout the homotopy.

The construction uses a based orientation homotopy, relative transversality and Morse projection to obtain simple/fold isolated tie zeros, the corrected inverse-singular-density reparameterization that makes the twist zero at the actual tie preimages, continuous point-mode translation integration, and exact point-mode rectangle holonomies with endpoint-flat edge/concatenation reparameterizations to cancel the endpoint displacement.

**Consequence:** the integer fibre winding is not invariant under this particular hybrid equivalence.

**Limit:** this is one pairwise result. It is not a classification of all admissible paths, not a proof that every same-parity pair is homotopic, and not a global \(\mathbb Z_2\) theorem.

## D. Standard facts used but not claimed as new

1. \(\pi_1(SO(3))\cong\mathbb Z_2\).
2. \(SU(2)\to SO(3)\) is the standard two-sheeted covering and continuous paths have unique lifts after fixing an initial lift.
3. The unrestricted fixed-plane contact-pose manifold is homeomorphic/diffeomorphic to \(SO(3)\times\mathbb R^2\), hence has fundamental group \(\mathbb Z_2\).
4. Relative transversality and generic Morse projection are standard tools, subject to their hypotheses.
5. The segment lift's spherical holonomy follows from standard parallel-transport/solid-angle theory under the stated geometric identification.

These facts do not by themselves classify the constrained hybrid no-slip path space.

## E. Results explicitly not established

- A complete classification of \(\pi_0(\mathcal P_{\mathrm{hyb}}(g_0,g_1))\).
- Completeness of spinor parity for arbitrary hybrid paths.
- A deformation of every positive-duration segment interval into point-mode paths.
- A full theorem for globally \(C^1\) paths with common junction twists.
- A universal classification for arbitrary convex bodies.
- Force-driven reachability, frictional dynamics or impact laws.
- A new \(SU(2)\) connection uniquely selected by the oloid contact geometry.
- Any cryptographic hardness or security result.


## Equation-level proof ledger

The full source-by-source derivation index is in [EQUATION_BY_EQUATION_PROOF_LEDGER.md](EQUATION_BY_EQUATION_PROOF_LEDGER.md). It separates standard results, model-specific derivations, restricted theorems and open questions. The ledger is controlling for formula status; this catalogue remains a short summary.
