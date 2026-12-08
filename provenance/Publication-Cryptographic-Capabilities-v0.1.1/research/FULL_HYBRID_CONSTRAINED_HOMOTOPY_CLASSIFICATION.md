# Full-Hybrid Constrained Homotopy: Corrected Piecewise-C1 Proof

**Date:** 2026-12-07  
**Status:** proved for the specific winding-1 versus winding-3 loop pair under the Stage 2 piecewise-C1 transversal-switch convention  
**Scope:** original support geometry and point no-slip law; no new mechanics formula, no positive-duration segment-flow assumption, and no force-driven dynamics claim

## 1. The precise theorem

Let \(n=e_3\), let
\[
S(x,y,z)=(z,-y,x),\qquad S\in SO(3),\quad S^2=I,
\]
and take the base orientation \(R_0=S\). Then \(q_0=R_0^Tn=e_1\), and the support discriminator is \(\Delta(q_0)=-1<0\). For each integer \(k\), define
\[
R_k(t)=Z_n(2\pi kt)R_0,\qquad 0\leq t\leq1.
\]
The support direction is constant, so each path stays in strict \(C_1\) point mode. The original point no-slip law gives zero net translation over every integer number of turns. Thus the corresponding pose loops \(\gamma_1,\gamma_3\) both begin and end at the same complete contact pose.

**Theorem.** Under the Stage 2 admissible-path definition—continuous pose, piecewise \(C^1\), no-slip on every open mode interval, and permission for an isolated transversal point-mode switch to have a one-sided velocity corner without a pose reset—the loops \(\gamma_1\) and \(\gamma_3\) are homotopic through admissible contact paths with the complete \(SE(3)\) endpoint fixed for every homotopy parameter.

The proof does not require a positive-duration segment interval. It crosses the tie surface at isolated times. At each such time the one-sided point-contact laws apply on their respective open intervals; the translational derivative may have a corner. This is exactly the piecewise-\(C^1\) transversal-switch convention stated in the Stage 2 model. It is not a globally \(C^1\) or force-driven trajectory theorem.

## 2. Explicit based orientation homotopy

The loop \(\gamma_3\) is the concatenation of one \(2\pi\) fibre turn and one \(4\pi\) bubble. The \(4\pi\) bubble has the unit-quaternion lift
\[
Q(t)=(\cos 2\pi t,0,0,\sin 2\pi t)\in S^3.
\]
Let \(e_0=(1,0,0,0)\), \(m=(0,1,0,0)\), and
\[
x_s(t)=(1-s)Q(t)+se_0.
\]
Define
\[
\boxed{
Q_s(t)=
\frac{2x_s(t)+(\|x_s(t)\|^2-1)m}
{\|x_s(t)\|^2+1}.
}
\]
Since \(x_s(t)\perp m\), \(Q_s(t)\in S^3\), and
\[
Q_0(t)=Q(t),\quad Q_1(t)=e_0,\quad
Q_s(0)=Q_s(1)=e_0.
\]
Project \(Q_s\) to \(SO(3)\) and left-compose with \(R_0\). Concatenating this family after the first \(2\pi\) turn gives a based orientation homotopy from \(\gamma_3\) to \(\gamma_1\) with a harmless final pause. A monotone endpoint-fixing reparameterization removes the pause. The orientation endpoints are \(R_0\) for every \(s\).

The boundary paths \(s=0,1\) lie strictly inside \(C_1\), with \(\Delta=-1\). A small collar of the two boundary paths is therefore tie-free.

## 3. Correct hybridization lemma: isolated transversal switches

The tie set
\[
\Sigma=\{R\in SO(3):\Delta(R^Tn)=0\}
\]
is a smooth embedded hypersurface. Indeed, the projection \(R\mapsto R^Tn\) is a submersion and, on the tie curve, the already-derived identity
\[
\nabla_q\Delta=-d,\qquad \|d\|=\sqrt3
\]
shows that zero is a regular value.

