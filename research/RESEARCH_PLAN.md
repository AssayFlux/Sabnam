# SABNAM Research Plan

> **Controlling scope decision (2026-12-06):** This is a mathematical and computational research programme. Physical specimen validation, specimen-specific traction calibration and experiments are explicitly out of scope. Any older sections below that mention specimen data, physical validation or experimental gates are historical and superseded by [COMPUTATIONAL_ONLY_SCOPE.md](COMPUTATIONAL_ONLY_SCOPE.md) and [the current roadmap](../ROADMAP.md). The oloid is a mathematical reference geometry; simulated data are not measurements.

**Official expansion:** Spatial Algebra and Bidirectional Nonlinear Analytical Mechanics  
**Project:** AssayFlux/Sabnam  
**Researcher:** Md Safarujjaman  
**Status:** Contact-reduced reference theory documented; reachability and novelty investigation in progress

## 1. Research vision

SABNAM investigates whether an oloid-inspired spatial configuration can be paired with an internal algebraic state and connected by a mathematically justified transformation system.

The research combines:
- rigid-body geometry and oloid contact geometry;
- complex-valued and matrix-valued internal states;
- group actions and continuous transformations;
- reversibility and candidate invariants;
- computational experiments, proofs and literature comparison.

The oloid is an established geometric object and its rolling motion has prior literature. It is a reference system, not a claim of discovery.

## 2. Current reference construction

The reference documents now define:

1. **State:** \(SE(3)\times\mathbb C^m\), with an oloid reference body.
2. **Algebra/action:** specialize the internal factor to \(M_2(\mathbb C)\), with the standard SU(2)-based rotation action.
3. **Dynamics:** transport the matrix along a prescribed pose path by unitary conjugation, with explicit inverse and standard spectral invariants.
4. **Contact reduction:** derive the one-dimensional admissible twist in segment-contact mode.
5. **Path descriptor:** define the winding number of a closed planar contact-axis loop.

The construction is a research baseline assembled from established mathematics. The contact-twist reduction and winding descriptor are proved for their stated domains, but their novelty is not established. No new algebra, force-driven rolling law or cryptographic hardness result is claimed.

Read the Step 1, Step 2 and Step 3 mathematical specifications for complete assumptions and derivations. The worked-example guide explains how to interpret the equations.

## 3. Core unresolved question

Can the exact contact geometry of the oloid justify an internal-state transport or coupling that is mathematically meaningful and not reducible to standard rigid-body kinematics, representation theory, connections, or known matrix flows?

This question is open. A new term must be derived from explicit assumptions rather than chosen for appearance.

## 4. Research work packages

### WP1 — Literature audit

Study:
- analytic oloid geometry and rolling development;
- oloid horizontal-plane no-slip kinematics;
- rigid-body motion on SE(3);
- SU(2), SO(3), Pauli matrices and representation theory;
- connections, moving frames and holonomy;
- Lax equations and isospectral matrix flows;
- geometric mechanics and rolling constraints.

**Deliverable:** annotated bibliography, equivalence map and a precise statement of what remains unresolved.

### WP2 — Reproduce published oloid kinematics

Recover the published contact curves and no-slip constraints. State body/world frame conventions, contact-set assumptions and initial conditions. Reproduce at least one analytic or numerical result from the primary literature.

**Deliverable:** derivation, reproducible numerical experiment and comparison with the source paper.

### WP3 — Formulate a justified internal coupling

Ask whether contact geometry, contact-point motion, or another clearly defined physical/geometric quantity should drive the internal state. Compare any candidate with standard covariant derivatives, connections, representations and matrix flows.

**Deliverable:** precise model, derivation from assumptions, special cases, counterexample search and novelty comparison.

### WP4 — Prove or refute properties

For each conjecture, define all domains and regularity assumptions. Test whether a claimed invariant is independent of standard spectral and geometric invariants. Record failed claims and counterexamples.

