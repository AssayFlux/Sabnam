# Restricted hybrid homotopy theorem — baseline and extension boundary

**Source:** frozen Cryptographic Capabilities v0.1.1 snapshot  
**Status:** baseline theorem recorded; independent proof in this branch remains pending

## 1. Exact baseline statement

For the prescribed-control oloid kinematic path model, the frozen source constructs a homotopy between one particular strict point-mode loop with fibre winding 1 and one particular strict point-mode loop with fibre winding 3. The complete \(SE(3)\) endpoint is fixed for every homotopy parameter.

The admissibility convention is:
- pose is continuous;
- each path is piecewise \(C^1\);
- no slip holds on every open mode interval;
- isolated transversal switches between point branches are permitted;
- one-sided translational-velocity corners are permitted at those switches;
- no pose reset occurs.

The construction does not insert positive-duration segment-flow intervals.

This is a pairwise result for the specified loops. It is not a classification of all admissible paths and does not prove a universal \(\mathbb Z_2\) classification.

## 2. Proof dependencies to re-establish

1. **Based orientation loops:** verify the stated \(S\in SO(3)\), \(S^2=I\), base direction \(q_0=e_1\), and strict point-mode membership.
2. **Spinor contraction:** verify the explicit \(S^3\) family, unit norm, based boundary values and projection to \(SO(3)\).
3. **Tie-set regularity:** derive the support discriminator and prove the required regular-value condition.
4. **Relative perturbation:** justify transversality and the Morse projection argument while fixing boundary collars.
5. **Point-mode translation lift:** derive the active support point and no-slip translation on each open interval.
6. **Continuity:** establish uniform bounds, almost-everywhere convergence, dominated convergence and uniform convergence of integrated translations.
7. **Endpoint correction:** re-derive the local rectangle holonomies, prove their vectors form a basis, and bound correction widths inside the strict point-mode chart.
8. **Complete endpoint:** show orientation and translation endpoints are fixed for every homotopy parameter.

No production-code output substitutes for these proofs.

## 3. Exclusions

The baseline does not establish:
- classification of every admissible hybrid path;
- a homotopy theorem including positive-duration segment-flow intervals;
- globally \(C^1\) twist continuity;
- force-driven, frictional or impact-mediated reachability;
- completeness of a \(\mathbb Z_2\) invariant on the full hybrid path space.

## 4. Extension target

A segment interval must remain on the tie stratum and satisfy segment no-slip throughout. Its endpoints must be reachable by the constrained segment flow. A generic tie point cannot be assigned an arbitrary segment continuation.

The extended analysis must distinguish:
- piecewise-\(C^1\) junctions with velocity corners;
- globally \(C^1\) junctions with a common limiting twist;
- transversal and grazing transitions;
- partial, complete, reversed and repeated segment circuits;
- segment phase, orientation lift and translation holonomy;
- preservation of the complete \(SE(3)\) endpoint.

The outcome may be a theorem, a narrower theorem or a counterexample. A classification requires both invariance and completeness of the proposed invariants.
