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