**Deliverable:** proof, counterexample or documented equivalence to known mathematics.

### WP5 — Implement and validate

Only implement the mathematical model after its definitions are stable. Separate exact formulas from numerical approximations. Test group composition, inverse transport, invariant drift, integration error and reproducibility.

**Deliverable:** tested implementation and documented numerical limitations.

### WP6 — Independent review and publication

Obtain mathematical review and complete a broader literature comparison before presenting any result as original. Prepare a research paper only when a specific contribution can be stated precisely and supported.

### WP7 — Conditional applications

Potential scientific uses may be explored after a mathematical result exists. Cryptography is a separate, conditional research direction requiring a precisely defined hard problem, threat model, defensible security argument and independent cryptanalysis. Reversibility alone does not imply security.

## 5. Scientific status labels

Every repository claim should be classified as:
- established result from prior literature;
- SABNAM modelling choice;
- derived proposition with proof;
- conjecture awaiting proof;
- numerical observation;
- original contribution supported by comparison and evidence.

Do not use “original” to mean merely “written in this repository.”

## 6. Immediate priorities

1. Verify and expand the oloid bibliography.
2. Reproduce published oloid contact geometry and no-slip motion.
3. Decide whether the current state representation is adequate for the actual research question.
4. Identify a precise unresolved coupling problem.
5. Prove or refute the first candidate property.
6. Add matrix and rigid-body code only when the mathematical interfaces are justified.

## 7. Success criteria

A successful research result is a precise, reproducible statement with a proof or defensible characterization and a clear comparison to prior work. A successful software milestone implements documented mathematics and has tests that cover the implemented behaviour.

Neither a large equation nor a passing test suite proves mathematical novelty or cryptographic security.


## 8. New immediate work package — contact-axis reachability

The new reference theory defines the winding number of a closed contact-axis loop, but does not establish which values can be realized by a physically admissible oloid roll.

Tasks:
1. Parameterize the two-point contact axis in the fixed support plane using the published oloid contact coordinates.
2. Derive the admissible orientation evolution and contact-angle evolution with one consistent frame convention.
3. Determine whether the axis angle is monotone, bounded, periodic or able to wind; prove the result or produce counterexamples. Every closed path within the published horizontal-plane contact-axis branch has now been shown to have zero winding because its second component stays strictly positive.
4. Include point/segment mode boundaries and singular parameter values.
5. Compare the result with the integrability and explicit rolling analysis in Kuleshov et al. (2011).
6. If only zero or a fixed winding class is reachable, record that as a no-go result rather than force a nontrivial invariant.

**Exit gate:** classify winding values for all relevant physically admissible oloid trajectories, initial conditions and contact-mode transitions. The published horizontal-plane branch is classified as zero for closed paths within its image; do not overgeneralize this result to other contact modes or geometries.

## 9. Newton–Euler mechanics baseline

A standard rigid-body mechanics layer has been added in `src/sabnam/dynamics.py`. It accepts body-frame inertia and world-frame applied force/torque, rotates inertia into the world frame, and evaluates translational and angular acceleration. Contact-wrench aggregation and a sticking-point velocity residual are also implemented.

This is not yet a closed oloid dynamics model. The contact reaction split and minimum Coulomb coefficient are now evaluated instantaneously for the two-contact reduced branch. Unilateral gap complementarity, impacts, finite contact patches, contact-mode transitions and full trajectory validation remain unresolved. The new derivation and exact conventions are documented in `research/SABNAM_NEWTON_EULER_BASELINE.md`; the two reduced Lagrangians and mass-model distinctions are in `research/SABNAM_OLOID_REDUCED_LAGRANGIAN.md`.

## 10. Reduced one-coordinate model

