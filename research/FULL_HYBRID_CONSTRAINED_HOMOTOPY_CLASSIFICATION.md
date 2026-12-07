# Full Hybrid Homotopy: Constructive Classification and Exact Translation Closure

**Branch:** Publication/Cryptographic-Capabilities/v0.1.1  
**Date:** 2026-12-07  
**Status:** constructive positive result within the stated ideal prescribed-control, piecewise-\(C^1\) hybrid model  
**Scope:** original oloid support geometry and original point/segment no-slip laws; no replacement formula, added state, arbitrary coupling, or security parameter

## 1. Main result

Let \(\gamma_k\) denote the strict \(C_1\) point-mode loop with \(k\) full rotations in the \(SO(2)\) fibre. For odd \(k\), its complete \(SE(3)\) endpoint is the initial pose and its continuous fundamental spinor lift ends at \(-I\).

The previous restricted-mode audit proved that \(\gamma_1\) and \(\gamma_3\) are not homotopic if every intermediate orientation must remain in the strict \(C_1\) region. This report resolves the full-hybrid question:

> **The loops \(\gamma_1\) and \(\gamma_3\) are homotopic through admissible point/segment no-slip paths with the complete \(SE(3)\) endpoints fixed for every homotopy parameter**, provided the hybrid path class is the existing piecewise-\(C^1\) prescribed-control model, which permits velocity corners at switches and the already-derived grazing creation/removal of segment intervals.

The proof has two independent parts:
1. a based \(4\pi\) orientation loop contracts in \(SU(2)\cong S^3\), and its contraction can be represented by admissible hybrid paths using the nonvanishing segment flow on the tie set;
2. any intermediate planar translation error can be cancelled **exactly** by strict point-mode rectangle loops. Their two independent holonomy vectors are derived below.

Therefore the strict point-mode integer winding is **not** a full-hybrid invariant. For based closed contact-pose paths at an interior point-mode pose, the full-hybrid constrained path-homotopy classes in this model are exactly the two ordinary classes \(\mathbb Z_2\), distinguished by the continuous \(SU(2)\) lift endpoint.

This is a mechanics/topology theorem under the stated kinematic path model. It is not a cryptographic hardness result.

## 2. Put the two loops in a convenient, symmetry-equivalent chart

Take the world plane normal \(n=e_3\), and use the proper half-turn
\[
S(x,y,z)=(z,-y,x),\qquad S^T=S,\quad S^2=I,\quad\det S=1.
\]
The existing support discriminator obeys
\[
\Delta(Sq)=-\Delta(q).
\]
Thus \(S\) exchanges the strict \(C_1\) and \(C_2\) support regions.

Choose the base orientation \(R_0=S\). Then
\[
q_0=R_0^Tn=e_1=(1,0,0),\qquad \Delta(q_0)=-1<0.
\]
For \(k\in\mathbb Z\), set
\[
R_k(t)=Z_n(2\pi kt)S,\quad 0\le t\le1.
\]
The support direction remains \(q_0\), so the path stays strictly in \(C_1\). In the symmetry-transformed chart
\[
\widetilde R=RS,
\]
this is simply \(\widetilde R_k(t)=Z_n(2\pi kt)\), with \(\widetilde q=e_3\) in strict \(C_2\) mode.

The support point is fixed in body coordinates. Its world position rotates about \(n\), so the point no-slip integral over an integer number of complete turns vanishes:
\[
R_k(1)=R_0,\qquad p_k(1)-p_k(0)=0.
\]
The fundamental lift is
\[
U_k(1)=(-1)^kI.
\]
Hence \(k=1\) and \(k=3\) have identical complete pose endpoints and identical lift endpoint \(-I\).

The earlier representative used \(q_*=(\sqrt3/2,0,1/2)\). This does not restrict the result: the strict \(C_1\) base region is connected. A point-mode path \(Q\) from that base orientation to \(R_0\), followed by the \(R_0\)-based loop and \(Q^{-1}\), is a strict-mode change-of-basepoint representative. The path \(Q\) and its exact reverse cancel their translations. Since both representatives have the same integer fibre winding, they are homotopic inside the strict point-mode orientation domain; the exact translation-correction construction in §5 closes that homotopy as well.

## 3. Explicit based contraction of the \(4\pi\) bubble

The \(k=3\) loop is homotopic, by reparameterizing the same fibre circle, to the concatenation of the \(k=1\) loop and a \(k=2\) bubble. It is therefore enough to contract the \(4\pi\) bubble while keeping its base orientation fixed.

