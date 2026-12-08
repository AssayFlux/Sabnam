# Independent proof audit — winding-1 / winding-3 hybrid homotopy

**Controlled branch:** Theorem

**Series designation:** SABNAM Hybrid Path Classification Theorem III  
**Audit date:** 2026-12-08  
**Frozen constructive source:** Cryptographic Capabilities v0.1.1, blob 1b247154741c39e7772c08d6b02a410f44e6cde4  
**Status:** pairwise endpoint-preserving homotopy independently re-derived using the corrected inverse-singular-density tie-stopping reparameterization under the stated relative-transversality/Morse hypotheses; not a classification of all hybrid paths

## 1. Exact theorem scope

Fix the unit-radius oloid convex hull, plane normal \(n=e_3\), spatial no-slip convention, and contact pose \((R_0,p_0)\) with
\[
S(x,y,z)=(z,-y,x),\qquad R_0=S,\qquad q_0=R_0^Tn=e_1.
\]
The proper rotation \(S\) satisfies \(S^2=I\), \(\det S=1\), and exchanges the two generating circles. At \(q_0=e_1\),
\[
\Delta(q_0)=B-A-y=-1<0,
\]
so the support mode is strict \(C_1\). The unit-radius support minimum is \(-1\); choose \(p_0=n\), so the initial pose is in contact.

For \(k\in\mathbb Z\), let
\[
R_k(t)=Z_n(2\pi kt)R_0,\qquad 0\le t\le1.
\]
Then \(q_k(t)=e_1\) for all \(t\), so the loop stays in strict \(C_1\). Its active body support point is
\[
b_1(e_1)=(-1,-1/2,0),\qquad R_0b_1=(0,1/2,-1).
\]
The point no-slip law gives
\[
\dot p_k=-2\pi k\,n\times Z_n(2\pi kt)R_0b_1.
\]
The horizontal component is a full integer-turn rotation about \(n\), so its integral is zero. Explicitly,
\[
\dot p_k(t)=(\pi k\cos(2\pi kt),\pi k\sin(2\pi kt),0),
\]
and \(p_k(1)=p_0\). Also \(R_k(1)=R_0\). The continuous fundamental lift is
\[
U_k(t)=\exp(-i\pi kt\,n\cdot\sigma),\qquad U_k(1)=(-1)^kI.
\]
Thus \(k=1\) and \(k=3\) have identical complete pose endpoints and identical spinor endpoint \(-I\), while their strict point-mode fibre windings differ.

**Claim audited:** these two particular loops are homotopic through contact no-slip paths with the complete \(SE(3)\) endpoint fixed. The claim does not classify all admissible paths or all positive-duration segment excursions.

## 2. A smooth based orientation homotopy

Let
\[
Q(t)=(\cos2\pi t,0,0,\sin2\pi t)\in S^3,\quad
e_0=(1,0,0,0),\quad m=(0,1,0,0),
\]
and \(x_s(t)=(1-s)Q(t)+se_0\). Since \(x_s\perp m\), define
\[
Q_s(t)=
\frac{2x_s(t)+(\|x_s(t)\|^2-1)m}{\|x_s(t)\|^2+1}.
\]
The numerator has squared norm
\[
4\|x_s\|^2+(\|x_s\|^2-1)^2=(\|x_s\|^2+1)^2,
\]
so \(Q_s(t)\in S^3\). The boundary identities are
\[
Q_0(t)=Q(t),\quad Q_1(t)=e_0,\quad
Q_s(0)=Q_s(1)=e_0.
\]
Let \(\rho:S^3\to SO(3)\) be the standard unit-quaternion covering map. The smooth based homotopy
\[
H(s,t)=Z_n(2\pi t)\rho(Q_s(t))R_0
\]
has the exact boundary paths:
\[
H(0,t)=Z_n(2\pi t)Z_n(4\pi t)R_0
      =Z_n(6\pi t)R_0=R_3(t),
\]
because \(Q_0\) is a \(4\pi\) rotation about \(n\), and
\[
H(1,t)=Z_n(2\pi t)R_0=R_1(t).
\]
Also \(H(s,0)=H(s,1)=R_0\). Both \(s\)-boundary paths and both \(t\)-boundary edges lie in the strict \(C_1\) region, with \(\Delta=-1\); hence a boundary collar can be kept disjoint from the tie set.

This product construction avoids a seam from concatenating two loops and preserves the exact parameterizations of \(R_1\) and \(R_3\).

## 3. Tie set and generic isolated intersections

