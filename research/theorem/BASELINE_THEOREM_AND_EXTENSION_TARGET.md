# Restricted hybrid homotopy theorem — baseline and extension boundary

**Source:** frozen Cryptographic Capabilities v0.1.1 snapshot  
**Status:** pairwise winding-1/winding-3 theorem independently re-derived in theorem branch; external review and end-to-end regression remain open  
**Audit:** [Independent proof audit, 2026-12-08](BASELINE_HOMOTOPY_INDEPENDENT_PROOF_AUDIT_2026-12-08.md)

## 1. Exact baseline statement

For the prescribed-control oloid kinematic path model, the specified strict point-mode loop with fibre winding 1 and the specified strict point-mode loop with fibre winding 3 are homotopic through admissible contact paths with the complete \(SE(3)\) endpoint fixed throughout.

The construction uses:
- continuous pose;
- piecewise-\(C^1\) paths;
- point no-slip on each open strict point-mode interval;
- isolated tie contacts, with a reparameterization that makes the full twist zero at each tie instant;
- no pose reset;
- exact translation closure by strict point-mode rectangle holonomies.

No positive-duration segment-flow interval is inserted. The proof is pairwise for the two specified loops. It is not a classification of all admissible paths and does not prove that every full-hybrid class is \(\mathbb Z_2\).

## 2. Independently audited proof dependencies

1. **Based orientation loops:** \(S\in SO(3)\), \(S^2=I\), \(q_0=e_1\), strict point-mode membership, zero translation for integer fibre turns, and spinor endpoints \((-1)^kI\).
2. **Spinor contraction:** explicit based \(S^3\) contraction, unit norm and exact boundary paths.
3. **Tie-set regularity:** smooth embedded tie hypersurface from the regular discriminator.
4. **Relative perturbation:** relative transversality and Morse projection, with the entire boundary collar fixed.
5. **Tie regularity repair:** smooth tie-stopping reparameterization; angular and translational velocity both vanish at isolated tie times.
6. **Point-mode translation lift:** active support point, no-slip integration and contact-gap preservation.
7. **Continuity:** uniform velocity bound, almost-everywhere convergence, dominated convergence and uniform convergence of integrated translations.
8. **Endpoint correction:** exact local rectangle holonomy, nonzero determinant of two correction vectors, bounded coefficients and one finite repetition count.
9. **Complete endpoint:** exact cancellation of the full horizontal translation while orientation returns to \(R_0\) for every homotopy parameter.

The detailed derivation is in the linked audit note. Tests and symbolic checks are supporting evidence, not substitutes for the proof.

## 3. Exclusions

The baseline does not establish:
- classification of every admissible hybrid path;
- a homotopy theorem that uses positive-duration segment-flow intervals;
- completeness of a \(\mathbb Z_2\) invariant on the full hybrid path space;
- arbitrary global continuation at every tie state;
- force-driven, frictional or impact-mediated reachability.

## 4. Extension target

A positive-duration segment interval must remain on the tie stratum and satisfy segment no-slip throughout. Its endpoints must be reachable by the constrained segment flow. A generic tie point cannot be assigned an arbitrary segment continuation.

The extended analysis must distinguish:
- piecewise-\(C^1\) junctions with velocity corners;
- globally \(C^1\) junctions with a common limiting twist;
- transversal and grazing transitions;
- partial, complete, reversed and repeated segment circuits;
- segment phase, orientation lift and translation holonomy;
- preservation of the complete \(SE(3)\) endpoint.

The outcome may be a theorem, a narrower theorem or a counterexample. A classification requires both invariance and completeness of the proposed invariants.
