# Full-Hybrid Constrained Homotopy: Endpoint-Closure Audit

**Branch:** `Publication/Cryptographic-Capabilities/v0.1.1`  
**Date:** 2026-12-07  
**Status:** strict point-mode integer invariant proved; full hybrid question remains unresolved after the endpoint-closure audit  
**Scope:** original oloid support geometry and prescribed no-slip kinematics; no replacement formula, added state, or invented coupling

## 1. Question and decision

Let (gamma_1) and (gamma_3) be the strict (C_1) point-mode loops with one and three fibre turns constructed in [RESTRICTED_HYBRID_HOMOTOPY_AUDIT.md](RESTRICTED_HYBRID_HOMOTOPY_AUDIT.md). They have:
- the same complete initial and final (SE(3)) pose;
- the same fundamental (SU(2)) lift endpoint (-I);
- different strict point-mode fibre winding numbers, 1 and 3.

The strict point-mode topology proves that no homotopy confined to that mode can connect them. The question is whether they can be connected by a **full hybrid admissible no-slip homotopy** that uses the segment tie stratum.

**Decision: still open.** This audit sharpens the exact conditions a proof or counterexample must satisfy. It does not establish either existence or impossibility of the required homotopy. In particular, ordinary (pi_1(SO(3))=mathbb Z_2) is not an existence theorem for a homotopy obeying the hybrid no-slip constraints.

## 2. Why orientation topology alone is insufficient

Write a candidate homotopy as (T_s(t)=(R_s(t),p_s(t))), with (s,tin[0,1]). For every (s), the pose endpoints must be the same prescribed poses:
[
R_s(0)=R_0,quad R_s(1)=R_0,qquad
p_s(0)=p_0,quad p_s(1)=p_0.
]
The orientation part must obey the mode constraints:
- on a strict point interval, use the original active support point (b_i(q_s)) and the point no-slip law;
- on a segment interval, require (Delta(q_s)=0), (w_s=R_s^Tomega_s=kappa_s d(q_s)), and the segment no-slip law;
- transitions must obey the selected piecewise-(C^1) or globally-(C^1) convention, without a pose reset;
- the fundamental lift must be the continuous lift from one fixed initial sheet.

An arbitrary continuous (SO(3)) homotopy can violate any of the first three bullets. It only establishes ordinary topological equivalence, not admissible mechanical equivalence.

## 3. The missing translational endpoint equation

For a point-contact interval with active body support point (b_i(q)), the existing law is
[
dot p_s=-omega_s	imes R_s b_i(q_s).
]
For a segment interval, with (w_s=kappa_s d(q_s)), the common endpoint no-slip law is
[
dot p_s=-kappa_s R_sigl(d(q_s)	imes b_1(q_s)igr).
]
Here (b_1) denotes either active segment endpoint; the segment compatibility condition makes the two endpoint velocities equal.

Consequently, fixed translation endpoints require, for **every** homotopy parameter (s),
[
oxed{int_0^1 v_s(t),dt=0,}
]
where (v_s) is the appropriate point- or segment-mode velocity on each interval. This is a vector equation in (mathbb R^3), not merely a scalar winding or parity condition.

The exact segment-orbit audit establishes a nonzero one-cycle displacement:
[
|Delta p_{m seg}|=rac{8pisqrt3}{9}
]
at unit radius, with its direction determined by the initial horizontal frame. Reversing the orbit reverses this vector; repeated same-direction circuits add it. Thus a complete segment orbit is not a closed (SE(3)) pose loop by itself. A proposed homotopy using such an orbit must cancel its displacement through the other intervals, and must do so continuously for every (s).

This is the key endpoint-closure constraint missing from a purely orientation-space argument. The exact segment displacement is already part of the full pose endpoint; it is not an independent hidden coordinate.

## 4. What the existing local results do and do not prove

The tie-set differential identity is
[

abla_qDelta=-d,qquad
dotDelta=wcdot(q	imes d).
]
For segment-compatible motion (w=kappa d), so (dotDelta=0). A smooth-velocity switch is therefore tangent/grazing at first order; the second-order transverse control derivative can select either local side.

These facts prove local feasibility of certain grazing transitions. They do **not** prove that:
1. a segment excursion can be inserted into a global path with the required start and end poses;
2. the point-mode portions can cancel its exact translation;
3. the cancellation persists in a continuous two-parameter family;
4. the family changes the strict point-mode integer by two while keeping the complete pose endpoints fixed.

Likewise, the exact periodic segment orbit and its nonzero translation do not prove impossibility: other point intervals may contribute compensating translation. No global inequality or conserved quantity excluding such cancellation has been derived.