The tie set on \(S^2\) is the regular level \(\Delta(q)=0\). On it,
\[
\nabla_{S^2}\Delta=-d,\qquad \|d\|=\sqrt3,
\]
so it is a smooth embedded curve. The map \(R\mapsto R^Tn\) is a submersion; therefore
\[
\Sigma=\{R\in SO(3):\Delta(R^Tn)=0\}
\]
is a smooth embedded hypersurface.

By relative transversality, perturb \(H\) in the interior of the square while fixing its boundary collar, so that it is transverse to \(\Sigma\). Then
\[
M=H^{-1}(\Sigma)
\]
is a compact one-dimensional submanifold in the interior. A further arbitrarily small relative perturbation makes the projection \(s|_M:M\to[0,1]\) Morse. Each level \(M\cap(\{s\}\times[0,1])\) is finite, including at critical values, and no fixed-\(s\) path contains a positive-duration interval in \(\Sigma\). The critical values correspond to isolated fold/grazing contacts.

This is a standard relative transversality/Morse genericity step. It must be stated with the boundary collar fixed; it is not an assumption that arbitrary tie points support segment-flow continuations.

## 4. Correct tie-stopping reparameterization

**Correction notice.** An earlier version of this audit used the direct cumulative formula
\[
\eta_s(t)=C(s)^{-1}\int_0^t\varphi(H(s,u))\,du,\qquad \varphi|_\Sigma=0.
\]
That formula does not imply zero speed at the tie preimages of the composed path \(H(s,\eta_s(t))\). The zero set is pulled back by \(\eta_s\), so the original tie parameter and its preimage need not coincide. The formula has been withdrawn.

For the present winding-1/winding-3 homotopy, use the following corrected construction. Put
\[
f(s,u)=\Delta(H(s,u)^Tn),\qquad \Gamma=f^{-1}(0).
\]
The relative transversality construction makes \(\Gamma\) a compact smooth curve, and the Morse projection \((s,u)\mapsto s\) has only nondegenerate critical points. Consequently, each fixed-\(s\) zero of \(f(s,\cdot)\) is simple or a nondegenerate double zero. The boundary collars of \(H\) are strict point-mode, so \(\Gamma\) projects away from \(s=0,1\).

For \(0\le s\le1\), define the integrable singular weight
\[
w_s(u)=|f(s,u)|^{-1/4},\qquad
C(s)=\int_0^1w_s(u)\,du,
\]
and
\[
T_s(u)=C(s)^{-1}\int_0^u w_s(v)\,dv,\qquad
\eta_s=T_s^{-1}.
\]
At a simple zero, \(w_s\) has local order \(|u-u_0|^{-1/4}\); at a fold it has worst order \(|u-u_0|^{-1/2}\). Both are integrable. The family \(w_s\) is continuous in \(L^1\): near a simple zero this is translation continuity of \(|u|^{-1/4}\); near a fold use the parameterized Morse form \(a(s,u)(u^2-\lambda(s))\), split a small neighborhood from its complement, and use the uniform bound
\[
\int_{|u|\le\delta}|u^2-\lambda|^{-1/4}\,du\le C_0\sqrt{\delta}
\]
for small \(\lambda\). Thus \(C(s)\), \(T_s\), and the strictly increasing inverses \(\eta_s\) vary continuously. Inverse differentiation gives
\[
\eta_s'(t)=C(s)\,|f(s,\eta_s(t))|^{1/4},
\]
with the right side extended by zero at tie preimages. Hence \(\eta_s\) is \(C^1\), strictly increasing, fixes the endpoints, and its derivative vanishes exactly when \(H(s,\eta_s(t))\in\Sigma\).

