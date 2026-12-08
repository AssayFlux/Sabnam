# Existing Hybrid Homotopy Theorem — Baseline Record and Extension Boundary

## 1. Why this document exists

The v0.1.1 branch already contains a positive pairwise hybrid homotopy theorem. The theorem programme must preserve that result accurately, independently re-prove it, and then determine whether it extends to the larger path space. It must not pretend that the restricted theorem is absent, and must not overstate it as a complete classification.

## 2. Frozen baseline statement

Source: `provenance/Publication-Cryptographic-Capabilities-v0.1.1/research/FULL_HYBRID_CONSTRAINED_HOMOTOPY_CLASSIFICATION.md`

For the prescribed-control oloid kinematic path model, the specific strict point-mode loops with fibre winding 1 and 3 are homotopic through admissible contact paths with the complete (SE(3)) endpoint fixed for every homotopy parameter, under the convention:
- pose continuous;
- paths piecewise (C^1);
- no-slip on every open mode interval;
- isolated transversal point-branch switches permitted;
- one-sided translational-velocity corners permitted at those switches;
- no pose reset.

The construction does not insert positive-duration segment-flow intervals.

## 3. Proof architecture to re-audit

1. **Based orientation loops:** verify (Sin SO(3)), (S^2=I), (q_0=e_1), and strict point-mode membership.
2. **Spinor contraction:** verify the explicit (S^3) formula (Q_s(t)), unit norm, and all boundary conditions.
3. **Tie-set regularity:** derive the tie hypersurface and nonzero differential from the support geometry.
4. **Generic perturbation:** verify relative transversality and the Morse projection argument that produces isolated crossings without altering boundary collars.
5. **Point-mode lift:** derive angular velocity, active support point, and translation integral on each open mode interval.
6. **Continuity:** prove uniform boundedness and almost-everywhere convergence; justify dominated convergence and uniform convergence of the integrated translations.
7. **Endpoint correction:** derive the two local rectangle holonomies, show their vectors form a basis, and prove correction widths remain inside the strict point-mode chart.
8. **Complete endpoint:** show orientation and translation endpoints agree for every homotopy parameter.

Every step must be re-derived without relying on the production code. The proof assistant or symbolic tools may support checking but do not replace the mathematical argument.

## 4. Exact exclusions

This baseline does not prove:
- classification of every admissible hybrid path;
- homotopy classification when positive-duration segment-flow intervals occur;
- global (C^1) twist continuity;
- force-driven, frictional or impact-mediated physical reachability;
- a universal (mathbb Z_2) classification of the entire hybrid path space.

## 5. Main extension target

The next theorem question is whether the path-space equivalence relation and endpoint map can be classified after admitting genuine positive-duration segment-flow arcs. Such arcs must satisfy both:
- the segment no-slip compatibility constraint;
- tangency to the tie stratum for the entire interval.

Their endpoints must lie on actual segment-flow trajectories. A generic point of the tie set cannot be assigned an arbitrary segment-flow continuation.

The proof must separately address:
- transitions with common continuous twist;
- transitions allowed only piecewise (C^1);
- transversal and grazing contacts;
- segment arcs that traverse part or all of the closed tie orbit;
- phase, orientation and translation holonomy;
- repeated and reversed segment circuits;
- exact (SE(3)) endpoint preservation.

The final outcome may be a theorem, a narrower theorem, or a counterexample. A complete classification must prove both invariance and completeness of its proposed invariants.
