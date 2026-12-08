# Claim and proof register

| ID | Claim | Status | Required boundary / next action |
|---|---|---|---|
| GEO-01 | The body is the convex hull of the two specified perpendicular circles | Definition | Cite the established oloid literature; not novel |
| GEO-02 | \(m_1=-y/2-A\), \(m_2=y/2-B_*\) | Internally derived | Include zero-projection cases in the proof |
| GEO-03 | Strict regions have point support; tie has segment support | Internally derived | Explicitly handle degenerate directions |
| GEO-04 | Tie set is a simple closed curve | Internally derived | Four-arc joining and endpoint regularity |
| GEO-05 | \(d\cdot q=0\), \(\|d\|=\sqrt3\) | Internally derived; constant-length fact known | No novelty claim for constant length |
| KIN-01 | Segment no-slip iff angular velocity is parallel to the segment, with compatible linear velocity | Proved instantaneous proposition | Does not imply a dynamical law |
| KIN-02 | Segment direction evolves by \(dq/d\tau=-d\times q\) | Derived | Prescribed-control model only |
| FLOW-01 | \((dy/d\tau)^2=(1-4y^2)(2+y^2)\) | Independently re-derived | Check smooth continuation across coordinate turning points |
| FLOW-02 | \(P=2\sqrt2K(-1/8)\) | Independently re-derived | State elliptic parameter convention |
| HOL-01 | Segment orbit has \(SO(3)\) identity return and \(SU(2)\) lift \(-I\) | Derived from standard holonomy | Explicit initial phase and frame convention |
| HOL-02 | Segment-cycle translation vector | Independently derived under conventions | Check all four-lobe phase assembly and radius scaling |
| TOP-01 | \(\mathcal C_n\cong SO(3)\times\mathbb R^2\) | Proved for unrestricted contact poses | Do not identify with constrained path space |
| TOP-02 | Spinor terminal sheet is invariant under fixed-endpoint orientation homotopy | Standard covering-space fact | Not sufficient for constrained path classification |
| HOM-01 | Winding-1 and winding-3 specified loops are endpoint-preserving hybrid homotopic | Internally audited restricted theorem | Exact hypotheses and proof are in the 2026-12-08 audit |
| HOM-02 | Every same-spinor-parity pair is hybrid homotopic | Open conjectural possibility | Must prove completeness or find counterexample |
| HOM-03 | Full hybrid path space has exactly two components | Open; not established | Do not write as theorem |
| JUNC-01 | Necessary/sufficient point/segment junction classification | Open | Derive separately for each regularity class |
| GEN-01 | Classification generalizes to broader convex support bodies | Open | Identify minimal geometric hypotheses |
| PATH-01 | Finite-schedule globally \(C^1\) hybrid path space with positive-duration segment intervals and uniform \(C^0\) topology | Formally defined in FULL_HYBRID_PATH_SPACE_AND_CLASSIFICATION_GATE_2026-12-08.md | This is one declared class, not every possible nonsmooth or infinite-switch trajectory |
| HOM-06 | Relative orientation parity in \(\pi_1(SO(3))\cong\mathbb Z_2\) is invariant for PATH-01 | Proved | Necessary invariant only; does not establish completeness |
| HOM-07 | PATH-01 has exactly two path components when nonempty | Open conjecture | Complete Gates A–E; test endpoint-dependent alternatives |
| HOM-08 | Arbitrary positive-duration segment intervals can be removed by fixed-endpoint admissible homotopy | Open | Prove boundary-path genericization and construct a jointly velocity-continuous homotopy family |
| HOM-09 | Exact translation correction works at arbitrary endpoint orientations | Proved by connector-conjugation | Uses the audited strict-chart rectangle holonomy basis and an admissible tie-stopped connector |

| HOM-10 | Translation-lift map extends continuously across the tie set for jointly continuous, tie-compatible velocity families | Proved conditionally | Does not establish continuity for arbitrary (C^0)-continuous homotopies, whose derivatives need not be controlled |

| HOM-11 | Every positive-duration segment interval can be removed by fixed-complete-endpoint homotopy in PATH-01 | Proved by normal push-off and exact translation correction | Uses regularity of the tie hypersurface and the Gate B/C lemmas |
| HOM-12 | Both relative orientation parities are represented whenever PATH-01 is nonempty | Proved by inserting a zero-translation odd loop | Does not prove equal-parity injectivity or exactly two components |

## Proof standards

Every theorem statement must include:
- model and radius;
- support-plane normal and initial pose;
- control class;
- contact-mode schedule and allowed switches;
- path regularity;
- homotopy topology;
- complete endpoint conditions;
- all exceptional/degenerate cases.

A finite numerical test can expose a false identity but cannot establish a universal theorem. A code implementation is not a substitute for proof. Any statement that depends on an earlier branch must cite its exact source file and commit in SOURCE_BRANCH_MATHEMATICS_REGISTER.md.

## Additional equation-level controls (2026-12-08)

| ID | Claim | Status | Required boundary |
|---|---|---|---|
| SEG-03 | Tie differential \(\nabla\Delta=-d\) and \(\dot\Delta=w\cdot(q\times d)\) | Re-derived exactly | Only on the regular tie stratum |
| SEG-04 | Segment-compatible twist has \(\dot\Delta=0\) | Proved necessary first-order condition | Does not prove global junction reachability |
| SEG-05 | Either-sign local quadratic grazing departure | Local analytic result | Depends on the prescribed-control regularity |
| SEG-06 | Segment flow is a scalar reparameterization of one tie-curve vector field | Proved for the ideal segment mode | Does not make arbitrary tie points mutually reachable |
| SEG-07 | Exact segment period and translation holonomy | Re-derived under stated phase/frame conventions | Not a global path classification |
| POINT-01 | Point-mode translation one-form has nonzero local curvature | Exact local chart result | Must remain inside the strict unique-support chart |
| HOM-04 | Corrected inverse-singular-density reparameterization makes the actual tie preimages zero-twist in the winding-1/winding-3 homotopy | Proved under simple/fold tie-zero and strict-boundary-collar hypotheses | The earlier direct-cumulative formula is withdrawn; see TIE_STOPPING_REPARAMETERIZATION_CORRECTION_2026-12-08.md |
| HOM-05 | Exact point-mode rectangle corrections span the translation plane | Proved with subdivided local rectangles | Per-unit-width vectors are coefficients, not width-one loops in the local chart |

See the [equation-by-equation proof ledger](../mathematics/EQUATION_BY_EQUATION_PROOF_LEDGER.md), [theorem series](../mathematics/THEOREM_SERIES.md), and [Theorem IV path-space proof gate](theorem/FULL_HYBRID_PATH_SPACE_AND_CLASSIFICATION_GATE_2026-12-08.md).
