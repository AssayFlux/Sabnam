# SABNAM — Computational Research Roadmap

**Project:** AssayFlux/Sabnam  
**Official expansion:** Spatial Algebra and Bidirectional Nonlinear Analytical Mechanics  
**Researcher:** Md Safarujjaman  
**Controlled branch:** `Alpha`  
**Effective scope decision:** 2026-12-06  
**Status:** Implementation phase for Steps 1 and 2 prepared; verification/assessment follows separately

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

**Implementation scope:** consolidated and prepared for verification.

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

**Implementation scope:** consolidated and prepared for verification.

- One controlling mathematical reference.
- One research architecture diagram set.
- Reproducibility protocol and canonical run commands.
- Research manuscript and bibliography workspace.
- Literature/equivalence and novelty boundaries.
- Citation/archive metadata for unreleased `0.2.0.dev0`.
- Publication and archive checklist.
- Explicit release limitations and no physical validation requirement.

## Separate next phase — Tests and assessment

The user requested tests and assessment only after Steps 1 and 2 implementation. Therefore the current implementation record does **not** claim these gates have just been rerun or passed. The next phase must run the full test matrix, all worked examples, package build, metadata validation and numerical benchmark suite against one exact Alpha SHA; inspect every failure; then perform the mathematical, numerical and publication-readiness assessment.

## Exit and release integrity

A step is not verified complete merely because its documentation exists. Verification requires execution evidence. Independent mathematical review and independent novelty assessment require external reviewers and remain separate. No release tag, GitHub Release, Zenodo DOI or journal submission is created by this implementation pass.

## Explicitly out of scope

Physical specimen acquisition/characterization, measured material or friction properties, specimen-specific traction calibration, measured trajectories, held-out physical runs and experimental validation are not pending tasks. The oloid is a mathematical reference geometry; simulations are not measurements.

## Security boundary

No cryptographic primitive, hardness reduction or post-quantum security result is established. Any later cryptographic programme needs a finite bit-level problem, threat model, formal security definition, concrete parameters, a defensible hardness basis and independent cryptanalysis.