## 5. Exact proof obligations

A constructive positive answer must provide an explicit family (T_s(t)), or an equivalent analytic existence theorem, and verify all of the following for every (s):

1. **Fixed pose endpoints:** both (R_s(1)=R_0) and (p_s(1)=p_0), not just orientation closure.
2. **Mode validity:** (Delta<0) or (Delta>0) on the corresponding point intervals; (Delta=0) throughout every nontrivial segment interval.
3. **Admissible angular velocity:** original point no-slip kinematics on point intervals; (w_sparallel d) on segment intervals.
4. **Switch regularity:** continuity of pose, the stated one-sided velocity matching or corner convention, and valid creation/removal of segment intervals as (s) varies.
5. **Translation closure:** the full vector integral (int_0^1v_s(t)dt=0) for every (s).
6. **Lift consistency:** continuous (SU(2)) lifting from the same initial sheet and the required endpoint sign.
7. **Winding change:** at the two ends of the family, recover precisely the (k=1) and (k=3) strict point-mode loops.

A negative answer must instead identify an invariant of the **full admissible hybrid path space**, including the segment intervals and translation closure, which takes different values on (gamma_1) and (gamma_3). The strict point-mode winding alone is not such a proof because it is undefined when the path leaves that mode.

## 6. Research routes that remain legitimate

The next analytic routes are:

- **Relative-topology route:** describe the tie preimage in (SO(3)), its admissible segment line field, and the inclusion maps from the strict point-mode regions. Determine the relations generated by actual segment-compatible arcs, not by arbitrary boundary paths.
- **Holonomy/closure route:** derive the exact translation functional for concatenated point and segment intervals, then determine whether zero-translation constraints permit the required relation.
- **Constructive route:** search for an exact family with a finite number of grazing transitions and solve the three translation closure equations symbolically. Numerical shooting can suggest a candidate but cannot certify it.
- **Obstruction route:** seek a conserved quantity or inequality for all admissible hybrid paths with fixed full pose endpoints. A statement about orientation winding alone is insufficient.

These are alternative proof strategies, not claims that any one will succeed.

## 7. Classification after this audit

| Setting | Established classification |
|---|---|
| Unrestricted continuous contact-pose paths | Two ordinary classes, distinguished by the (SU(2)) lift endpoint |
| Homotopies confined to strict (C_1) point mode | Integer fibre winding; (k=1) and (k=3) are distinct |
| Full hybrid no-slip paths with tie-stratum excursions and fixed complete pose endpoints | **Unresolved**; orientation admissibility and zero translational holonomy must both be satisfied |

## 8. Cryptographic interpretation

Neither the integer winding nor the spinor parity is secret or computationally hard. The full-hybrid question is a mathematical classification problem, not a candidate cryptographic hardness assumption. This audit does not change the existing Stage 1 internal NO-GO, does not unblock Stage 2, and does not establish post-quantum security.

No original SABNAM mechanics formula was changed. No hidden variable, arbitrary coupling, secret, or security parameter was introduced.


## 9. Superseding constructive result (2026-12-07)

The open conclusion in this report was the status at the time of this audit. It is superseded by [FULL_HYBRID_CONSTRAINED_HOMOTOPY_CLASSIFICATION.md](FULL_HYBRID_CONSTRAINED_HOMOTOPY_CLASSIFICATION.md), which gives a constructive hybridized based contraction and exact two-direction translation correction using strict point-mode rectangles. The current internal conclusion is that winding 1 and 3 are homotopic in the full prescribed-control, piecewise-C1 hybrid model, while remaining distinct under strict point-mode-only homotopies.


## 10. Corrected hybridization proof (2026-12-07)

The earlier proposed insertion of positive-duration segment-flow arcs at generic tie crossings was not justified: generic crossing points are not automatically on a common orbit of the segment vector field, and the asserted fold normal form did not establish that compatibility. The winding-1 versus winding-3 question is instead resolved by [FULL_HYBRID_CONSTRAINED_HOMOTOPY_CLASSIFICATION.md](FULL_HYBRID_CONSTRAINED_HOMOTOPY_CLASSIFICATION.md). That proof uses the Stage 2 piecewise-C1 transversal-switch convention: isolated point-to-point tie crossings are allowed with continuous pose and a one-sided translational-velocity corner, and no positive-duration segment interval is inserted. Translation is integrated on the open point-mode intervals and closed exactly by strict point-mode rectangle holonomies. This is a pairwise result; arbitrary homotopies involving positive-duration segment intervals remain outside its scope.
