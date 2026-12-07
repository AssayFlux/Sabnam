# Continuous SU(2) Lifting Along Hybrid Point/Segment Paths

**Branch:** `Publication/Cryptographic-Capabilities/v0.1.1`  
**Date:** 2026-12-07  
**Status:** covering-space result established; implementation regression tests added  
**Scope:** existing continuous pose paths, prescribed no-slip point/segment modes, and the existing SU(2) transport convention

## 1. Result

A continuous hybrid pose path has a unique continuous fundamental SU(2) lift once its initial lift is fixed. A point/segment mode switch does not require a new lift rule, a sign reset, or an extra state variable.

This follows from the standard path-lifting property of the double covering
[
p:SU(2)\longrightarrow SO(3).
]
For every continuous path (R:[0,1]\to SO(3)) and every (U_0\in SU(2)) with (p(U_0)=R(0)), there is a unique continuous path (widetilde R:[0,1]\to SU(2)) satisfying
[
p(\widetilde R(t))=R(t),\qquad \widetilde R(0)=U_0.
]
The theorem applies whether the pose path is smooth, piecewise (C^1), or has a continuous pose with angular-velocity corners. The contact mode does not enter the covering-space theorem.

For a piecewise-(C^1) path, the lift is piecewise-(C^1). At a switching time, continuity fixes the sheet: the lift cannot independently jump from (U) to (-U).

## 2. Compatibility with the existing transport convention

The existing code defines
[
U(\delta r)=\exp\!\left(-\frac{i}{2}\,\delta r\cdot\sigma\right)
]
in `src/sabnam/transport.py`. With spatial angular velocity and
[
\dot R=\widehat{\omega_s}R,
]
the incremental rotations act on the left. Chronological increments therefore compose as
[
U_{[0,t_k]}=U_kU_{k-1}\cdots U_1U_0.
]
The existing `compose_lifts` implementation uses this left-multiplication order.

This is an exact composition rule for exact segment increments. For a time-varying angular velocity, a numerical implementation must approximate the path-ordered evolution with a convergent step scheme; a single exponential of the integrated angular-velocity vector is not generally valid when angular-velocity directions do not commute.

## 3. Hybrid switch does not create a spinor reset

At a point/segment switch the audited model keeps the pose continuous:
[
(R^+,p^+)=(R^-,p^-).
]
Consequently (R^+=R^-), and the unique continuous SU(2) lift has the same value on both sides. This remains true for:
- a grazing switch with continuous angular velocity;
- a piecewise-(C^1) transversal switch with an angular-velocity corner;
- any finite sequence of such switches, provided the pose path remains continuous.

No new formula or mode-dependent spinor coupling is needed. The lift is determined by the orientation path, not by a separately stored contact-mode bit.

## 4. Regression checks

Two tests were added to `tests/test_hybrid_segment_stratum.py`:

1. `test_spinor_lift_is_continuous_across_piecewise_hybrid_switch_schedule` composes a noncommuting excursion (Q), a point-mode (2\pi) loop, and the exact reverse excursion (Q^{-1}). The pose rotation closes, while the lift is (-I). This checks chronological multiplication and the absence of a fictitious switch reset.
2. `test_su2_lift_of_two_pi_loop_is_invariant_under_time_partition` splits the same (2\pi) rotation into 1, 2, 3, 7, 16, and 101 equal increments and checks that the lift endpoint remains (-I).

These are algebraic/API regression tests. They do not numerically integrate a general force-driven trajectory or prove convergence of a future time-varying integrator.

## 5. What the adjoint observable quotients out

The adjoint action satisfies
[
\operatorname{Ad}_{U}(X)=UXU^\dagger
=\operatorname{Ad}_{-U}(X).
]
Its kernel is the centre ({+I,-I}\subset SU(2)), so the effective group seen by this observable is
[
SU(2)/\{\pm I\}\cong SO(3).
]
Thus the “quotient that identifies the two spinor sheets” is already forced by the existing adjoint-only output. It is mathematically natural for observables that transform only by conjugation. It should not be described as a newly discovered physical gauge symmetry of every SABNAM state: if the model explicitly retains spinorial degrees of freedom, the sign is distinguishable at that enlarged level.

## 6. Completeness for unrestricted contact-pose path homotopy

There is a useful stronger statement at the level of ordinary continuous paths. Fix two contact poses (T_0,T_1\in\mathcal C_n). Since
[
\mathcal C_n\cong SO(3)\times\mathbb R^2
]
and \(\mathbb R^2\) is simply connected, the set of homotopy classes of paths from (T_0) to (T_1), with endpoints fixed, is a torsor for
[
\pi_1(\mathcal C_n)\cong\mathbb Z_2.
]
Equivalently, after fixing the initial spinor lift, the two possible lifted endpoints distinguish the two ordinary path-homotopy classes. Thus the complete pose endpoint together with the fundamental SU(2) sheet is a complete invariant for **unrestricted continuous path homotopy in the contact-pose manifold**. There is no third independent ordinary topological path bit in this space.

This completeness statement does not automatically descend to the admissible no-slip path space: requiring every intermediate path in a homotopy to obey the point/segment control distribution may split either ordinary class into multiple components. That constrained question remains open.

## 8. What remains open

This result settles continuous lift existence and uniqueness; it does **not** settle the finer homotopy classification of closed paths constrained to the no-slip horizontal distribution. In particular, it does not prove that two horizontal loops in the same ordinary π₁ class can be deformed into one another through horizontal loops, nor that all such deformations preserve contact-mode admissibility.

The following remain separate questions:
1. classify horizontal-loop components under admissible no-slip homotopies;
2. determine whether any mode-order or holonomy invariant survives after fixing both the complete (SE(3)) endpoint and the SU(2) lift;
3. derive and test a convergent path-ordered SU(2) integrator for general time-varying controls if such trajectories are needed.

## 9. Cryptographic assessment

The continuous lift is a standard, deterministic path-lifting construction. The sign for a closed orientation loop is the ordinary π₁( SO(3) ) = ℤ₂ class. It is straightforward to track from the path and disappears under the existing adjoint observable. This is a sound mathematical clarification, **not** a hard problem, secret/public separation, scalable security parameter, or cryptographic primitive.

The existing Stage 1 internal NO-GO, Stage 2 blocked status, and Stage 3 publication hold remain unchanged. No SABNAM mechanics formula was modified.


## Superseding constrained-homotopy result (2026-12-07)

The earlier open statement about finer no-slip-constrained homotopy is superseded by [FULL_HYBRID_CONSTRAINED_HOMOTOPY_CLASSIFICATION.md](FULL_HYBRID_CONSTRAINED_HOMOTOPY_CLASSIFICATION.md). Under the existing prescribed-control, piecewise-C1 switch convention, the 4pi bubble contracts through hybrid-admissible paths and exact point-mode rectangle loops close every intermediate translation error. The full hybrid constrained class is Z2; the strict-mode integer does not survive tie crossings.
