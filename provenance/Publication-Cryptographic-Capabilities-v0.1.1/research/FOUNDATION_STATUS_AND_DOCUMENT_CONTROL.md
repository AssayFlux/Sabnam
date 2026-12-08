# SABNAM Foundation Status and Document Control

**Controlled branch:** `Publication/Cryptographic-Capabilities/v0.1.1` · **Date:** 2026-12-07

## 1. Controlling conclusion

The mathematical foundation is preserved. The latest positive result is a **pairwise full-hybrid constrained homotopy theorem** for the specified strict point-mode loops with fibre winding 1 and 3, under the prescribed-control, piecewise-C1, isolated-transversal-switch convention.

It closes this pairwise endpoint-preserving homotopy question only. It does not classify all hybrid paths, arbitrary positive-duration segment intervals, globally C1 twist continuity, or force-driven dynamics. The cryptographic decision remains **NO-GO for the existing finite candidate**. Stage 2 is blocked; Stage 3 is on hold. No primitive or post-quantum capability is established.

## 2. Results and scope

| ID | Result | Evidence | Limitation |
|---|---|---|---|
| F-01 | Oloid support geometry and exposed point/segment classification | Derivation and tests | Declared two-circle convex-hull model |
| F-02 | Point/segment no-slip compatibility | Kinematic derivation | Prescribed-control, not force law |
| F-03 | Local rolling connection, gauge form and curvature | Independent internal derivation and regression oracle | Declared chart/support branch; external review open |
| F-04 | Segment tie-stratum orbit and translational holonomy | Exact analysis and numerical regression | Stated orbit and frame conventions |
| F-05 | Continuous SU(2) lift | Covering-space theorem and tests | Lift depends on initial lift and path |
| F-06 | Strict point-mode integer winding | Topological result | Invariant only within strict point-mode homotopies |
| F-07 | Winding-1/3 pairwise full-hybrid homotopy | Constructive proof with exact translation closure | Piecewise-C1, isolated transversal point-to-point switches, one-sided translational derivative corners; no segment intervals of positive duration |
| C-01 | Existing finite candidate resists preimage attacks | Not supported | Equivalent-preimage reconstruction on tested families |
| C-02 | Cryptographic primitive / PQ security exists | Not established | No game, reduction, scalable hardness assumption or independent cryptanalysis |

Evidence categories are distinct: proof/derivation; implementation/test; finite numerical observation; internal assessment; open question. Tests do not prove theorems. Internal review is not external peer review.

## 3. Pairwise hybrid homotopy theorem — exact scope

The two documented strict point-mode loops with winding 1 and 3 have equal complete SE(3) endpoints and SU(2) endpoint (-I). The construction:
1. Contracts the based 4-pi orientation bubble stereographically.
2. Uses relative transversality so each intermediate slice has finitely many isolated tie crossings.
3. Integrates the original point no-slip law on each open point-mode interval.
4. Allows a continuous pose and one-sided translational-velocity corner at an isolated transversal switch, as specified by Stage 2.
5. Cancels intermediate endpoint translation error exactly using two independent strict point-mode rectangle holonomies.
6. Fixes the complete SE(3) endpoint throughout the homotopy.

**Exclusions:** no positive-duration segment-flow arcs; no classification of arbitrary hybrid paths with positive-duration segment intervals; no globally C1 twist theorem; no force-driven/frictional dynamics.

Authoritative proof: [FULL_HYBRID_CONSTRAINED_HOMOTOPY_CLASSIFICATION.md](FULL_HYBRID_CONSTRAINED_HOMOTOPY_CLASSIFICATION.md). The earlier arbitrary-tie segment-flow construction was withdrawn because arbitrary tie points were not shown to lie on a common segment-flow integral curve. See [endpoint-closure correction audit](FULL_HYBRID_CONSTRAINED_HOMOTOPY_ENDPOINT_CLOSURE_AUDIT.md).

## 4. Cryptographic interpretation

The theorem is positive mathematics, not cryptography. Strict-mode integer winding is not invariant for this explicit full-hybrid pair. The spinor endpoint is public/predictable. The adjoint map (Xmapsto UXU^dagger) is reversible when (U) is known and identifies (U) with (-U).

The finite encoding has documented equivalent-preimage attacks on tested families. This is bounded evidence about the examined candidate, not a universal impossibility theorem.

Do not claim encryption, KEM, signature, secure hash, one-wayness, collision resistance, formal reduction, average-case hardness, quantum resistance or post-quantum security.

## 5. Authority hierarchy

1. Exact theorem/model: `FULL_HYBRID_CONSTRAINED_HOMOTOPY_CLASSIFICATION.md`, `STAGE_2_GLOBAL_CONTACT_PATH_MODEL.md`.
2. Current decision: `SECURITY_GATE_STATUS.md`.
3. Forward plan: `THREE_STAGE_REMAINING_PLAN.md`.
4. Claim boundaries: `CRYPTOGRAPHIC_ASSUMPTIONS_AND_SECURITY_CLAIMS.md`.
5. Navigation: `CRYPTOGRAPHIC_DOCUMENTATION_MAP.md`.
6. Historical evidence: dated/former-stage reports and provenance snapshots.

## 6. Document classes

| Class | Location | Rule |
|---|---|---|
| Active authority | Root README, this file, gate, plan, assumptions, documentation map | Update together |
| Primary mathematics | Complete reference, Stage 2 model, connection verification, hybrid audits | Preserve derivations; proof-level corrections only |
| Evidence reports | Stage 1–5, attacks, numerical/test reports | Preserve date/scope; add supersession notes |
| Implementation | src, tests, benchmarks, examples, scripts | Bind claims to exact commits |
| Publication workspace | paper, release checklist | No release without authorization |
| Provenance | provenance | Immutable historical snapshots |

## 7. Asset cleanup

The primary record is text, equations, source code, tests and reproducibility data. Decorative animations and duplicate raster renderings are not mathematical evidence and should not be embedded in the research README. Retain vector source figures with a clear explanatory purpose, publication figures with a manuscript role, and scripts/data needed to regenerate them. Remove only redundant, decorative, unreferenced or reproducible assets after auditing references. Record deletions in the changelog. Do not remove tests, derivations, benchmark evidence or provenance.

## 8. Branch safety

Only this branch is writable for the task. Alpha and Mathematics Foundation remain read-only. No PR, merge or new branch. No Zenodo deposit authorized.
