# SABNAM Research Plan

**Official expansion:** Spatial Algebra and Bidirectional Nonlinear Analytical Mechanics  
**Project:** AssayFlux/Sabnam  
**Researcher:** Md Safarujjaman  
**Branch:** Alpha  
**Status:** Mathematical and computational research

## 1. Scope decision

SABNAM is a mathematical and computational research project. Physical specimen validation is explicitly out of scope. The oloid is a mathematical reference geometry; no specimen measurements, physical traction law, material/friction calibration or experiment is required.

The binding policy is [COMPUTATIONAL_ONLY_SCOPE.md](COMPUTATIONAL_ONLY_SCOPE.md). The canonical execution roadmap is [ROADMAP.md](../ROADMAP.md).

## 2. Research question

Can the exact oloid support geometry, contact kinematics and reduced mechanics be combined with an internal algebraic state in a way that yields a precise, useful mathematical statement not already contained in established rigid-body mechanics, Lie-group representation theory, connections, holonomy or matrix-flow literature?

This remains an open research question. An arbitrary connection or visually suggestive formula is not a derived law.

## 3. Existing reference construction

1. **Geometry:** convex-hull oloid support function and active support-face classification.
2. **Kinematics:** spatial twist and point/segment no-slip constraints.
3. **Reduced mechanics:** separate thin-lamina and homogeneous-solid models.
4. **Algebra:** standard complex 2x2 matrices and Pauli coordinates.
5. **Transport:** standard SU(2)/SO(3) lift and unitary conjugation.
6. **Path descriptors:** contact-axis winding on explicitly stated closed, nondegenerate domains.
7. **Numerical models:** regularized compliant-contact ODE and separate frictionless instantaneous impact map.

The construction is a reference framework assembled from established mathematics and project-specific modelling choices. It is not automatically a new mathematical theory.

## 4. Core research work packages

### WP1 — Literature and equivalence audit
Compare each definition, formula and theorem with primary sources in oloid geometry, nonholonomic mechanics, rigid-body contact, Lie groups, SU(2)/SO(3), connections, holonomy and matrix flows.

**Deliverable:** annotated bibliography, equivalence table and bounded novelty statement.

### WP2 — Proof audit
State every domain, regularity condition, convention and hypothesis. Verify algebraic signs, differentiations, boundary cases and theorem dependencies. Preserve counterexamples and failed conjectures.

**Deliverable:** proof notes with explicit theorem status and unresolved questions.

### WP3 — Numerical reliability
Add independent analytical/reference cases, property tests, conditioning diagnostics, dimensional scaling and convergence studies. Separate numerical observations from proofs.

**Deliverable:** reproducible benchmark scripts, outputs, regression suite and limitations record.

### WP4 — Model-specific analysis
Keep ideal reduced mechanics, compliant ODE and instantaneous frictionless impact mathematically distinct. Do not assert a general rigid Coulomb hybrid solver.

**Deliverable:** model-specific assumptions, equations, proof statements and implementation boundaries.

### WP5 — Reproducibility and publication
Maintain traceability from equations to modules, tests, examples, diagrams and manuscript statements. Freeze the exact source snapshot before archival publication.

**Deliverable:** reproducible software/manuscript package and evidence-backed contribution statement.

## 5. Current research results and boundaries

- The point/segment no-slip reduction is proved under the stated rigid-body assumptions.
- The standard SU(2) conjugation transport and its invariants are established mathematics.
- The connection-affine-space observation shows current geometry alone does not select a unique extra connection; this is not claimed as a new differential-geometric theorem.
- The branch-specific contact-axis winding result is restricted to its proved domain.
- The compliant ODE well-posedness result applies only to the specified regularized finite-site model.
- The frictionless impact energy statement applies only to the specified instantaneous normal-impact model.
- No general rigid Coulomb hybrid solver, independently reviewed novel theorem or cryptographic hardness result is established.

## 6. Numerical research priorities

1. Compare multi-contact impact outputs with an independently implemented reference solver.
2. Characterize near-singular and redundant active sets.
3. Add property tests for feasibility, complementarity, momentum balance and energy.
4. Compare adaptive integration with independent smooth and stiff reference solutions.
5. Expand scale-family tests while respecting dimensional units.
6. Publish reproducible configurations and benchmark outputs.

## 7. Two-step execution

The Step 1 mathematical/computational reference and Step 2 manuscript/diagram/reproducibility/metadata artifacts are consolidated. See [STEP_1_AND_2_IMPLEMENTATION_RECORD.md](STEP_1_AND_2_IMPLEMENTATION_RECORD.md) for the implementation inventory and [ROADMAP.md](../ROADMAP.md) for the authoritative sequence.

The author requested that tests and assessment follow implementation of both steps. Accordingly, no latest-head test, example, build or benchmark pass is claimed by this section. The next phase must execute the reproducibility protocol, repair failures and then issue an evidence-based assessment.

## 8. Security research boundary

Any cryptographic application is separate and conditional. It requires a finite bit-level problem, formal threat model and security goal, concrete parameters, a defensible hardness assumption or reduction, attack analysis and independent cryptanalysis. Reversibility or computational cost alone is not security evidence.

## 9. Explicit exclusions

Specimen characterization, physical traction calibration, measured trajectories, material/friction experiments and physical validation are out of scope. Historical experiment files are archival only. Simulated data must be identified as simulation output.


## v0.1.0 Mathematics Foundation status — 2026-12-06

Publication branch: `Publication/Mathmatics-Foundation/v0.1.0`. Exact-head CI run 47608136308 passed all four Python jobs; Python 3.12 recorded 196 tests passed, 14 examples, benchmark/figure generation, package build and Twine checks. The exact tested publication commit and artifact IDs are recorded in `research/TEST_EXECUTION_REPORT.md`.

The release is a mathematics/computational foundation. Internal proof/claim and bibliography audits are documented; independent specialist proof review and novelty review remain open. No generally novel theorem or post-quantum security result is claimed. The old annotated `v0.1.0` tag target is preserved on `Archive/pre-foundation-v0.1.0`; the replacement tag must point to the final frozen publication SHA. Zenodo deposit and DOI assignment remain owner actions after tagging.