To keep the exact boundary loops unchanged, choose a cutoff \(\chi(s)\) that is zero near \(s=0,1\), equals one wherever \(\Gamma\) projects, and changes only in the tie-free boundary collars. Set
\[
\eta_s^*(t)=(1-\chi(s))t+\chi(s)\eta_s(t).
\]
It is endpoint-fixing and strictly increasing. At every tie preimage, \(\chi=1\), so \((\eta_s^*)'=0\); near the boundary loops it is the identity.

Now set
\[
\widetilde R_s(t)=H(s,\eta_s^*(t)),\qquad
\widetilde p_s(t)=p_s(\eta_s^*(t)).
\]
The angular velocity is multiplied by \((\eta_s^*)'\) and is therefore zero at every tie. The original point-mode translation lift is Lipschitz with bounded one-sided velocities. At a tie preimage, \((\eta_s^*)'=0\), so the difference quotient for \(\widetilde p_s\) tends to zero and its one-sided derivatives also tend to zero. Thus \(\widetilde p_s\) is globally \(C^1\), and the instantaneous segment no-slip residual vanishes at every isolated tie. On strict point intervals the no-slip law is preserved by scalar reparameterization. The map is strictly increasing, so no positive-duration segment interval is created; both complete endpoint poses are preserved.

The detailed scalar counterexample to the withdrawn formula, fold-continuity argument, and inverse construction are recorded in [TIE_STOPPING_REPARAMETERIZATION_CORRECTION_2026-12-08.md](TIE_STOPPING_REPARAMETERIZATION_CORRECTION_2026-12-08.md).

**Disposition.** The tie-stopping repair is valid for this specific smooth relative-transverse/Morse homotopy with strict boundary collars. This does not yet provide a parameterized tie-stopping construction for arbitrary Theorem IV boundary paths.

## 5. Point-mode translation lift and contact preservation

For each fixed \(s\), let \(R_s(t)\) denote the generic orientation path. Away from the finite tie set, select the unique active support point \(b_i(q_s(t))\) and define
\[
\nu_s(t)=-\omega_s(t)\times R_s(t)b_i(q_s(t)),\qquad
p_s(t)=p_0+\int_0^t\nu_s(\tau)\,d\tau.
\]
On a strict point mode, the support function is differentiable and its gradient is the active minimizer \(b_i\). Since
\[
\dot q_s=-w_s\times q_s,
\]
the contact gap \(g=n\cdot p+h_B^-(q)\) obeys
\[
\dot g=n\cdot\dot p+b_i\cdot\dot q
=w_s\cdot(q_s\times b_i)-w_s\cdot(q_s\times b_i)=0.
\]
It starts at zero and is continuous across tie times, so it remains zero everywhere.

The support points lie in the compact generating circles and are uniformly bounded; \(\omega_s\) is bounded because the orientation homotopy is smooth on a compact square. Thus \(\nu_s\) is uniformly bounded. If \(s_j\to s\), then at every \(t\) outside the finite tie set of the limiting path, the active mode and support point converge. Dominated convergence gives
\[
\|\nu_{s_j}-\nu_s\|_{L^1([0,1])}\to0.
\]
Consequently the integrated translations converge uniformly in \(t\), and \((s,t)\mapsto p_s(t)\) is continuous. The tie-stopping reparameterization preserves this continuity.

Let \(D(s)=p_s(1)-p_0\). Since the orientation endpoint is \(R_0\) and the contact gap is zero,
\[
n\cdot D(s)=0.
\]
The boundary paths are the original closed loops, so \(D(0)=D(1)=0\). Continuity on compact \([0,1]\) makes \(D\) bounded.

## 6. Exact two-direction point-mode translation correction

The body symmetry \(S\) exchanges the two generating circles and satisfies \(\Delta(Sq)=-\Delta(q)\). Write \(\widetilde R=RS\). At the base pose \(R_0=S\), one has \(\widetilde R=I\). A strict transformed \(C_2\) point-mode loop is therefore an original strict \(C_1\) loop. Since \(S\) maps the active original \(C_1\) support point to the transformed \(C_2\) support point, the world contact point and no-slip translation formula are preserved.

Use the transformed local chart
\[
\widetilde R=R_z(c)R_x(a),\qquad b=0,\qquad
\widetilde q=(0,\sin a,\cos a).
\]
For \(|a|<0.1\),
\[
\widetilde\Delta=1-|\sin a|-\sin a>0,
\]
so the entire chart is strict transformed \(C_2\), hence original strict \(C_1\). The transformed active support point is
\[
\widetilde b_2=(0,1/2-\sin a,-\cos a).
\]
Direct substitution into \(\dot p=-\omega_s\times\widetilde R\widetilde b_2\) gives the horizontal one-form coefficients
\[
A_a=(1-\tfrac12\sin a)(\sin c,-\cos c),\qquad
A_c=\tfrac12\cos a(\cos c,\sin c).
\]
With
\[
\Phi(a,c)=\tfrac12\cos a(\sin c,-\cos c),
\]
one obtains
\[
\mathcal A=d\Phi+(\sin c,-\cos c)\,da.
\]
For the closed rectangle
\[
(0,0)\to(\alpha,0)\to(\alpha,\delta)
\to(0,\delta)\to(0,0),
\]
the exact potential integrates to zero, and
\[
H(\alpha,\delta)
=\alpha\bigl(u(0)-u(\delta)\bigr)
=\alpha(-\sin\delta,\cos\delta-1).
\]
The formula holds for signed \(\alpha\), with negative width represented by the reverse-oriented rectangle.

Choose \(\epsilon=0.04\), and define the *per-unit-width holonomy vectors*
\[
v_1:=(-\sin\epsilon,\cos\epsilon-1),\qquad
v_2:=(-\sin(2\epsilon),\cos(2\epsilon)-1).
\]
These are the coefficients in \(H(\alpha,\delta)=\alpha v(\delta)\), not claims that a width-one rectangle is contained in the local chart. Their determinant is
\[
\det[v_1\ v_2]=2\sin\epsilon(1-\cos\epsilon)>0.
\]
Thus \(v_1,v_2\) form a basis of \(n^\perp\). An actual rectangle of width \(w\) and height \(\epsilon\) has displacement \(w v_1\), and similarly for height \(2\epsilon\); all realized rectangles below are subdivided to have width strictly below \(0.1\). Write
\[
\begin{pmatrix}\alpha(s)\\\beta(s)\end{pmatrix}
=-[v_1\ v_2]^{-1}D(s).
\]
The coefficients are continuous and bounded. Choose one finite integer \(N\) so that
\[
|\alpha(s)|/N<0.1,\qquad|\beta(s)|/N<0.1
\]
for all \(s\). Append \(N\) rectangles of signed width \(\alpha(s)/N\) and height \(\epsilon\), then \(N\) rectangles of signed width \(\beta(s)/N\) and height \(2\epsilon\). Each returns to the same orientation; translation increments add because the one-form depends on orientation, not on the current translation. The total correction is
\[
N\frac{\alpha(s)}N v_1+N\frac{\beta(s)}N v_2=-D(s).
\]
At \(s=0,1\), both widths vanish. The corrected family has the same initial and final complete \(SE(3)\) pose for every \(s\).

**Global \(C^1\) concatenation detail:** reparameterize every edge of each correction rectangle by a smooth increasing edge parameter such as \(\sigma(u)=3u^2-2u^3\), whose derivative vanishes at both endpoints. Every rectangle vertex then has zero twist, without changing its line integral or holonomy. For homotopy parameters where a nonzero correction is appended, also pause the lifted base path at its terminal endpoint. Use an \(s\)-dependent endpoint-flat reparameterization that is the identity on the strict boundary collars \(s\approx0,1\) and has zero terminal derivative wherever correction rectangles are appended. Since the tie-stopped base path already has zero twist at each tie value, this additional scalar reparameterization preserves the tie condition. The correction loop and base path therefore join with matching zero twist.

**Boundary-path detail:** a zero-width rectangle is not literally a constant path: it reduces to a \(c\)-edge followed by the same edge in reverse. This retraced path has zero displacement because the \(a=0\) subchart is exact, with potential \(\Phi(0,c)=\tfrac12(\sin c,-\cos c)\). Contract it by replacing its height \(\delta\) with \(\lambda\delta\), \(0\le\lambda\le1\). This is a contact no-slip homotopy entirely inside the strict point-mode chart. Append these contractions as collars at \(s=0\) and \(s=1\); the resulting homotopy has the exact original loops as its boundary paths, not merely paths with the same endpoints.

## 7. Proof disposition and remaining boundaries

The pairwise winding-1/winding-3 theorem is independently supported by:
- an explicit based orientation homotopy;
- relative transversality and Morse projection giving finitely many isolated tie times;
- a tie-stopping reparameterization that enforces zero twist at every tie instant;
- point-mode no-slip translation integration with contact preservation and continuous dependence;
- two exact strict point-mode rectangle holonomies spanning the translation plane, with zero-width boundary retraces explicitly contracted;
- a bounded finite repetition scheme that cancels the endpoint translation exactly.

The original frozen proof contains the orientation homotopy, generic tie-crossing, translation-lift and endpoint-correction arguments. The tie-stopping reparameterization is an explicit strengthening added in this theorem-branch audit to remove ambiguity at isolated grazing ties. Frozen source files remain unchanged.

**Conclusion:** the specified winding-1 and winding-3 loops are homotopic through admissible no-slip contact paths with fixed complete pose endpoints under the stated prescribed-control hybrid model. This pairwise result disproves invariance of strict point-mode integer winding under that hybrid equivalence.

It does not classify every admissible path, prove that all full-hybrid classes are exactly \(\mathbb Z_2\), include positive-duration segment-flow intervals, establish a global \(C^1\) classification of all paths, or imply force-driven/frictional reachability. External expert review and an end-to-end constructive regression remain open.
