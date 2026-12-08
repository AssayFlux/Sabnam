# Restricted Hybrid Homotopy: Integer Winding Versus SU(2) Parity

**Branch:** \`Publication/Cryptographic-Capabilities/v0.1.1\`  
**Date:** 2026-12-07  
**Status:** exact result for a strict point-mode subfamily; full hybrid constrained-homotopy classification remains open  
**Scope:** original oloid support geometry and prescribed no-slip kinematics only; no formula, coupling, or state extension introduced

## 1. Executive decision

There are two different classification questions, and they have different answers.

1. **Unrestricted contact-pose homotopy:** for fixed endpoints, the complete pose path class is classified by the endpoint of the fundamental SU(2) lift. There are exactly two classes, because \(\mathcal C_n\cong SO(3)\times\mathbb R^2\) and \(\pi_1(\mathcal C_n)=\mathbb Z_2\).
2. **Homotopy constrained to remain in one strict point-contact mode:** the orientation domain has an integer fibre-winding invariant. It is strictly finer than SU(2) parity. In particular, one and three full fibre turns have identical complete pose endpoints and identical SU(2) lift endpoints, but different integer winding numbers.

The second result is a rigorous counterexample to treating endpoint plus spinor sheet as a complete invariant **inside the strict point-mode path space**. It is not yet a counterexample for the full hybrid admissible path space, because a proposed homotopy may leave the point-mode region, touch the tie stratum, and use segment-compatible intervals. Whether the no-slip constraints permit such a homotopy is still open.

**Best current classification:** retain the two-level statement. SU(2) parity is the complete ordinary contact-pose homotopy invariant; integer winding is a stronger invariant when the path and the entire homotopy are required to stay in a fixed strict point mode. Do not promote the integer to a global hybrid invariant until the tie-crossing problem is solved.

## 2. Strict point-mode orientation domain

Fix the plane normal \(n\), and write \(q=R^Tn=(x,y,z)\in S^2\). Let
\[
A=\sqrt{x^2+y^2},\qquad B=\sqrt{y^2+z^2},
\]
and use the existing support discriminator
\[
\Delta(q)=B-A-y.
\]
The strict \(C_1\) point-contact region is \(D_1=\{q\in S^2:\Delta(q)<0\}\).

Since \(B,A\geq0\), the inequality \(B<A+y\) requires \(A+y>0\). Squaring is then reversible:
\[
\begin{aligned}
\Delta<0
&\iff B<A+y\\
&\iff y^2+z^2<(A+y)^2\\
&\iff z^2<A^2+2Ay\\
&\iff 1<2A(A+y),
\end{aligned}
\]
where \(A^2+z^2=x^2+y^2+z^2=1\) was used in the last step.

The final inequality implies \(A>1/2\). Introduce cylindrical coordinates on the sphere,
\[
x=A\cos\phi,\qquad y=A\sin\phi,\qquad
A=\sqrt{1-z^2}.
\]
Then
\[
|z|<\frac{\sqrt3}{2},\qquad
\sin\phi>\frac{1}{2A^2}-1.
\]
For each allowed \(z\), this is one open interval of \(\phi\) centred at \(\pi/2\), whose width shrinks continuously to zero at the two limiting \(z\)-values. Thus \(D_1\) is an open disk (equivalently, an open 2-cell), not a region with a hidden angular hole.

## 3. Topology of the strict point-mode orientation set

The map
\[
\pi:SO(3)\longrightarrow S^2,\qquad \pi(R)=R^Tn
\]
is the standard circle bundle with fibre \(SO(2)\): fixing \(q\) leaves precisely rotations about the world normal \(n\). Restrict it to \(D_1\):
\[
E_1=\{R\in SO(3):\Delta(R^Tn)<0\}.
\]
Because \(D_1\) is contractible, this circle bundle is trivial over \(D_1\). Therefore
\[
E_1\cong D_1\times SO(2),
\qquad
\boxed{\pi_1(E_1)\cong\mathbb Z.}
\]
The integer is the winding number of the rotation in the \(SO(2)\) fibre. A homotopy whose every intermediate orientation remains in \(E_1\) cannot change this integer.

This is an exact topological statement about the strict \(C_1\) point-mode orientation domain. It does not assume a new SABNAM coordinate or a new physical state variable.

## 4. Exact no-slip loops with equal pose and equal spinor endpoints

Choose the strict point-mode direction already used by the regression suite:
\[
q_*=\left(\frac{\sqrt3}{2},0,\frac12\right),\qquad
\Delta(q_*)=\frac12-\frac{\sqrt3}{2}<0.
\]
Choose \(R_*\in SO(3)\) with \(R_*^Tn=q_*\). For any integer \(k\), define
\[
R_k(t)=Z_n(2\pi k t)R_*,\qquad 0\leq t\leq1.
\]
Then
\[
R_k(t)^Tn=q_*
\]
for all \(t\), so the entire path remains in the same strict \(C_1\) point-contact mode. Its spatial angular velocity is \(\omega_s=2\pi k n\).

Let \(b_*(q_*)\) be the active body support point. The existing point no-slip law gives
\[
\dot p_k(t)=-2\pi k\,n\times Z_n(2\pi kt)R_*b_*(q_*).
\]
The integral of a vector rotated through \(|k|\) complete turns about \(n\) is parallel to \(n\). Hence
\[
p_k(1)-p_k(0)
=-n\times\int_0^1 2\pi k\,Z_n(2\pi kt)R_*b_*\,dt=0.
\]
Also \(R_k(1)=R_*\). Thus every integer \(k\) gives a closed, strict point-mode, no-slip pose loop.

The continuous fundamental SU(2) lift is
\[
U_k(t)=\exp\!\left(-\frac{i}{2}(2\pi kt)n\cdot\sigma\right),
\qquad
\boxed{U_k(1)=(-1)^k I.}
\]
Consequently:
- \(k=1\) and \(k=3\) have the same complete \(SE(3)\) endpoint;
- they also have the same fundamental SU(2) endpoint, namely \(-I\);
- their winding numbers in \(E_1\) are respectively 1 and 3, so no homotopy entirely inside \(E_1\) can connect them.

This is a genuine positive result for the **strict point-mode constrained path space**. It is more information than the spinor parity, but only while the homotopy is constrained to remain in that mode domain.

## 5. Why this does not yet settle the full hybrid question

The full contact-pose manifold includes both point modes and the segment tie stratum. Its ordinary fundamental group is only
\[
\pi_1(\mathcal C_n)\cong\mathbb Z_2.
\]
The integer winding in \(E_1\) is not automatically defined when a path leaves \(E_1\). In particular, a homotopy might attempt to pass through \(\Delta=0\), where the support face changes to a segment and the admissible angular velocity must be parallel to the segment.

The necessary local switch condition is already known:
\[
\dot\Delta=w\cdot(q\times d),\qquad
w=\kappa d\ \text{on a segment interval}.
\]
It implies that a globally \(C^1\) switch is tangent/grazing at first order. It does not imply that every desired integer-winding change can be implemented by a global no-slip homotopy, nor does it rule such a homotopy out.

A valid full-hybrid homotopy must be a two-parameter family of paths \(T_s(t)\) such that, for every fixed \(s\):
1. \(T_s(t)\) is a continuous contact pose with the same fixed endpoints;
2. on every point interval, the original point no-slip law holds;
3. on every segment interval, the path stays on \(\Delta=0\) and the angular velocity is segment-compatible and tangent to the tie stratum;
4. all mode transitions obey the established continuity and regularity rules;
5. the SU(2) lift is the continuous lift from the same initial sheet.

An arbitrary homotopy in \(SO(3)\), or a numerical interpolation between two paths, is not enough: it can violate the no-slip distribution or the segment-stratum tangency condition.

**Unresolved full-hybrid question:** can the \(k=1\) and \(k=3\) loops above be joined by such a two-parameter admissible no-slip homotopy using tie-stratum excursions? No proof either way is currently available. The answer must not be inferred from ordinary \(\pi_1\), point-mode winding, or endpoint simulations alone.

## 6. Classification decision table

| Path / homotopy class | Complete pose endpoint | SU(2) endpoint | Additional invariant established |
|---|---|---|---|
| Unrestricted continuous contact-pose paths | Fixed | Fixed | No: the two ordinary classes are completely distinguished by the spinor sheet |
| Paths and homotopies restricted to strict \(C_1\) point mode | Fixed | Fixed | Yes: integer fibre winding \(k\) |
| Full hybrid no-slip paths, homotopies may cross the tie set | Fixed | Fixed | Unknown: whether the strict-mode integer survives tie-compatible homotopy remains open |

## 7. Verification and limits

A regression was added to check the parity alias:
- odd turns \(k=1,3,5\) give the same SU(2) endpoint \(-I\);
- even turns \(k=2,4\) give \(+I\);
- all paths keep the same strict support direction \(q_*\), so they remain in the same point-contact mode.

The analytic no-slip integral above proves zero net translation for every integer \(k\). Numerical midpoint integration is only a regression check; it is not the proof of closure. The topology proof in §§2–3 establishes the integer invariant in the strict point-mode domain.

The result does **not** establish:
- an integer invariant across point/segment hybrid switches;
- a force-driven or Coulomb-friction trajectory family;
- a secret, one-way function, hardness assumption, or security parameter;
- a post-quantum cryptographic capability.

## 8. Cryptographic decision

The finer integer winding is public and easy to compute from a path constrained to the strict point mode. The parity is also public and easy to compute from the fundamental lift. Neither provides a hard inversion problem.

For SABNAM's current cryptographic assessment, the best practice is:
- use pose endpoint plus SU(2) sheet as the complete invariant for unrestricted contact-pose homotopy;
- record integer fibre winding only when a strict point-mode restriction is explicitly part of the mathematical problem;
- do not claim that integer winding survives the full hybrid admissible homotopy until the tie-crossing problem is solved;
- keep Stage 1 internal NO-GO, Stage 2's prescribed-control kinematic scope, and Stage 3 hold unchanged.

No original mechanics formula was modified.


## Superseding full-hybrid result (2026-12-07)

The strict point-mode integer result in this report remains valid. Its former full-hybrid open question is now resolved: winding 1 and winding 3 are homotopic through admissible hybrid no-slip paths with the complete pose endpoint fixed throughout, under the existing piecewise-C1 switch convention. See [FULL_HYBRID_CONSTRAINED_HOMOTOPY_CLASSIFICATION.md](FULL_HYBRID_CONSTRAINED_HOMOTOPY_CLASSIFICATION.md). The integer is restricted-mode only; the full-hybrid class is Z2.