Reduced Lagrangians are now implemented for two distinct models: a two-uniform-thin-lamina assembly and a homogeneous solid convex-hull oloid. The latter uses the exact principal inertia tensor published by Huisman (2026), reproduced through complete elliptic integrals evaluated by the arithmetic-geometric mean. The generalized inertia and analytic derivative are derived from the published Kuleshov contact kinematics. Neither model has yet been independently validated against measured motion.

See research/SABNAM_OLOID_REDUCED_LAGRANGIAN.md. Tests verify the algebraic derivative, inertia values and the Lagrange equation identity. These checks validate implementation consistency, not the physical mass assumption or novelty.

## 11. Next mechanics work package

1. Keep the homogeneous solid, thin-lamina assembly and any future thin-shell models distinct; never mix their inertias.
2. The homogeneous-solid centre of mass and inertia tensor are now specified from Huisman (2026). A thin-shell inertia remains a separate unresolved model.
3. Formulate the segment-contact traction distribution and determine whether its resultant wrench is unique under the chosen friction law.
4. Implement unilateral contact and friction feasibility, including contact loss and impact handling.
5. Integrate the constrained equations and verify energy, momentum and no-slip residuals under refinement.
6. Compare with Kuleshov et al. and available physical measurements.

**Exit gate:** a reproducible force-driven trajectory with a stated body and contact model, convergence evidence, and independent validation. Until then, the Newton–Euler module is a general mechanics baseline only.

## 12. Theory maturity

The current model is a closed reference construction for ideal segment-contact kinematics and standard matrix transport, with a separate topological descriptor. It is not a complete force-driven mechanical theory. The homogeneous solid convex-hull inertia is implemented from Huisman (2026), and instantaneous two-contact reactions/minimum friction demand are computed on the original open theta branch for both mass models. The signed chi chart now continues the same segment-contact face through the former square-root endpoints, with reduced and 3D pose integrators and both-contact residual checks. Remaining work is to establish reaction/friction feasibility on the signed continuation, compare generalized-speed profiles against ENOC 2011 under recoverable parameters, and derive any genuinely distinct contact modes/impact laws rather than assuming them. Fixed-step RK4 remains a baseline; energy drift and convergence are quantified in tests.


## 13. Validation plan correction — published data limits

The journal article and ENOC conference paper must be treated as different evidence sources. The journal article provides the analytic contact kinematics and contact traces. The ENOC paper adds a qualitative generalized-speed waveform observation in Figure 3: lower and higher initial speeds begin with opposite speed trends, and the waveform changes from two large minima to four smaller minima. The public paper does not provide machine-readable data, a complete parameter table, or enough detail to reconstruct the simulation's mass/inertia and initial conditions unambiguously.

The two-equal-mass-disk geometry is published, but the thin-lamina inertia in SABNAM remains an explicit idealization rather than a verified match to the ENOC simulation. The extended signed-chart integrator passes through the former theta-domain boundary while remaining on the same two-contact support segment. It still cannot be used to claim a full physical cycle because reaction/friction feasibility across the signed path, any distinct contact-mode changes, and the ENOC source parameters remain unresolved.

New validation checks cover the published A/B contact geometry, the contact segment, both contact no-slip residuals, support-plane gaps, quaternion normalization and 3D pose integration refinement. These raise internal verification quality but do not complete independent dynamic validation.

See research/VALIDATION_AND_MILESTONE_GATES.md for the formal evidence ladder and exit gates. The open blockers are source parameter recovery, global unilateral reaction/friction feasibility along the signed branch, any distinct point-contact/free-flight transition laws, independent numerical data or physical measurements, and independent mathematical review.


## 12. M1–M5 resolution (2026-12-05)

The coordinated M1–M5 mathematical resolution is now recorded in [SABNAM_M1_M5_MATHEMATICAL_RESOLUTION.md](SABNAM_M1_M5_MATHEMATICAL_RESOLUTION.md).