Perturb the interior of the based orientation homotopy, keeping its boundary collars fixed, so that it is transverse to \(\Sigma\). A further arbitrarily small relative perturbation makes the projection onto the homotopy parameter a Morse function on the one-dimensional preimage. Consequently:
- the tie preimage is a compact one-dimensional submanifold in the interior of the parameter square;
- every fixed-\(s\) path meets \(\Sigma\) at finitely many times;
- the number of crossings can change only at isolated fold parameters;
- no fixed-\(s\) path contains a positive-duration interval lying in \(\Sigma\).

This is the required global regularity statement. It follows from relative transversality and the Morse choice; it is not an assumption that an arbitrary tie crossing is a segment-flow orbit.

For each \(s\), write \(R_s(t)\) for the resulting piecewise-smooth orientation path and
\[
\omega_s(t)=\big(\partial_tR_s(t)R_s(t)^T\big)^\vee.
\]
On every open interval where \(\Delta(R_s(t)^Tn)<0\), let \(b_1\) be the unique \(C_1\) support point; where \(\Delta>0\), let \(b_2\) be the unique \(C_2\) support point. Define, away from the finite tie-time set,
\[
v_s(t)=-\omega_s(t)\times R_s(t)b_{\operatorname{sign}\Delta}.
\]
At isolated tie times the value assigned to \(v_s\) is immaterial to its integral. Set
\[
p_s(t)=p_0+\int_0^t v_s(\tau)\,d\tau.
\]

Then:
1. \(p_s\) is continuous and piecewise \(C^1\);
2. on every open point-mode interval it satisfies the original point no-slip law exactly;
3. the contact gap remains zero on each interval, and by continuity also at every switch;
4. at a transversal point-to-point switch, the two one-sided translational derivatives may differ, but the pose itself is continuous and no reset is applied;
5. at a fold/grazing parameter, the tie time is isolated and the same definition remains valid.

No segment-mode interval is inserted. The segment constraint \(\omega_s\times d=0\) applies to a positive-duration segment interval; there is none in this constructed family. This distinction is essential. If the model instead required a common differentiable pose velocity at every tie instant, transversal switches would be excluded and this proof would not apply.

## 4. Continuity of the lifted translation family

The support points \(b_1,b_2\) are bounded on the compact orientation domain, and \(\omega_s(t)\) is bounded on each of the finitely many smooth pieces. Thus \(v_s(t)\) is uniformly bounded.

If \(s_j\to s\), smooth dependence of \(R_s(t)\) gives convergence of the integrands at every \(t\) for which \(\Delta(R_s(t)^Tn)\ne0\). The exceptional tie-time set is finite, hence has measure zero. Dominated convergence gives
\[
\|v_{s_j}-v_s\|_{L^1([0,1])}\longrightarrow0.
\]
Therefore
\[
\sup_{t\in[0,1]}
\left\|\int_0^t(v_{s_j}(\tau)-v_s(\tau))\,d\tau\right\|
\leq\|v_{s_j}-v_s\|_{L^1}
\longrightarrow0.
\]
So \((s,t)\mapsto p_s(t)\) is continuous. The integrated path family is a genuine continuous homotopy of contact poses, not merely a separate endpoint construction for each \(s\).

Let
\[
D(s)=p_s(1)-p_0.
\]
Since \(R_s(1)=R_0\) and every path remains in contact, the contact-height equation implies \(n\cdot D(s)=0\). Hence \(D(s)\in n^\perp\). The boundary paths are the original closed point-mode loops, so
\[
D(0)=D(1)=0.
\]
The map \(D:[0,1]\to n^\perp\) is continuous and bounded.

## 5. Exact point-mode translation closure

The remaining endpoint error can be cancelled at \(R_0\) using the already-derived local rolling connection; no new connection is introduced.

