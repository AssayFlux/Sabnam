# SABNAM — Computational Research Roadmap

**Project:** AssayFlux/Sabnam  
**Official expansion:** Spatial Algebra and Bidirectional Nonlinear Analytical Mechanics  
**Researcher:** Md Safarujjaman  
**Controlled branch:** `Alpha`  
**Effective scope decision:** 2026-12-06  
**Status:** v0.1.0 candidate; test/benchmark execution and internal assessment performed; external review and immutable release tag remain open

The binding scope is [COMPUTATIONAL_ONLY_SCOPE.md](research/COMPUTATIONAL_ONLY_SCOPE.md). The consolidated equations are in [SABNAM_COMPLETE_MATHEMATICAL_REFERENCE.md](research/SABNAM_COMPLETE_MATHEMATICAL_REFERENCE.md). The architecture diagrams are in [SABNAM_RESEARCH_ARCHITECTURE.md](docs/SABNAM_RESEARCH_ARCHITECTURE.md).

## Governance

1. Repository changes only on `Alpha`.
2. Inspect live head and current file SHA before writes.
3. State assumptions and conventions before equations or implementation.
4. Keep the reduced, supplied-wrench, compliant and impact models separate.
5. Separate proofs, implementation, tests, benchmarks and external review.
6. Preserve counterexamples and negative results.
7. No unsupported novelty, completeness, physical-validation or cryptographic-security claims.

## Step 1 — Mathematical and computational foundation

**Implementation and baseline verification:** complete for the tested candidate snapshot; broad parameter studies remain open.

- Oloid convex-hull geometry, support minimum, signed gap and point/segment support-face classification.
- Spatial-twist convention and point/segment no-slip compatibility, with explicit proof.
- Standard matrix algebra, Pauli coordinates, SU(2)/SO(3) lift and conjugation action.
- Prescribed-path transport, inverse map, invariants and endpoint-history limitation.
- Contact-axis degree/winding definition and branch-specific zero-winding proof.
- Separate thin-lamina and homogeneous-solid reduced mechanics.
- Newton–Euler supplied-wrench baseline.
- Regularized compliant finite-site ODE and scoped well-posedness/dissipation result.
- Frictionless finite-contact instantaneous impact LCP.
- Numerical methods, conditioning and failure boundaries documented.
- Source/equation/test traceability and independent small-system LCP oracle added.

## Step 2 — Research consolidation and release preparation

**Research manuscript and release preparation:** consolidated; external review and final tag resolution remain open.

- One controlling mathematical reference.
- One research architecture diagram set.
- Reproducibility protocol and canonical run commands.
- Research manuscript and bibliography workspace.
- Literature/equivalence and novelty boundaries.
- Citation/archive metadata aligned to candidate `0.1.0`.
- Publication and archive checklist.
- Explicit release limitations and no physical validation requirement.

## Verification and assessment — executed with remaining research gates

The exact-head test matrix, worked examples, package build, metadata validation, analytic stiffness sweep and deterministic benchmark campaign have now been executed. Reports record exact commits and limitations. Broader benchmark families and external proof/novelty review remain open; do not confuse internal audit with external peer review.

## Exit and release integrity

A step is not verified complete merely because its documentation exists. Verification requires execution evidence. Independent mathematical review and independent novelty assessment require external reviewers and remain separate. The package metadata is set to candidate 0.1.0. A historical `v0.1.0` tag points to an earlier snapshot; do not move it without an explicit decision. No current-snapshot GitHub Release, Zenodo DOI or journal submission is asserted.


## Cryptography research — exploratory Alpha subprogramme

The cryptography direction is now an active falsification programme, not an implemented security feature.

Completed local research steps:
- Derived the point-contact translational one-form from the no-slip equation and proved nonzero local curvature.
- Implemented the exact closed-rectangle holonomy and identified easy flat/abelian restrictions.
- Added a rational-quaternion word experiment and exact classical attack baselines.
- Added finite coordinate-edge path blocks on the local point-contact chart. Edge integrals are exact rational expressions plus named arctangent terms; endpoint records include orientation, horizontal translation and contact height.
- Added independent midpoint-quadrature checks, reverse-edge cancellation, rectangle consistency, quaternion norm and bounded formal-preimage tests.

Open gates:
1. Extend the initial six-control collision census to larger alphabets and word lengths; extend beyond the implemented adjacent-same-axis reduction to search for broader path normal forms and measure reconstruction complexity.
2. Expand beyond the local smooth point-contact chart without silently crossing segment-contact modes.
3. Determine whether any justified coupling to the internal matrix state exists; do not invent one to obtain noncommutativity.
4. Measure exhaustive, meet-in-the-middle, algebraic and optimization attacks on the finite path family.
5. Define a security game and quantum threat model only if a meaningful hard average-case problem survives.

The detailed current status is [CRYPTOGRAPHY_RESEARCH_PROGRAM_ALPHA.md](research/CRYPTOGRAPHY_RESEARCH_PROGRAM_ALPHA.md). No cryptographic primitive or post-quantum result is established.

## Explicitly out of scope

Physical specimen acquisition/characterization, measured material or friction properties, specimen-specific traction calibration, measured trajectories, held-out physical runs and experimental validation are not pending tasks. The oloid is a mathematical reference geometry; simulations are not measurements.

## Security boundary

No cryptographic primitive, hardness reduction or post-quantum security result is established. Any later cryptographic programme needs a finite bit-level problem, threat model, formal security definition, concrete parameters, a defensible hardness basis and independent cryptanalysis.


## Current candidate evidence

- Tested implementation snapshot: 2d5aa8e9aeff97b7029b3c1ad28696c41fa9db23.
- GitHub Actions run: 47605894403; Python 3.10–3.13 matrix passed.
- Python 3.12: 196 tests passed; 14 worked examples passed.
- Source distribution and wheel for package 0.1.0 built and passed Twine checks.
- Numerical benchmark JSON and three SVG figures generated and archived.
- Current manuscript, audit and release documentation updates require one final exact-head CI run before a release snapshot is frozen.

The historical v0.1.0 Git tag points to an earlier snapshot. Do not move it without explicit resolution. The package metadata currently identifies the candidate as 0.1.0, but it is not yet tagged or published.