Use unit-quaternion coordinates in \(\mathbb R^4\). The lift of the \(4\pi\) rotation is
\[
Q(t)=(\cos 2\pi t,\,0,\,0,\,\sin 2\pi t).
\]
Let \(e_0=(1,0,0,0)\) and choose the unit vector \(m=(0,1,0,0)\), orthogonal to the whole loop. The loop lies in the stereographic chart \(S^3\setminus\{m\}\). Define
\[
x_s(t)=(1-s)Q(t)+s e_0,
\]
and use the inverse stereographic map
\[
\boxed{
Q_s(t)=
\frac{2x_s(t)+(\|x_s(t)\|^2-1)m}
{\|x_s(t)\|^2+1}.
}
\]
Because \(x_s(t)\perp m\), this lies on \(S^3\). It satisfies
\[
Q_0(t)=Q(t),\qquad Q_1(t)=e_0,\qquad
Q_s(0)=Q_s(1)=e_0\quad\text{for every }s.
\]
This is an explicit based contraction in \(SU(2)\), hence in \(SO(3)\). Concatenating it after the \(k=1\) loop gives an orientation homotopy from \(k=3\) to \(k=1\) with the same initial and final orientation.

This orientation homotopy is not automatically a no-slip hybrid homotopy: its generic slices may cross the support tie surface at inadmissible angular velocities. The next lemma resolves that issue.

## 4. Hybridization lemma for an orientation homotopy

Let
\[
\Sigma=\{R\in SO(3):\Delta(R^Tn)=0\}
\]
be the tie surface. It is the lift of the closed tie curve to the \(SO(2)\) fibre. On \(\Sigma\), the segment direction \(d\) is smooth, nonzero, and tangent to the tie curve, with \(\|d\|=\sqrt3\). The segment-compatible orientation field is
\[
\dot R=R\widehat{\kappa d}.
\]
Its flow is tangent to \(\Sigma\), and both signs of \(\kappa\) are allowed.

**Lemma.** Under the established hybrid regularity convention—arbitrary piecewise-\(C^1\) point-mode arcs, segment arcs following this field, continuous pose, velocity corners at transversal switches, and the proved local grazing switches—a smooth based homotopy of orientation loops can be replaced, relative to its endpoint loops, by a continuous family of admissible hybrid orientation paths.

**Construction / proof.**

1. Perturb the interior of the homotopy relative to its two endpoint loops so that its intersection with \(\Sigma\) is generic. The preimage of \(\Sigma\) is then a compact one-dimensional set; regular slices have finitely many isolated tie crossings, and the exceptional parameter values are isolated fold/grazing events.
2. At a regular crossing, follow the incoming point-mode path to a tie point \(A\), switch with an allowed velocity corner to the segment field, follow a short segment-flow arc \(A\mapsto B\), then switch to a point-mode path on the outgoing side. The outgoing point path can be joined to the original path inside that open side. The segment interval is exactly on \(\Delta=0\) and has \(w=\kappa d\); no arbitrary boundary interpolation is used.
3. At a fold where a pair of crossings is created or removed, choose local coordinates \((u,v,\Delta)\) near the tie surface, with \(u\) tangent to the segment field. The local model can be arranged as
   \[
   u=\kappa(t-t_0),\quad v=0,\quad
   \Delta=(s-s_0)+(t-t_0)^2.
   \]
   At the fold, the limiting angular velocity is segment-compatible \(w=\kappa d\). The transverse second derivative is the grazing direction already established by
   \[
   \dot\Delta=w\cdot(q\times d),\qquad
   \|q\times d\|^2=3.
   \]
   The segment interval length tends continuously to zero at the fold. The local second-order control derivative selects either point side, as proved in the switching audit.
4. These local replacements are made in disjoint small neighborhoods of the finitely many regular crossings and fold events. They preserve the endpoints and the ordinary orientation homotopy class. The resulting family is continuous in \(s\), piecewise \(C^1\) in path time, and obeys the point or segment angular-velocity rule on every interval.

This proves the needed hybridization statement for the prescribed-control path category. It does not assert globally \(C^1\) angular velocity at transversal switches; that stronger convention would exclude the velocity-corner construction and is not the Stage 2 path convention.

## 5. Exact translation correction: two point-mode rectangles span the plane

After hybridizing the orientation homotopy, integrate the original no-slip law along each slice. Its endpoint translation error \(D(s)\) lies in \(n^\perp\), because the contact-height constraint fixes the normal component once the orientation endpoints agree. It is continuous in \(s\), bounded on the compact parameter interval, and satisfies
\[
D(0)=D(1)=0
\]
because the endpoint loops are already closed.

We now construct strict point-mode loops at \(R_0=S\) whose exact translation holonomies span all of \(n^\perp\).

Under the proper symmetry \(\widetilde R=RS\), the basepoint becomes \(\widetilde R=I\), and the original strict \(C_1\) chart becomes the verified strict \(C_2\) chart. The independently derived local connection is
\[
\mathcal A=d\Phi+u(c)\,da,\qquad
u(c)=\begin{pmatrix}\sin c\\-\cos c\end{pmatrix}.
\]
For the closed rectangle in the \((a,c)\)-plane
\[
(0,0)\to(\alpha,0)\to(\alpha,\delta)
\to(0,\delta)\to(0,0),\qquad b=0,
\]
the exact potential term integrates to zero, giving
\[
\boxed{
\Delta p(\alpha,\delta)
=\alpha\,[u(0)-u(\delta)]
=\alpha
\begin{pmatrix}
-\sin\delta\\
\cos\delta-1
\end{pmatrix}.
}
\]
This is the exact rectangle holonomy from the existing rolling-connection audit, not a new connection.