The proper body symmetry \(S\) exchanges the two support branches:
\[
\Delta(Sq)=-\Delta(q).
\]
In the transformed orientation chart \(\widetilde R=RS\), the base orientation \(R_0=S\) becomes the identity. The original strict \(C_1\) region becomes the strict \(C_2\) chart in which the existing local connection is
\[
\mathcal A=d\Phi+u(c)\,da,\qquad
u(c)=\begin{pmatrix}\sin c\\-\cos c\end{pmatrix}.
\]
For the closed \(b=0\) rectangle
\[
(0,0)\to(\alpha,0)\to(\alpha,\delta)
\to(0,\delta)\to(0,0)
\]
in the \((a,c)\) chart, the exact potential term integrates to zero. The translation holonomy is
\[
\boxed{
H(\alpha,\delta)
=\alpha\,[u(0)-u(\delta)]
=\alpha\begin{pmatrix}-\sin\delta\\\cos\delta-1\end{pmatrix}.
}
\]
The formula is valid for signed \(\alpha\); negative \(\alpha\) is the reverse-oriented rectangle.

Fix \(0<\epsilon<0.05\) (take \(\epsilon=0.04\)) and define
\[
v_1=H(1,\epsilon)=(-\sin\epsilon,\cos\epsilon-1),
\]
\[
v_2=H(1,2\epsilon)=(-\sin2\epsilon,\cos2\epsilon-1).
\]
A direct calculation gives
\[
\boxed{\det[v_1\ v_2]=2\sin\epsilon(1-\cos\epsilon)>0.}
\]
Thus these two exact point-mode rectangle holonomies form a basis of the contact plane.

Write uniquely
\[
\begin{pmatrix}\alpha(s)\\\beta(s)\end{pmatrix}
=-[v_1\ v_2]^{-1}D(s).
\]
The coefficients are continuous and bounded. Choose one finite integer \(N\) such that
\[
|\alpha(s)|/N<0.1,\qquad |\beta(s)|/N<0.1
\quad\text{for all }s.
\]
Append \(N\) copies of the rectangle with signed width \(\alpha(s)/N\) and height \(\epsilon\), followed by \(N\) copies with signed width \(\beta(s)/N\) and height \(2\epsilon\). Their total displacement is exactly
\[
N\frac{\alpha(s)}N v_1+
N\frac{\beta(s)}N v_2=-D(s).
\]

Every correction rectangle stays in the local chart \(b=0\), \(|a|<0.1\), \(|c|\leq0.08<0.1\). In transformed coordinates,
\[
\widetilde q=\widetilde R^Tn=(0,\sin a,\cos a),
\]
so
\[
\widetilde\Delta
=1-|\sin a|-\sin a>0
\qquad(|a|<0.1).
\]
Thus every correction loop stays strictly in transformed \(C_2\), equivalently in original \(C_1\), and is an admissible point-mode no-slip loop. Each returns to the same orientation. Since \(D(0)=D(1)=0\), all correction widths vanish at the two homotopy boundaries.

After appending these correction loops, every intermediate path has exactly the same initial and final orientation and translation. The full \(SE(3)\) endpoint is fixed throughout the homotopy.

## 6. Conclusion and exact scope

The construction proves that \(\gamma_1\) and \(\gamma_3\) are homotopic through admissible piecewise-\(C^1\) hybrid contact paths with fixed complete pose endpoints. Therefore the integer fibre winding is **not** invariant under the Stage 2 transversal-switch convention, even though it remains a valid invariant when every intermediate path is confined to strict \(C_1\) point mode.

The continuous \(SU(2)\) lift endpoint is a necessary obstruction to any continuous orientation homotopy: the two loops have the same endpoint \(-I\), so no parity obstruction separates them. The explicit contraction above removes their two-turn difference.

This report proves the requested pairwise result. It does **not** claim that every possible pair of hybrid paths containing positive-duration segment intervals is classified by \(\mathbb Z_2\). It does not prove a globally \(C^1\) homotopy, a finite-duration segment-flow homotopy, or force-driven physical reachability. If any of those stronger requirements is adopted, a separate theorem is needed.

## 7. Cryptographic boundary

This is a positive kinematic/topological result only. The surviving spinor parity is public and efficiently tracked. The result supplies no secret, one-wayness, collision resistance, hardness assumption, scalable security parameter, or post-quantum capability. Stage 1 remains internal NO-GO; Stage 2 remains the prescribed-control kinematic model; Stage 3 remains on hold.

No original SABNAM mechanics formula was changed.
