# Theorem research programme — global hybrid contact paths

**Destination:** `Publication/Novel-Theorem/v0.1.2`  
**Source inputs:** the three frozen commits listed in [BRANCH_PROVENANCE.md](BRANCH_PROVENANCE.md)  
**Status:** the restricted winding-1/winding-3 pairwise theorem has been independently re-derived; classification with positive-duration segment intervals remains open

## 1. Objective

Determine the strongest correct classification of admissible contact paths for the prescribed-control oloid support model when both point-contact and positive-duration segment-contact intervals are admitted.

Do not assume a global classification exists. A counterexample or a narrower theorem is an acceptable research outcome.

## 2. Required definitions

Before stating a classification theorem, define:
- the pose path (T(t)=(R(t),p(t))in SE(3));
- support direction (q(t)=R(t)^Tn);
- the support discriminator and active exposed face;
- the admissible control and no-slip equations in each mode;
- regularity of each path and of the homotopy parameter;
- junction rules, including whether angular velocity is continuous;
- endpoint data, including complete pose and any chosen lift;
- the equivalence relation on paths.

## 3. Known restricted result

The frozen Cryptographic Capabilities branch records a homotopy between one particular winding-1 loop and one particular winding-3 loop. It uses continuous pose, piecewise-(C^1) paths, no-slip on open point-mode intervals, isolated transversal point-branch switches, and permitted one-sided velocity corners. It does not include positive-duration segment-flow arcs and is not a classification of all paths.

## 4. Segment-mode constraint

On the tie stratum, segment no-slip constrains the angular velocity to be parallel to the active segment direction. The support direction must remain on the tie curve for the entire segment interval. Thus an arbitrary tie point cannot be assigned an arbitrary segment continuation.

The segment flow is a one-dimensional constrained orbit with a scalar time reparameterization. Its orientation lift and translation holonomy must be composed with point-mode pieces using the actual junction constraints.

## 5. Separate regularity classes

At minimum, investigate:
1. piecewise-(C^1) paths with velocity corners;
2. (C^1) pose paths with common angular and translational velocity;
3. grazing transitions with continuous twist and higher-order departure;
4. paths with finite or repeated segment-flow intervals.

Do not combine these into one admissible class unless equivalence is proved.

## 6. Proof obligations

A complete classification must:
- establish the topology and regularity of the admissible path space;
- characterize all allowed mode sequences;
- prove existence or nonexistence of segment-flow continuations at junctions;
- derive exact endpoint contributions of each mode;
- account for segment phase, circuit count, reversal and yaw covariance;
- prove proposed invariants are homotopy-invariant;
- prove the invariants are complete, or exhibit distinct paths with the same proposed data that are not homotopic;
- preserve the complete (SE(3)) endpoint throughout any claimed endpoint-preserving homotopy.

## 7. Research controls

Tests and symbolic computation are supporting checks only. A proof must be independently readable from definitions and hypotheses. Standard (SE(3)), (SU(2)), convex geometry, and degree theory must be credited as established mathematics. No cryptographic claim follows from a path invariant or holonomy calculation.


## 8. Pairwise baseline proof audit — 2026-12-08

The specified winding-1 and winding-3 loops have an independently re-derived endpoint-preserving homotopy under the declared prescribed-control, piecewise-\(C^1\) path model. The theorem-branch proof audit adds an explicit smooth tie-stopping reparameterization so the angular and translational velocities vanish at every isolated tie instant, including fold/grazing contacts. Exact point-mode rectangle holonomies cancel the complete translation endpoint.

This closes the pairwise baseline question only. It does not classify all admissible paths or settle positive-duration segment-flow excursions. The extension target remains open.