- **M1:** targeted literature/equivalence audit resolved; not an exhaustive prior-art search.
- **M2:** a general su(2)-valued connection model and curvature criterion are derived; no unique physical connection follows from current assumptions.
- **M3:** endpoint-factorization no-go, local curvature/holonomy criterion, isospectrality and the stated winding limits are proved or classified under explicit assumptions.
- **M4:** existence, uniqueness, unitarity, continuous dependence and inverse transport are proved for a prescribed regular finite path.
- **M5:** standard invariants are classified; smooth dissipation, hybrid resets and finite-precision reversibility are distinguished.

This closes the mathematical analysis of the current reference model. It does **not** close the research programme's physical-coupling question. The next decisive scientific task is to derive a contact connection from an identified physical internal degree of freedom, a constitutive/variational principle, or a symmetry requirement. Do not insert an arbitrary formula into production code or claim a new physical theory before that derivation and independent review.


---

## 14. Three-stage execution plan and current priority

The detailed and authoritative programme is maintained in [ROADMAP.md](../ROADMAP.md). It replaces any ambiguity between earlier work-package lists and the current engineering/validation sequence.

### Stage 1 — Mathematical and Computational Foundation (active)
Complete the existing reference models through scale-aware numerical tests, independent impact-solver reference cases, randomized/property tests, persistent-contact/friction model specification, hybrid event handling, model-specific proof review, and synchronized documentation. Do not claim the general rigid frictional hybrid engine is complete while these items remain open.

### Stage 2 — Original Theory and Physical Validation
Characterize the actual specimen, measure the relevant geometry/material/contact parameters, calibrate a physically justified traction law, derive any internal SU(2) connection from an explicit physical/geometric principle, validate predictions against held-out measurements, and obtain independent proof and novelty review.

### Stage 3 — Security Research and Release (conditional)
Define a finite computational problem and formal security goal, establish a defensible hardness assumption or reduction, analyse classical and quantum attacks, prove construction correctness/security under stated assumptions, and obtain independent cryptanalysis. If no defensible hard problem emerges, document that negative result and do not claim a cryptographic system.

### Current gate decision
Only Stage 1 is active. The existence-and-uniqueness result for the regularized compliant finite-site ODE is scoped to that ODE; the frictionless impact energy identity is scoped to its specified complementarity law. Neither result closes the general rigid frictional hybrid mechanics problem. Stage 2 and Stage 3 remain future gated programmes.


## 15. Stage 1 close-out and next active research stage

The internal Stage 1 reference-foundation scope is closed. The compliant finite-site ODE and finite-contact frictionless impact map remain distinct models; new tests add a randomized single-contact analytic oracle, mass/inertia covariance and quaternion-antipode invariance. The adaptive integrator documentation now states the SO(3) orientation metric and the maximum-error statistic semantics accurately.

Stage 2 is next: characterize a real specimen, establish material/contact measurements, calibrate a defensible traction law, identify a physical principle for any internal connection, and plan independent validation. The open external multi-contact solver comparison and independent proof review remain quality-assurance obligations. No physical validity, mathematical novelty or cryptographic security is implied by the Stage 1 software gate.


## 16. Stage 2 assessment and gate decision — 2026-12-05

The consolidated decision is in [STAGE_2_COMPLETION_DOSSIER.md](STAGE_2_COMPLETION_DOSSIER.md).

The current work supports a formal underdetermination result: on a fixed principal SU(2) bundle, connections form an affine space, so geometry/contact constraints alone do not choose one additional connection. The existing SU(2) conjugation transport is standard and endpoint-factorized. The literature audit does not clear a new theorem for novelty.

The empirical programme cannot be completed from the current repository state: there are no measured specimen geometry/mass/inertia values, material/contact measurements, calibrated trajectories, raw marker tracks or held-out experiments. The empty intake schema is under experiments/stage2/. Stage 2 is therefore theoretically assessed but not passed. Physical traction calibration, physical coupling identification, experimental validation and independent review remain open.
