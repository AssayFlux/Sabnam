# SABNAM Masterplan

**Full name:** Spatial Algebra and Bidirectional Nonlinear Analytical Mechanics  
**Repository:** AssayFlux/Sabnam  
**Researcher:** Md Safarujjaman  
**Controlled branch:** `Alpha`  
**Scope decision:** 2026-12-06 — mathematical and computational research only

## 1. Mission

Investigate precise mathematical structures arising from oloid-inspired geometry, rigid-body kinematics, matrix-valued internal states, transport, invariants and numerical dynamics. Establish what follows from explicit assumptions, compare it with established mathematics, and implement reproducible computational models.

Novelty and cryptographic relevance are research questions, not assumptions.

## 2. Controlling scope

Physical specimen validation is explicitly out of scope. The oloid is a mathematical reference geometry. No measured specimen, material/friction calibration, specimen-specific traction law, motion-capture trajectory or physical experiment is required or may be claimed.

The binding project policy is [COMPUTATIONAL_ONLY_SCOPE.md](research/COMPUTATIONAL_ONLY_SCOPE.md). The active execution plan is [ROADMAP.md](ROADMAP.md).

## 3. Mathematical architecture

### 3.1 Geometry and configuration

The reference body is the convex hull of two congruent circles in perpendicular planes. Its support function and active support faces define the geometric contact reference. Poses lie in (SE(3)); spatial and body twists must be distinguished using the appropriate adjoint transformation.

### 3.2 Contact kinematics

Point contact and nondegenerate segment contact are separate cases. For a segment with endpoints (x_0,x_1), a spatial twist satisfies no slip along the full segment precisely when
[
omega_s	imes(x_1-x_0)=0,qquad
v_s=-omega_s	imes x_0.
]
This is an instantaneous kinematic condition, not a force law or a complete time-evolution model.

### 3.3 Reduced mechanics

The two-uniform-thin-lamina model and homogeneous-solid convex-hull model are distinct idealizations. Their inertia tensors and reduced Lagrangians must never be mixed. Their assumptions and derivations are maintained in the dedicated reduced-Lagrangian research note.

### 3.4 Matrix algebra and transport

The internal matrix state lies in (M_2(mathbb C)). Pauli coordinates and the SU(2) double cover of SO(3) provide the standard conjugation action
[
X(t)=U(t)X(0)U(t)^dagger.
]
This is established representation theory, not a new algebra. A path-dependent connection is a conditional mathematical extension; current geometry alone does not select a unique physical connection.

### 3.5 Distinct contact solvers

- The compliant finite-site contact model is a regularized continuous-time ODE. Its existence/uniqueness result applies only to the specified vector field.
- The finite-contact frictionless Newton-restitution solver is an instantaneous impact map.
- Neither is a general rigid Coulomb hybrid solver, and no theorem is transferred between these models.

## 4. Evidence discipline

Every statement must be labelled accurately as one of:
- established result from prior literature;
- modelling definition or assumption;
- proved proposition/theorem;
- conjecture;
- numerical observation;
- implemented behaviour;
- independently benchmarked result;
- independently reviewed result;
- not established.

A passing test or CI job is not proof of mathematical novelty, universal numerical stability or security. Numerical experiments are simulations, not physical observations.

## 5. Two-step completion programme

Step 1 implementation is consolidated in [SABNAM_COMPLETE_MATHEMATICAL_REFERENCE.md](research/SABNAM_COMPLETE_MATHEMATICAL_REFERENCE.md), with source/equation/test mapping and numerical remediation records. Step 2 implementation is consolidated in the research architecture diagrams, reproducibility protocol, manuscript workspace and citation/archive metadata.

The implementation record is [STEP_1_AND_2_IMPLEMENTATION_RECORD.md](research/STEP_1_AND_2_IMPLEMENTATION_RECORD.md). The user-requested test and assessment phase is deliberately separate and has not been substituted by a documentation claim. The canonical sequencing is in [ROADMAP.md](ROADMAP.md).

## 6. Current limitations

- No general rigid frictional hybrid contact solver.
- A test-only independent three-contact LCP oracle and closed-form two-contact oracle have been added; execution on the final consolidated head and broader independent benchmarking remain pending.
- Near-singular contact sets have targeted regressions; wider conditioning diagnostics and property studies remain pending.
- A stiff linear-contact reference case has been added; broader stiff-system comparisons and convergence studies remain pending.
- No independent mathematical proof or novelty review has been completed.
- No cryptographic primitive or hardness proof exists.

## 7. Security boundary

Cryptography is a separate, conditional future direction. A candidate requires a finite bit-level problem, threat model, security definition, concrete parameters, defensible hardness assumption or reduction, classical/quantum attack analysis and independent cryptanalysis. Geometry, complex numbers, SU(2), reversibility and high runtime do not establish cryptographic hardness.

## 8. Publication integrity

The current manuscript is a draft. No new theorem is promised in advance. If candidate results are standard, attribute them; if equivalent to prior work, record the equivalence; if a conjecture fails, preserve the counterexample. An expository, computational or software contribution is preferable to an unsupported originality claim.


## v0.1.0 Mathematics Foundation status — 2026-12-06

Publication branch: `Publication/Mathmatics-Foundation/v0.1.0`. Exact-head CI run 47608136308 passed all four Python jobs; Python 3.12 recorded 196 tests passed, 14 examples, benchmark/figure generation, package build and Twine checks. The exact tested publication commit and artifact IDs are recorded in `research/TEST_EXECUTION_REPORT.md`.

The release is a mathematics/computational foundation. Internal proof/claim and bibliography audits are documented; independent specialist proof review and novelty review remain open. No generally novel theorem or post-quantum security result is claimed. The old annotated `v0.1.0` tag target is preserved on `Archive/pre-foundation-v0.1.0`; the replacement tag must point to the final frozen publication SHA. Zenodo deposit and DOI assignment remain owner actions after tagging.
