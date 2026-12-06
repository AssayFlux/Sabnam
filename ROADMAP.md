# SABNAM — Computational Research Roadmap

**Project:** AssayFlux/Sabnam  
**Official expansion:** Spatial Algebra and Bidirectional Nonlinear Analytical Mechanics  
**Researcher:** Md Safarujjaman  
**Controlled branch:** `Alpha`  
**Effective scope decision:** 2026-12-06  
**Status:** Computational-only research; no physical specimen validation

The binding scope and acceptance criteria are in [COMPUTATIONAL_ONLY_SCOPE.md](research/COMPUTATIONAL_ONLY_SCOPE.md). This roadmap supersedes the former three-stage plan that made physical validation a Stage 2 gate.

## Governance

1. Make repository changes on `Alpha` only.
2. Inspect the live branch head and current file versions before each write.
3. Define mathematical assumptions before implementation.
4. Keep distinct mathematical models separate; never transfer a theorem between them without proof.
5. Separate proof, implementation, tests, numerical benchmarks and independent review.
6. Never claim novelty, physical validation, general solver completeness or cryptographic security without the required evidence.
7. Update source, tests and documentation together.
8. Preserve counterexamples, negative results and limitations.

## Two-step completion plan

### Step 1 — Mathematical and computational foundation

**Objective:** resolve known correctness/reliability defects and produce a reproducible, independently benchmarked computational foundation.

Work packages:
- Correct adaptive integration failure handling, matrix/inertia conditioning checks and impact-solver tolerance scaling.
- Add regression, property and degenerate-case tests for contact, inertia, integration and impact.
- Add independent analytical/reference benchmarks for multi-contact and reduced dynamics.
- Assess near-singular active sets and classify numerical failure modes.
- Run smooth/stiff convergence studies with reproducible configurations.
- Audit theorem hypotheses and equation-to-code-to-test traceability.
- Reconcile every active document with computational-only scope.

**Exit criteria:** critical defects addressed; regression suite and examples pass; analytical oracles agree; numerical limits and failure modes are explicit; no physical validation requirement remains in active plans; exact-commit CI evidence recorded.

### Step 2 — Research consolidation and release preparation

**Objective:** create a coherent, reproducible mathematical/computational research package.

Work packages:
- Consolidate definitions, notation, model assumptions, derivations, propositions and proof dependencies.
- Complete literature/equivalence comparisons for every proposed contribution.
- Record results as proved, standard, conjectural, numerically observed or not established.
- Finalize manuscript, diagrams, worked examples and benchmark-generation scripts.
- Synchronize README, master plan, research plan, manuscript, citation and archive metadata.
- Freeze the exact reviewed source snapshot; build and validate distributions.
- Prepare release/archive notes with no unsupported claims.

**Exit criteria:** exact source snapshot and manuscript agree; tests, examples, build and metadata checks pass; reproducibility instructions are complete; limitations and independent-review status are explicit.

## Current software and mathematical boundaries

The repository contains ideal oloid support geometry and contact kinematics; two separately declared reduced mass models; standard SU(2)/SO(3) matrix transport; a regularized finite-site compliant-contact ODE; and a finite-contact frictionless Newton-restitution impact map.

The compliant-contact well-posedness result applies only to its stated regularized ODE. The impact map is instantaneous and frictionless. Neither implies a general rigid Coulomb hybrid solver. Standard SU(2), Pauli, connection and holonomy constructions are not original merely by being used in SABNAM.

## Explicitly out of scope

Physical specimen characterization, measured material/friction properties, specimen-specific traction calibration, calibrated physical trajectories, held-out physical experiments and experimental validation are **out of scope**, not blocked milestones. The oloid is a mathematical reference geometry.

## Research and security integrity

No new theorem is promised in advance. Novelty requires exact statement comparison with prior literature and independent review. Cryptographic research remains separate and conditional: no hardness or post-quantum security claim follows from geometry, complex numbers, SU(2), reversibility or computational cost.

## Current remediation record

Known numerical corrections and regression coverage are tracked in [NUMERICAL_RELIABILITY_REMEDIATION.md](research/NUMERICAL_RELIABILITY_REMEDIATION.md). The latest Alpha head and CI status must be checked from GitHub before claiming completion. External mathematical review and an independently maintained general multi-contact benchmark remain evidence tasks; they cannot be self-certified by this repository.
