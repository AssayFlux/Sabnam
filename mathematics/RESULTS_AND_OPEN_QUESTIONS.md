# SABNAM — mathematical results and open questions

This document separates proved statements, model-specific derivations, standard dependencies, and unresolved research targets. “Verified” always means under the stated model and hypotheses; it does not mean physically validated or externally reviewed.

## 1. Established restricted theorem

**Pairwise endpoint-preserving homotopy.** For the prescribed-control oloid kinematic model, the specifically constructed strict point-mode loop with fibre winding (1) and the specifically constructed strict point-mode loop with fibre winding (3) are homotopic through admissible contact paths while the complete (SE(3)) endpoint is fixed throughout.

The proof uses:
- continuous pose and piecewise-(C^1) paths;
- point no-slip on open strict point-mode intervals;
- isolated tie contacts;
- a tie-stopping reparameterization that makes the full twist zero at each isolated tie instant;
- no pose reset;
- exact point-mode rectangle holonomies to cancel the full translation endpoint.

**This is a theorem for one specified pair of loops.** It is not a classification of all admissible paths, does not prove a universal (\mathbb Z_2) classification, and does not include positive-duration segment-flow intervals.

Controlling proof record: [Independent proof audit](../research/theorem/BASELINE_HOMOTOPY_INDEPENDENT_PROOF_AUDIT_2026-12-08.md). Concise statement and boundary: [Baseline theorem](../research/theorem/BASELINE_THEOREM_AND_EXTENSION_TARGET.md).

## 2. Independently derived segment-stratum mathematics

For the declared ideal prescribed-control model, the independent derivation records:
- the tie set as one simple closed curve assembled from four coordinate arcs;
- (d\cdot q=0) and (\|d\|=\sqrt3);
- the nonvanishing segment vector field (X(q)=-d(q)\times q);
- the scalar-flow reduction;
- the quartic first integral and elliptic period;
- the horizontal-lift angular-rate identity;
- the four-lobe translation assembly and one-cycle translation holonomy;
- the (SO(3)) identity return and (SU(2)) lift (-I).

These are exact model-specific derivations under the conventions in [Foundations and conventions](FOUNDATIONS_AND_CONVENTIONS.md). They do not by themselves prove that arbitrary point-mode paths can enter or leave a segment orbit, or that the resulting enlarged path space has a complete classification.

Controlling record: [Independent segment-stratum derivation](../research/theorem/INDEPENDENT_SEGMENT_STRATUM_DERIVATION_2026-12-08.md).

## 3. Standard topological facts

The following are standard:
- every continuous (SO(3)) path has a unique continuous (SU(2)) lift after its initial lift is fixed;
- the unrestricted fixed-plane contact-pose manifold is homeomorphic/diffeomorphic to (SO(3)\times\mathbb R^2), hence has fundamental group (\mathbb Z_2);
- the adjoint conjugation action identifies (U) and (-U).

These facts do **not** classify the smaller constrained no-slip hybrid path space. The constrained path components may be finer than those of the unrestricted contact-pose manifold.

Controlling record: [Spinor path-lift and contact-pose topology audit](../research/theorem/SPINOR_PATH_LIFT_AND_CONTACT_POSE_TOPOLOGY_AUDIT_2026-12-08.md).

## 4. Open theorem problem

Determine the path-homotopy components of the admissible hybrid path space when paths may contain positive-duration segment-contact intervals.

A valid resolution must:
1. define the path space and its topology precisely;
2. state separate results for piecewise-(C^1) and globally (C^1) junctions;
3. characterize all allowed point/segment junctions, including transversal and grazing cases;
4. prove which segment-flow arcs can be reached from each point-contact state;
5. compose orientation and translation holonomy while preserving the complete (SE(3)) endpoint;
6. prove both invariance and completeness of any proposed path invariant, or give a counterexample.

The outcome may be a global theorem, a narrower theorem, or a counterexample. A counterexample is a mathematically valid outcome; hypotheses must never be silently weakened to rescue a desired classification.

## 5. Explicit non-claims

This branch does not claim:
- a complete global hybrid path-space classification;
- arbitrary global continuation through every tie state;
- force-driven or friction-selected reachability;
- a new (SU(2)) connection selected by geometry alone;
- a cryptographic primitive, one-wayness, collision resistance, pseudorandomness, or post-quantum security;
- experimental validation of a physical specimen.

## 6. Acceptance standard

A result enters the main manuscript only when:
- all symbols, domains, frames, and regularity assumptions are defined;
- the statement is exact and includes boundary cases;
- the proof is complete and independently readable;
- standard dependencies are credited;
- equivalent formulae are consolidated;
- limitations and counterexamples are stated;
- novelty is not claimed without a literature comparison and independent specialist review.
