# SABNAM — mathematical results and open questions

This file separates established dependencies, internally derived model-specific results, the restricted homotopy theorem, and unresolved research targets.

## Established model-specific results

1. The lower support minima are \(m_1=-y/2-\sqrt{x^2+y^2}\) and \(m_2=y/2-\sqrt{y^2+z^2}\).
2. The tie set \(\Delta=0\) is a simple closed curve with four coordinate arcs.
3. The segment vector satisfies \(d\cdot q=0\) and \(\|d\|=\sqrt3\) at unit radius.
4. The segment-mode support-direction flow is \(dq/d\tau=-d(q)\times q\).
5. Its scalar first integral is \((dy/d\tau)^2=(1-4y^2)(2+y^2)\).
6. Its normalized period is \(P=2\sqrt2K(-1/8)\), with the elliptic parameter convention stated in FOUNDATIONS_AND_CONVENTIONS.md.
7. Under the stated frame and phase conventions, one segment cycle returns to the identity in \(SO(3)\), has continuous lift \(-I\) in \(SU(2)\), and produces translation \((40\pi/27,-8\pi\sqrt2/27,0)\) at unit radius.
8. A specific pair of strict point-mode loops with fibre winding 1 and 3 are endpoint-preserving homotopic under the prescribed-control, continuous-pose, piecewise-\(C^1\) hybrid convention. The construction includes isolated tie-stopping and exact translation correction.

## Standard mathematical dependencies

- \(\pi_1(SO(3))\cong\mathbb Z_2\).
- The covering \(SU(2)\to SO(3)\) and path lifting.
- The ordinary topology of the unrestricted fixed-plane contact-pose manifold \(\mathcal C_n\cong SO(3)\times\mathbb R^2\).
- Convex support functions and exposed-face properties.
- Spatial rigid-body kinematics and standard geometric holonomy.
- Relative transversality and Morse genericity.

These are not claimed as new SABNAM discoveries.

## Restricted theorem

The winding-1/winding-3 pairwise result is the only endpoint-preserving hybrid homotopy theorem currently recorded as proved in the active mathematical dossier. Its complete hypotheses and construction are in research/theorem/BASELINE_HOMOTOPY_INDEPENDENT_PROOF_AUDIT_2026-12-08.md.

## Open questions

1. Define the topology and complete admissibility rules for the hybrid path space.
2. Characterize all point/segment junctions under each regularity convention.
3. Classify positive-duration segment-flow intervals and their endpoint holonomies.
4. Determine the path components of the fixed-complete-endpoint admissible path space.
5. Decide whether spinor parity is complete or whether further invariants survive.
6. Determine whether the classification generalizes beyond the oloid.
7. Compare the exact path-space hypotheses with existing horizontal-path and hybrid-path theorems.

## Explicit non-claims

No global \(\mathbb Z_2\) classification, universal rolling-body theorem, force-driven reachability result, friction/impact theorem, new \(SU(2)\) connection, or cryptographic security claim is established.


## Theorem-series designation

The series title is **SABNAM Hybrid Path Classification Theorem**, authored by Md Safarujjaman and dedicated to Sabnam Sultana under the name SABNAM. The proposed installments are I (support geometry and admissible paths), II (segment-stratum flow and exact holonomy), and III (full endpoint-preserving hybrid path classification). These are research divisions, not pre-certified theorem claims. See mathematics/THEOREM_SERIES.md.

## Equation control

The principal formulas have been indexed individually, with derivations, source provenance, assumptions and proof status, in mathematics/EQUATION_BY_EQUATION_PROOF_LEDGER.md. The current pairwise homotopy proof has two important refinements: tie-stopping at isolated tie times, and subdivision of the exact translation-correction rectangles so they remain inside the local support chart.
