# SABNAM Hybrid Path Classification Theorem

**Series author:** Md Safarujjaman  
**Dedication:** Sabnam Sultana (SABNAM)  
**Programme expansion:** **Spatial Algebra and Bidirectional Nonlinear Analytical Mechanics**

The series title is fixed as **SABNAM Hybrid Path Classification Theorem**. Its individual theorem statements are numbered with Roman numerals. A numeral identifies a distinct mathematical result; it does not imply that an open conjecture has been proved.

## Theorem I — Point-or-segment support-face classification

**Statement.** For every nonzero support direction of the specified oloid convex hull, the exposed support face is either a single point or the segment joining the two unique generating-circle minimizers. No entire generating circle is exposed.

**Status:** Proved for the declared convex-hull model. The constant segment length √3 r is also a known oloid property and is not claimed as novel.

## Theorem II — Segment-stratum flow and exact one-cycle holonomy

**Statement.** Under the declared ideal segment no-slip constraint and prescribed scalar control, the support direction follows the one-dimensional tie-stratum vector field. Its global angular parametrization has period \(P=2\sqrt2K(-1/8)\). The ruling-direction angle satisfies \(d\alpha/d\tau=4y\). One normalized cycle returns the orientation to its initial value, has continuous \(SU(2)\) lift \(-I\), and produces horizontal translation of magnitude \(8\sqrt3\pi/9\) per unit radius. The reference-pose translation is \((40\pi/27,-8\sqrt2\pi/27,0)\).

**Status:** The segment vector field, first integral, elliptic period, ruling-angle rate, spherical-holonomy argument, and exact translation are independently derived in [INDEPENDENT_SEGMENT_STRATUM_DERIVATION_2026-12-08.md](../research/theorem/INDEPENDENT_SEGMENT_STRATUM_DERIVATION_2026-12-08.md) and independently reconciled with the alternative angular-parametrization proof in [INDEPENDENT_CYCLE_HOLONOMY_PROOF_AUDIT_2026-12-08.md](../research/theorem/INDEPENDENT_CYCLE_HOLONOMY_PROOF_AUDIT_2026-12-08.md). The equation-level comparison in [PRIOR_WORK_COMPARISON_THEOREM_II_2026-12-08.md](../research/theorem/PRIOR_WORK_COMPARISON_THEOREM_II_2026-12-08.md) establishes that the support geometry, constant ruling length, two-point no-slip axis, tie-orbit parameterization, and ruling-angle law re-express classical oloid rolling results of Dirnböck–Stachel (1997) and Kuleshov et al. (2011). Dirnböck–Stachel also give an explicit rigid-motion formula whose centre-path derivative matches the SABNAM translation integrand on the compared regular branch. General rolling geometric-phase theory predates SABNAM (Levi, 1993). The exact full closed-orbit translation and the (SO(3)/SU(2)) endpoint extraction are not stated explicitly in these two oloid papers, but their priority remains unresolved; no novelty claim is made. The holonomy is part of the complete \(SE(3)\) endpoint, not an independent hidden path coordinate.

## Theorem III — Restricted endpoint-preserving hybrid homotopy

**Statement.** The two specifically constructed strict point-mode loops with fibre winding numbers 1 and 3 are homotopic through admissible contact paths with the complete SE(3) endpoint fixed, in the globally C¹, finite-schedule path space defined for Theorem IV. The construction uses a based orientation homotopy, relative transversality and Morse projection of the tie preimage, the corrected inverse-singular-density tie-stop for simple/fold tie zeros, point-mode no-slip translation lifting, and exact local rectangle corrections with endpoint-flat edge and concatenation reparameterizations.

**Status:** Proved for this specified pair in the declared globally C¹ path space, subject to final independent specialist review. The proof audit includes the corrected family tie-stop, point-mode translation lift, exact two-direction rectangle correction, endpoint-flat concatenation, and boundary contractions. The full article draft is in [SABNAM_holonomy_homotopy_article_draft.md](../paper/SABNAM_holonomy_homotopy_article_draft.md). It does not classify all admissible paths and does not insert positive-duration segment-flow intervals.

## Theorem IV — Full fixed-endpoint hybrid path classification

**Defined path space.** The current target is the finite-schedule, globally C¹, prescribed-control no-slip path space \(\mathcal P^{\mathrm{fin},C^1}_{\mathrm{hyb}}(g_0,g_1)\), with point and positive-duration segment intervals, the instantaneous segment constraint at every tie time, complete endpoints fixed in SE(3), and the uniform C⁰ topology. Its full definition is in [FULL_HYBRID_PATH_SPACE_AND_CLASSIFICATION_GATE_2026-12-08.md](../research/theorem/FULL_HYBRID_PATH_SPACE_AND_CLASSIFICATION_GATE_2026-12-08.md).

**Target.** Determine
\[
\pi_0\!\left(\mathcal P^{\mathrm{fin},C^1}_{\mathrm{hyb}}(g_0,g_1)\right).
\]

**Proved necessary invariant.** Relative orientation parity in \(\pi_1(SO(3))\cong\mathbb Z_2\) is invariant under every fixed-endpoint homotopy in this path space.

**Candidate, not theorem.** The path space may have exactly two components when nonempty and when both parities are represented. This is a conjecture only; no completeness result is claimed.

**Status:** Open. Positive-duration segment intervals can now be removed by a fixed-complete-endpoint normal push-off homotopy (Gate A); arbitrary-base exact translation correction (Gate C), representation of both relative orientation parities when the space is nonempty (Gate E), and conditional translation-lift continuity for jointly continuous tie-compatible velocity families (Gate B) are proved. Remaining work: construct a relative orientation homotopy for arbitrary same-parity boundary paths with the required regularity; prove equal-parity injectivity; and compare path-space topologies. Thus the path space has at least two components when nonempty, but no upper bound is yet proved.

## Later theorems

Theorem V and later may address generalization to other convex bodies, support-stratum geometries, or higher-dimensional settings. They require separate precise statements and proofs.

## Publication and naming safeguards

1. The series title is a research identity and dedication, not evidence of novelty.
2. The SABNAM expansion is the programme's broad identity; it does not assert that every subject in the expansion has already been solved.
3. A theorem number must correspond to a complete statement with explicit hypotheses and proof.
4. Theorem III must always retain its pairwise scope.
5. Theorem IV remains open until both invariance and completeness are proved for the entire declared path space.
6. Every installment must distinguish standard results, known oloid properties, model-specific derivations, and genuinely new claims.
