# SABNAM — Independent Derivation Audit: Pointwise Unilateral Speed Interval

**Date:** 2026-12-11  
**Audit branch:** `Audit/Unilateral-Speed-Proof-2026-12-11`  
**Base:** `Audit/Theorem-Originality-2026-12-11`  
**Scope:** Mathematical derivation and implementation audit of the pointwise endpoint-normal speed interval on the signed two-contact oloid branch.  
**Disposition:** The interval structure follows under the stated reduced-model assumptions. The current implementation is a numerical evaluator, not a symbolic proof; tolerance and edge-case handling need strengthening before describing its output as exact.

## 1. Executive finding

The claim

\[
N_i(\chi,u,G)=G A_i(\chi)+u^2B_i(\chi),\qquad i\in\{A,B\},
\]

has a valid structural derivation for the one-coordinate Lagrangian and rigid-body reaction reconstruction implemented in `src/sabnam/dynamics.py`, provided:

1. the positive metric \(g(\chi)\) and the signed contact frame are smooth at the coordinate under consideration;
2. the reduced potential is proportional to the constant gravitational acceleration \(G\);
3. the reduced equations have no velocity-linear or other dissipative terms;
4. the body twist is linear in \(u=\dot s\);
5. the Newton–Euler wrench is reconstructed using the declared constant mass and inertia tensor;
6. the two-point contact-wrench equations are compatible.

Under these assumptions, each normal reaction is affine in \(G\) and in \(u^2\), with no constant term. The simultaneous unilateral conditions therefore produce a closed interval in \(x=u^2\geq0\), or an empty set; taking square roots gives an interval in \(|u|\).

This is a useful model-specific feasibility characterization. It is not a new general theorem in mechanics: it is a consequence of a one-degree-of-freedom conservative Lagrangian, rigid-body kinematics, Newton–Euler balance and two-point wrench equilibrium. The potential contribution is an explicit diagnostic and a convenient reduction of the unilateral inequalities.

## 2. Derivation, not merely test-based inference

Write the reduced kinetic energy in arc coordinate \(s\) as

\[
T=\frac12\dot s^2=\frac12u^2,
\qquad
u=\dot s=g(\chi)\dot\chi,
\qquad g(\chi)>0.
\]

Let the gravitational potential be

\[
V(\chi;G)=G\,\bar V(\chi),
\]

where \(\bar V\) is independent of \(G\). The Euler–Lagrange equations in \((\chi,u)\) are

\[
\dot\chi=\frac{u}{g(\chi)},\qquad
\dot u=-\frac{G\bar V_\chi(\chi)}{g(\chi)}.
\]

Differentiating \(\dot\chi\) gives

\[
\ddot\chi
=\frac{\dot u}{g}-\frac{u^2g_\chi}{g^3}
=-G\frac{\bar V_\chi}{g^2}
-u^2\frac{g_\chi}{g^3}.
\]

Thus \(\dot\chi\) is linear in \(u\), and \(\ddot\chi\) is a sum of a term linear in \(G\) and a term linear in \(u^2\).

On the signed two-contact branch, the implemented body angular velocity has the form

\[
\omega_b=K(\chi)\dot\chi\,\hat d(\chi)
=\frac{K(\chi)}{g(\chi)}u\,\hat d(\chi).
\]

Differentiating with respect to time gives an angular acceleration consisting only of terms proportional to \(G\) or \(u^2\): derivatives of \(K/g\) and \(\hat d\) multiply \(\dot\chi^2\), while the \(\ddot\chi\) term supplies the same two contributions. There is no term independent of both \(G\) and \(u^2\).

The centre-of-mass acceleration reconstructed by differentiating the no-slip identity has the same structure. In particular, every term is built from \(\alpha_b\), \(\omega_b\), \(\dot r_A\), and the transport term; these are respectively linear in \(G\) plus \(u^2\), linear in \(u\), linear in \(u\), and bilinear products that are quadratic in \(u\). The gravitational force adds another term linear in \(G\). Hence the required force is of the form

\[
F_c=G\,F_G(\chi)+u^2F_2(\chi).
\]

The required torque

\[
\tau_c=I_b\alpha_b+\omega_b\times(I_b\omega_b)
\]

has the same form, since the gyroscopic term is quadratic in \(u\):

\[
\tau_c=G\,\tau_G(\chi)+u^2\tau_2(\chi).
\]

For the two endpoint forces, equilibrium is the linear system

\[
f_A+f_B=F_c,\qquad
r_A\times f_A+r_B\times f_B=\tau_c.
\]

Any fixed linear particular solution of this compatible system inherits the same decomposition. Its one-dimensional self-stress freedom is parallel to the contact segment \(d=r_B-r_A\). Because the contact segment lies in the support plane, \(n_b\cdot d=0\); adding or subtracting a multiple of \(d\) at the two endpoints does not change either normal component. Therefore the endpoint normal reactions themselves satisfy

\[
\boxed{N_i(\chi,u,G)=G A_i(\chi)+u^2B_i(\chi).}
\]

The coefficient functions can be extracted without fitting:

\[
A_i(\chi)=N_i(\chi,0,1),\qquad
B_i(\chi)=N_i(\chi,1,0).
\]

This extraction is valid because the decomposition has first been established analytically. Without that derivation, two sampled evaluations alone would not prove the claimed dependence.

## 3. Interval theorem and proof

**Proposition (pointwise two-contact unilateral speed set).** Fix \(\chi\), \(G\geq0\), and a mass/inertia model for which the reduced state and compatible endpoint reactions are defined. Suppose the endpoint reactions have the decomposition above. Define

