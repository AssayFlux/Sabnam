# Hybrid Path Classes and the Fundamental SU(2) Lift

**Branch:** \`Publication/Cryptographic-Capabilities/v0.1.1\`  
**Date:** 2026-12-07  
**Status:** exact endpoint-collision construction for the spinor lift; not a cryptographic candidate  
**Scope:** existing segment orbit, local grazing-switch geometry, point-contact no-slip law and standard SU(2) covering map

## 1. Result

The complete rigid pose endpoint in \(SE(3)\) does not determine the endpoint of a continuous fundamental \(SU(2)\) lift for the unrestricted hybrid path family.

An explicit construction gives two admissible hybrid paths with:
- exactly the same initial pose;
- exactly the same final \(SE(3)\) pose;
- different final signs in the fundamental spinor lift.

The distinction is the nontrivial element of
\[
\pi_1(SO(3))\cong\mathbb Z_2.
\]
It is a genuine path-class observable if a fundamental spinor lift is retained. It is **not** visible to the existing SABNAM adjoint/conjugation matrix transport, because
\[
(-U)X(-U)^\dagger=UXU^\dagger.
\]
Nor does this topological bit establish computational hardness, one-wayness or a cryptographic primitive.

## 2. A closed point-contact \(2\pi\) spin loop

Choose any fixed support direction \(q_*\) strictly inside one point-contact region, so \(\Delta(q_*)\ne0\). Let \(n\) be the fixed plane normal and choose \(R_*\) with \(R_*^Tn=q_*\). Keep the body support direction fixed by taking body angular velocity
\[
w=R^T\omega_s=q_*,
\qquad \omega_s=Rq_*=n
\]
at unit angular rate. Then
\[
\dot q_*=-q_*\times q_*=0,
\qquad R(\theta)=Z_n(\theta)R_*,
\quad 0\leq\theta\leq2\pi,
\]
where \(Z_n(\theta)\) is world rotation by \(\theta\) about \(n\). The active point generator \(b_*(q_*)\) is constant in body coordinates. Point no-slip gives
\[
\frac{dp}{d\theta}=-n\times Z_n(\theta)R_*b_*(q_*).
\]
Integrating over one full turn,
\[
\Delta p
=-n\times\int_0^{2\pi}Z_n(\theta)R_*b_*\,d\theta=0,
\]
because the integral of a vector rotated through a full circle is parallel to \(n\), and its cross product with \(n\) vanishes. Also \(R(2\pi)=R_*\) and the contact gap is preserved. Thus this is a closed pose loop entirely inside the same point-contact mode.

Its continuous fundamental spinor lift is
\[
u(\theta)=\left(\cos\frac\theta2,\,
n\sin\frac\theta2\right),
\]
so
\[
\boxed{u(2\pi)=-u(0).}
\]
The loop is the nontrivial generator of \(\pi_1(SO(3))\).

The regression test test_point_mode_two_pi_spin_loop_has_identity_pose_and_negative_spinor_lift checks the strict point-mode condition, zero full-cycle translation, identity SO(3) endpoint and negative spinor endpoint. The test test_existing_su2_lift_retains_sign_but_adjoint_transport_erases_it checks the existing direct lift API against the adjoint observable.

## 3. Attach the loop to the hybrid tie set

Let \(T_*\) be any point on the segment-contact tie stratum. The local grazing-switch result in [HYBRID_POINT_SEGMENT_SWITCHING_AUDIT.md](HYBRID_POINT_SEGMENT_SWITCHING_AUDIT.md) supplies a point-mode excursion \(Q\) from \(T_*\) to a nearby strict point-contact pose \(T_1\), with continuous pose and angular velocity at the transition. The reverse path \(Q^{-1}\) is also admissible because the prescribed no-slip kinematics are reversible.

At \(T_1\), perform the closed point-contact \(2\pi\) spin loop \(P\) from §2, then return along \(Q^{-1}\). The composite excursion
\[
E=Q\circ P\circ Q^{-1}
\]
has exactly identity pose endpoint. If \(\widetilde Q\) is the spinor lift of \(Q\), its spinor endpoint multiplier is
\[
\widetilde Q(-I)\widetilde Q^{-1}=-I,
\]
because \(-I\) is central in \(SU(2)\). Therefore \(E\) is a closed hybrid pose loop with nontrivial spinor class.

## 4. Two paths with identical complete \(SE(3)\) endpoints

Start at a tie pose \(T_0\), and let \(S\) denote one full segment-stratum orbit. The previously derived exact orbit result gives
\[
S(T_0)=(R_0,p_0+\Delta p_\parallel),
\qquad
\widetilde S=-I,
\]
where, in the reference frame,
\[
\Delta p_\parallel=
\left(\frac{40\pi}{27},-\frac{8\pi\sqrt2}{27},0\right).
\]

Compare:
\[
\mathcal P_A=S,\qquad
\mathcal P_B=S\circ E.
\]
Since \(E\) has identity pose endpoint,
\[
\boxed{\operatorname{End}_{SE(3)}(\mathcal P_A)
=\operatorname{End}_{SE(3)}(\mathcal P_B).}
\]
But their fundamental spinor multipliers differ:
\[
\boxed{\widetilde{\mathcal P}_A=-I,\qquad
\widetilde{\mathcal P}_B=(-I)(-I)=+I.}
\]
Thus the \(SE(3)\) endpoint does not determine the fundamental spinor path class for this hybrid path family.

## 5. What the existing SABNAM matrix transport sees

For the existing transport implementation, there are two distinct outputs to distinguish. The direct lift API (`su2_from_rotation_vector` and `compose_lifts` in `src/sabnam/transport.py`) retains the SU(2) element itself, including its sign. In contrast, the matrix observable API applies
\[
X\longmapsto UXU^\dagger,
\]
for which the two signs are indistinguishable:
\[
(-U)X(-U)^\dagger=UXU^\dagger.
\]
Thus the path class is already representable by the existing direct SU(2) lift, provided the lift itself is retained as part of the endpoint. It is erased if only the adjoint/conjugated matrix is retained. This is a representation/output distinction, not a new contact coupling.

This result sharpens the earlier one-orbit observation: for the isolated segment orbit, the translation determines the signed circuit count and hence its spinor sign. In the full hybrid family, a closed point-mode spin loop can change the spinor sheet without changing the \(SE(3)\) endpoint.

## 6. Cryptographic boundary and next gate

The surviving quantity is a single topological \(\mathbb Z_2\) class. The pose endpoint \(T\in SE(3)\) alone does not determine it. An augmented endpoint \((T,U)\) with the direct SU(2) lift does determine and explicitly reveal it; an endpoint that keeps only the adjoint matrix (UXU^\dagger) erases it. It is easy to generate by a \(2\pi\) point-mode spin loop and easy to track when the path is known. Thus omitting (U) gives an ambiguous pose map, while publishing (U) publishes the bit: neither is a hard inversion problem, secret/public boundary, scalable sampler, or security reduction.

**Decision:** positive mathematical path-class result; no cryptographic candidate is promoted. Stage 1's previous finite point-contact NO-GO remains intact. Stage 2 remains the prescribed-control kinematic model.

Next work:
1. characterize the finer homotopy relation when deformations are required to remain inside the prescribed no-slip control distribution, rather than merely in the full contact-pose manifold;
2. determine whether any physically justified gauge quotient identifies the two \(\mathbb Z_2\) classes;
3. verify a continuous SU(2) lift along the full hybrid point/segment trajectory, rather than only the exact closed-loop representatives;
4. keep the cryptographic decision at NO-GO unless a genuinely different scalable hard problem emerges.

No new formula, arbitrary coupling, hidden state or cryptographic claim has been introduced.


## 7. Topological classification of the contact-pose loop classes

For fixed plane normal \(n\), every contact pose satisfies
\[
n\cdot p+h^-_{B_r}(R^Tn)=0.
\]
Write \(u=\Pi_{n^\perp}p\in n^\perp\). Then
\[
(R,u)\longmapsto
\left(R,\ u-h^-_{B_r}(R^Tn)n\right)
\]
is a continuous bijection from \(SO(3)\times\mathbb R^2\) to the contact-pose set \(\mathcal C_n\), with continuous inverse \((R,p)\mapsto(R,\Pi_{n^\perp}p)\). Hence
\[
\mathcal C_n\cong SO(3)\times\mathbb R^2,
\qquad
\boxed{\pi_1(\mathcal C_n)\cong\mathbb Z_2.}
\]

The closed hybrid excursion \(E=Q\circ P\circ Q^{-1}\) constructed above is an admissible no-slip loop based on the tie stratum. The \(Q\) and \(Q^{-1}\) pieces cancel in the ordinary pose-space homotopy class, while \(P\) is a \(2\pi\) rotation in the point-contact fibre and represents the nontrivial generator. Thus both elements of \(\pi_1(\mathcal C_n)\) have admissible hybrid no-slip representatives: the constant loop and \(E\).

This classifies the ordinary topological pose-loop invariant. It does not classify the finer homotopy relation restricted to a particular control parametrization or impose a force-driven reachability theorem. For a fixed initial spinor lift, the endpoint sign of the SU(2) lift is precisely this \(\mathbb Z_2\) class.



## Superseding constrained-homotopy result (2026-12-07)

The full-hybrid constrained-homotopy question left open in this historical report is resolved by [FULL_HYBRID_CONSTRAINED_HOMOTOPY_CLASSIFICATION.md](FULL_HYBRID_CONSTRAINED_HOMOTOPY_CLASSIFICATION.md). The winding-1 and winding-3 loops are joined with fixed full pose endpoints under the documented piecewise-C1 hybrid model; only the Z2 spinor class survives globally.
