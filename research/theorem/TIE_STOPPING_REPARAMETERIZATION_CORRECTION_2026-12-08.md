# Tie-stopping reparameterization: error, correction and proof conditions

**Series:** SABNAM Hybrid Path Classification Theorem III–IV  
**Date:** 2026-12-08  
**Status:** The earlier direct-cumulative formula is withdrawn. A corrected inverse-singular-density construction is proved under the stated simple/fold-zero hypotheses.

## 1. The error in the earlier formula

The earlier audit used
\[
C(s)=\int_0^1\varphi(H(s,u))\,du,\qquad
\eta_s(t)=C(s)^{-1}\int_0^t\varphi(H(s,u))\,du,
\]
with \(\varphi=0\) on the tie hypersurface, and then replaced \(H(s,t)\) by \(H(s,\eta_s(t))\).

This does **not** imply zero velocity at the ties of the reparameterized path. The ties of \(H(s,\eta_s(t))\) occur when \(\eta_s(t)=u_0\), where \(H(s,u_0)\) is tied; they need not occur at \(t=u_0\). The derivative \(\eta_s'(t)\) is therefore not guaranteed to vanish at the preimage of a tie.

A scalar counterexample makes the defect explicit. Let \(f(u)=u-\tfrac13\) and \(\varphi(u)=f(u)^2\). Then
\[
C=\int_0^1(u-\tfrac13)^2du=\tfrac19,\qquad
\eta(t)=3(t-\tfrac13)^3+\tfrac19.
\]
Although \(\eta'(\tfrac13)=0\), the reparameterized path \(f(\eta(t))\) reaches its tie at the unique \(t_*\) satisfying \(\eta(t_*)=\tfrac13\), namely
\[
t_*=\tfrac13+\tfrac{\sqrt[3]2}{3}.
\]
At that actual tie preimage, \(\eta'(t_*)>0\). The earlier zero-twist conclusion was therefore unsupported. That formula is withdrawn and must not be cited as a valid regularity repair.

## 2. Hypotheses for the corrected family construction

Let \(H:[0,1]^2\to SO(3)\) be a sufficiently smooth based orientation homotopy and define
\[
f(s,u)=\Delta(H(s,u)^Tn),\qquad
\Gamma=f^{-1}(0).
\]
Assume:

1. \(H\) is transverse to the tie hypersurface \(\Sigma\), so \(\Gamma\) is a compact one-dimensional submanifold;
2. the projection \(\pi:\Gamma\to[0,1]\), \(\pi(s,u)=s\), is Morse;
3. a boundary collar in the homotopy parameter \(s\) is tie-free (as in the winding-1/winding-3 construction).

At a regular point of \(\pi\), the zero of \(u\mapsto f(s,u)\) is simple. At a Morse critical point of \(\pi\), it is a nondegenerate double zero. Thus every fixed-\(s\) tie set is finite and every zero has order one or two. The tie-free boundary collar keeps the original boundary paths unchanged.

## 3. Correct inverse-singular-density reparameterization

For each \(s\), set
\[
w_s(u)=|f(s,u)|^{-1/4}
\]
away from the finite zero set, with the value at a zero understood as an integrable singularity. Define
\[
C(s)=\int_0^1w_s(u)\,du,\qquad
T_s(u)=\frac1{C(s)}\int_0^u w_s(v)\,dv,
\qquad
\eta_s=T_s^{-1}.
\]
Because the largest zero order is two, the worst local singularity is \(|u-u_0|^{-1/2}\), which is integrable. The map \(T_s\) is continuous and strictly increasing from \([0,1]\) onto itself, so its inverse exists.

At every point where \(f(s,\eta_s(t))\ne0\), inverse differentiation gives
\[
\eta_s'(t)=C(s)\,|f(s,\eta_s(t))|^{1/4}.
\]
The right side extends continuously by zero at every tie preimage. Consequently \(\eta_s\) is \(C^1\), strictly increasing, fixes 0 and 1, and
\[
\eta_s'(t)=0
\quad\text{whenever}\quad
H(s,\eta_s(t))\in\Sigma.
\]
This is the required condition: the derivative vanishes at the tie of the **composed** path, not merely at the old parameter value.

### Continuity through folds

At a simple zero, the parameterized implicit-function theorem gives the local form
\[
f(s,u)=a(s,u)(u-\tau(s)),
\]
with \(a\) bounded away from zero. The family \(|f|^{-1/4}\) is locally \(L^1\)-continuous because translations of \(|u|^{-1/4}\) are continuous in \(L^1_{\rm loc}\).

At a Morse fold, the parameterized Morse lemma gives
\[
f(s,u)=a(s,u)(u^2-\lambda(s))
\]
in local coordinates, with \(a\) smooth and bounded away from zero. The singular factor is \(|u^2-\lambda|^{-1/4}\). Its integral over \(|u|\le\delta\) is bounded uniformly for small \(\lambda\) by \(C\sqrt{\delta}\); away from that neighborhood the integrand varies uniformly continuously. Splitting into these two regions proves \(L^1\)-continuity as the two simple zeros merge into the double zero and disappear. A finite cover of the compact zero set therefore gives \(w_s\to w_{s_0}\) in \(L^1\), hence \(C(s)\) and \(T_s\) vary continuously. Since each \(T_s\) is strictly increasing, their inverses \(\eta_s\) vary uniformly continuously. The displayed formula for \(\eta_s'\) then gives joint continuity of \((s,t)\mapsto\eta_s'(t)\).

## 4. Keeping the exact boundary paths

The singular-density inverse need not be the identity on a tie-free boundary collar. Choose a continuous (or smooth) cutoff \(\chi(s)\) that is zero near \(s=0,1\), equals one wherever \(\Gamma\) projects, and changes only inside the tie-free collar. Set
\[
\eta_s^*(t)=(1-\chi(s))t+\chi(s)\eta_s(t).
\]
This is an endpoint-fixing increasing \(C^1\) map. On the transition region there are no ties, so the identity term causes no problem. At every tie preimage \(\chi=1\), hence \((\eta_s^*)'=0\). Near \(s=0,1\), \(\eta_s^*(t)=t\), so the original boundary loops are unchanged exactly.

## 5. Regularity of the lifted pose path

Replace the orientation family by
\[
\widetilde R_s(t)=H(s,\eta_s^*(t)).
\]
Its spatial angular velocity is multiplied by \((\eta_s^*)'(t)\), so it is zero at every tie instant.

The original point-mode translation lift \(p_s\) is Lipschitz, with bounded one-sided velocities at the finitely many tie times. Set
\[
\widetilde p_s(t)=p_s(\eta_s^*(t)).
\]
At a tie preimage, \((\eta_s^*)'=0\). Therefore
\[
\widetilde p_s'(t)=0
\]
there: the difference quotient is bounded by the Lipschitz constant times
\(|\eta_s^*(t+h)-\eta_s^*(t)|/|h|\to0\). The one-sided derivatives also tend to zero. Thus \(\widetilde p_s\) is globally \(C^1\), and the instantaneous segment no-slip residual vanishes at every tie. On strict point intervals, no-slip is preserved by scalar time reparameterization. The reparameterization is strictly increasing, so it creates no positive-duration segment interval and preserves both complete endpoint poses.

## 6. Scope and disposition

- The direct cumulative formula in §1 is invalid for the claimed composed-path conclusion.
- The inverse-singular-density formula in §§2–5 repairs the tie-stopping step for a smooth relative-transverse homotopy with Morse tie projection, simple/fold zeros, and tie-free boundary collars.
- The repair is applied in the winding-1/winding-3 proof audit, which records the relative-transversality/Morse hypotheses, strict boundary collars, translation lift, and endpoint correction. Final independent specialist review remains advisable.
- It does not yet solve the more general Theorem IV problem with arbitrary boundary paths that may themselves contain isolated tie times or positive-duration segment intervals.
- This document is a correction and proof obligation record, not a novelty claim.