\[
S_\chi(G)=\{v\geq0:
GA_A+v^2B_A\geq0,\;
GA_B+v^2B_B\geq0\}.
\]

Then \(S_\chi(G)\) is either empty or a closed interval in \([0,\infty)\), possibly unbounded.

**Proof.** Put \(x=v^2\). The map \(v\mapsto x\) is continuous and increasing on \([0,\infty)\). Each inequality \(GA_i+xB_i\geq0\) defines one of: all of \([0,\infty)\), the empty set, a closed lower ray, or a closed upper ray. The intersection of two such sets with \([0,\infty)\) is empty or a closed interval, possibly a singleton or an unbounded ray. Applying the increasing continuous map \(x\mapsto\sqrt{x}\) preserves this interval property. \(\square\)

The proposition is exact at the mathematical level. It is conditional on the existence/compatibility of the two-point wrench solution and on the conservative one-coordinate model. It says nothing about tangential friction feasibility, impacts, contact switching, or whether a time trajectory remains inside the pointwise interval.

## 4. Code-to-proof traceability

The implementation in `src/sabnam/dynamics.py` follows the coefficient-extraction construction:

- `gravity_state`: evaluates `oloid_extended_two_contact_reactions(chi, 0, ..., gravity=1)`;
- `speed_state`: evaluates `oloid_extended_two_contact_reactions(chi, 1, ..., gravity=0)`;
- `normal_per_gravity` stores the two normal components from the first state;
- `normal_per_speed_squared` stores the two normal components from the second state;
- the loop intersects the two scalar inequalities in \(x=u^2\);
- square roots convert the lower and upper bounds to absolute arc speed.

The reaction routine independently checks wrench compatibility and returns an infinite friction demand if either normal load is nonpositive. The speed-interval routine intentionally uses the normal components only; it is not a Coulomb-feasibility solver.

The test module `tests/test_oloid_extended_contact_branch.py` checks the decomposition at four \(\chi\) values, both mass models, one nonzero gravity value and four speeds. It also checks one finite upper-threshold example per mass model at \(\chi=\pi/2\). These tests are useful regression checks, but they are sampled tests rather than a proof for every \(\chi\), mass, radius, gravity and speed.

## 5. Implementation issues to resolve

The current routine should not be described as a fully exact numerical interval solver without addressing these details:

1. **Absolute tolerances.** It treats \(|B_i|\leq10^{-12}\) as zero and accepts certain negative base loads down to \(10^{-10}\). These fixed absolute tolerances are not scale-aware in mass, radius or force units.
2. **Near-crossing bounds.** It declares infeasibility only when \(x_{\min}>x_{\max}+10^{-10}\). If the lower bound exceeds the upper bound by less than this tolerance, it can return `feasible=True` with a reported minimum speed slightly greater than the maximum speed. This should be resolved explicitly: either reject any reversed interval beyond a scale-aware rounding tolerance, or collapse a numerically indistinguishable pair to one documented common endpoint.
3. **Near-zero normal load.** The unilateral set permits \(N_i=0\), but the Coulomb ratio is undefined or infinite unless the tangential force also vanishes. Keep this interval distinct from friction-feasible contact.
4. **Compatibility domain.** The coefficient extraction calls the wrench solver at two probe states. If the reduced state is incompatible at a coordinate, the function raises an arithmetic error; document this as outside the proposition's domain rather than silently returning an interval.
5. **No symbolic coefficient formulas.** The report defines \(A_i,B_i\) through reaction evaluations. A publication theorem should either give explicit closed forms in \(\chi\) for each mass model or provide a reproducible derivation showing the coefficient functions and their signs/zeros.
6. **Gravity scaling test.** Add a regression test at multiple positive gravity values, including \(G=0\), to verify the predicted scaling independently of the two coefficient probes.
7. **Boundary and degeneracy coverage.** Test all chart-edge representatives, both sides of the signed continuation, and parameter cases where a coefficient changes sign or approaches zero. Include synthetic near-degenerate coefficient tests for the interval-intersection routine itself.

## 6. What this does and does not establish

**Established conditionally:** for the stated conservative reduced model and compatible two-endpoint wrench reconstruction, the two normal loads are affine in gravity and quadratic in arc speed, and their simultaneous nonnegative set is an interval in absolute speed.

**Not established:** a closed-form classification of the interval over the full signed chart; universal unilateral feasibility; friction feasibility; continuous-time persistence; a contact-mode transition law; experimental agreement; or mathematical novelty relative to the general mechanics literature.

**Novelty verdict:** the interval proposition is a direct one-dimensional inequality consequence once the reaction decomposition is proved. Its possible contribution is the explicit oloid-specific coefficient calculation and the resulting diagnostic, not a new abstract interval theorem. A defensible paper should present it as a model-specific corollary and avoid calling it a new general theorem unless a stronger closed-form classification or independent structural result is obtained.

## 7. Safe next work

1. Keep this audit addendum separate from publication manuscripts.
2. Derive and simplify \(A_A(\chi),A_B(\chi),B_A(\chi),B_B(\chi)\) for both inertia models using symbolic algebra.
3. Verify those formulas independently against the implementation on dense, randomized states and at chart boundaries.
4. Refactor the interval intersection into a small separately tested scalar routine with scale-aware tolerances and explicit degenerate cases.
5. Add multiple-gravity and near-zero-coefficient tests.
6. Only after those steps, decide whether the oloid-specific coefficient classification is sufficiently substantial for a standalone mathematical result.

No source code, existing manuscript, Word file, publication candidate, or release file is modified by this audit addendum.