Choose a fixed \(0<\epsilon<0.05\), for example \(\epsilon=0.04\), and define
\[
v_1=u(0)-u(\epsilon),\qquad
v_2=u(0)-u(2\epsilon).
\]
Explicitly,
\[
v_1=(-\sin\epsilon,\cos\epsilon-1),\quad
v_2=(-\sin2\epsilon,\cos2\epsilon-1).
\]
Their determinant is
\[
\boxed{\det[v_1\ v_2]=2\sin\epsilon(1-\cos\epsilon)>0.}
\]
Thus \(v_1,v_2\) form an exact basis of the contact plane.

For any required correction vector \(-D(s)\), solve uniquely
\[
\begin{pmatrix}\alpha(s)\\\beta(s)\end{pmatrix}
=-[v_1\ v_2]^{-1}D(s).
\]
The functions \(\alpha,\beta\) are continuous and bounded. Choose one finite integer \(N\) large enough that
\[
|\alpha(s)|/N<0.1,\qquad
|\beta(s)|/N<0.1
\]
for all \(s\). Append:
- \(N\) copies of the rectangle \(\Gamma_{\alpha(s)/N,\epsilon}\);
- \(N\) copies of the rectangle \(\Gamma_{\beta(s)/N,2\epsilon}\).

If either coefficient is negative, traverse the corresponding rectangle in the reverse direction; if it is zero, use the constant path. This is the signed version of the existing positive-side-length rectangle formula. The change-of-basepoint path \(Q\) transports these local correctors to the original base pose as \(Q\circ\Gamma\circ Q^{-1}\); the forward and reverse pieces cancel their own translations, leaving the same exact correction vector.

Every rectangle stays in the certified local chart (\(b=0\), \(|a|<0.1\), \(|c|\le 2\epsilon<0.1\)); by the symmetry it stays strictly in original \(C_1\) mode. Every rectangle returns to the same orientation. Their total translation is exactly
\[
N\frac{\alpha(s)}N v_1+
N\frac{\beta(s)}N v_2=-D(s).
\]
No approximation, limiting argument, or numerical shooting is involved. Since \(D(0)=D(1)=0\), all correction rectangles shrink to constant paths at both homotopy endpoints. They do not alter the endpoint loops or their spinor sheet.

Consequently, after appending these correction loops, every intermediate path has both the same orientation endpoint and the same translation endpoint. The full \(SE(3)\) endpoints are fixed throughout the hybrid homotopy.

## 6. Classification conclusion

The strict point-mode space has \(\pi_1\cong\mathbb Z\), and the integer winding remains invariant if the homotopy is confined to that space.

The full hybrid path space is different. The explicit \(4\pi\) contraction, hybridization lemma, and exact translation correctors show that the difference of two fibre turns can be removed while preserving all prescribed hybrid no-slip constraints and the complete pose endpoints. Therefore:
\[
\boxed{
\text{full hybrid constrained path classes}
\;\cong\;\mathbb Z_2,
}
\]
with the two classes distinguished by the endpoint of the continuous \(SU(2)\) lift.

In particular, \(k=1\) and \(k=3\) are in the same full-hybrid constrained class. The strict-mode integer is a genuine restricted-domain invariant, but it does **not** survive the allowed tie-stratum hybrid homotopies.

## 7. Verification plan and evidence boundary

The new regression tests check the exact algebraic ingredients:
- the stereographic \(SU(2)\) contraction is unit norm and keeps its basepoint fixed;
- the two translation-correction vectors have the stated nonzero determinant;
- the rectangle holonomy is linear in its \(a\)-edge length and matches the existing exact formula;
- the proper symmetry maps the C1 base chart to the certified C2 chart.

These tests verify formulas and implementation-level identities. The hybridization lemma is a geometric existence argument based on generic relative perturbation plus the already-derived local switch/grazing rules; it is not a force-driven dynamics theorem. External specialist review remains desirable.

## 8. Scope and cryptographic decision

This result is positive mathematics: the full hybrid constrained path classification is now settled within the declared prescribed-control, piecewise-\(C^1\) model. It does not add a secret or hard-to-compute quantity. The surviving \(\mathbb Z_2\) class is public and efficiently computed from the continuous spinor lift.

Accordingly:
- retain the strict-mode \(\mathbb Z\) result as a restricted-domain theorem;
- use \(\mathbb Z_2\) for the full hybrid constrained homotopy classification under the stated switch convention;
- keep the existing Stage 1 cryptographic NO-GO and Stage 2 BLOCKED decisions unchanged;
- make no one-wayness, collision-resistance, primitive, or post-quantum claim.

No original SABNAM formula was replaced or modified.
