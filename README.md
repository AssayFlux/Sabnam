# SABNAM

### Spatial Algebraic Basis for Nonlinear Analysis of Motion

**A mathematical research programme by Md Safarujjaman**  
**Repository:** AssayFlux / Sabnam  
**Research status:** Exploratory research; reference construction documented  
**Software status:** Pre-alpha; limited reference implementation

---

## The idea

SABNAM investigates a question at the intersection of geometry, algebra and motion:

**Can the changing spatial configuration of a rolling body be connected to an internal mathematical state in a way that produces a precise, useful and provably interesting transformation system?**

The oloid is the geometric inspiration. Complex numbers and matrix algebra provide candidate internal descriptions. Continuous transformations provide the language for motion. Reversibility and invariants are properties to investigate, not assumptions to build into a conclusion.

The project is intended to develop mathematical understanding first. Possible applications in geometric simulation, mathematical modelling or reversible computation may be considered if justified by results. Cryptography is only a distant conditional possibility and is not a current capability or claim.

## What SABNAM is — and is not

SABNAM is an original research programme and a named modelling investigation maintained by Md Safarujjaman. The research combines selected mathematical ingredients into a coherent sequence of definitions and questions.

That authorship does not mean every ingredient is new. The oloid, rigid-body motion, complex numbers, matrix algebras, Pauli matrices, the SU(2)-SO(3) correspondence and unitary conjugation are established mathematics. The current equations are reference constructions derived from those subjects.

At present, SABNAM is **not**:
- an established new branch of mathematics;
- a proven new algebra or theorem;
- a complete physical simulator of an oloid;
- a validated encryption algorithm;
- a quantum-resistant or unbreakable security system.

The project will claim a mathematical contribution only when a precise result has been compared with prior work and supported by proof or reproducible evidence appropriate to the claim.

## The mathematical construction

The work is organized into three connected steps.

### Step 1 — Describe the state

A rigid body's pose is represented by a rotation and a translation. The candidate internal state is a complex vector. The combined reference space is

\[
\mathcal M_m=SE(3)\times\mathbb C^m.
\]

The oloid supplies a concrete reference shape. At this stage, the product space simply records spatial pose and internal data; it does not assume that one affects the other.

### Step 2 — Give the internal state an algebra

For the first reference model, the internal state is specialized to the ordinary matrix algebra

\[
\mathcal A=M_2(\mathbb C).
\]

A matrix in this algebra can be expressed in the Pauli basis as

\[
X=aI_2+\sigma(w),\qquad a\in\mathbb C,\quad w\in\mathbb C^3.
\]

A spatial rotation acts by unitary conjugation. In Pauli coordinates, this rotates the vector \(w\) in the ordinary three-dimensional sense. This is the standard adjoint representation associated with the double cover from SU(2) to SO(3), used here as a reference model.

### Step 3 — Move the state and examine its properties

For a prescribed differentiable pose path, define its spatial angular velocity and lift the orientation path to SU(2). The internal matrix then has a co-rotating reference evolution:

\[
\dot X=-\frac{i}{2}[\omega_s\cdot\sigma,X].
\]

The equation is equivalent to unitary conjugation along the prescribed path. It therefore has an explicit inverse and preserves standard spectral quantities such as trace, determinant and eigenvalues.

These facts follow from established matrix dynamics. They are not claimed as newly discovered SABNAM laws.

For an actual rolling body, the pose path must also satisfy contact and no-slip constraints. The oloid-specific equations must be reproduced from the existing mechanics literature before any new coupling is proposed.

## A small example: what the transformation does

Imagine a prescribed rotation about the vertical axis with angular speed 2 radians per second. After one quarter of a second, the body has rotated through half a radian.

Start with the internal matrix equal to the first Pauli matrix. Under the reference transport, it becomes a combination of the first and second Pauli matrices, with coefficients equal to the cosine and sine of half a radian.

The internal matrix has rotated with the body. Applying the inverse rotation recovers the starting matrix. Its eigenvalues and matrix norm remain unchanged.

This example explains the current model: it transports internal matrix data consistently with a known orientation path. It does not calculate the oloid's path, discover a new conserved quantity, or conceal information in a difficult-to-invert transformation.

A worked numerical example and a contact-geometry example are documented in the research walkthrough.

## Python package release

The Python distribution is published under the PyPI project name **sabnam** (version **0.1.0**). Install the current release with:

```bash
python -m pip install sabnam
```

The import package remains `sabnam`. This first pre-alpha release contains only the complex-rotation reference implementation described below; the broader matrix and oloid mechanics research is not yet implemented in the package.

## What the software currently does

The Python package provides a small analytic reference implementation for the complex-plane equation

\[
\frac{dz}{dt}=i\omega z.
\]

It can:
- evolve a complex number through a constant angular velocity;
- apply the inverse evolution;
- support negative time as backward evolution.

The implementation is useful for checking the basic idea of a reversible continuous transformation and for providing a simple reference against which future numerical methods can be tested.

The current package now implements a dependency-free floating-point reference layer for:
- complex 2×2 matrix operations and Pauli-coordinate conversion;
- SU(2) rotation lifts and unitary-conjugation transport with an explicit inverse;
- the oloid convex-hull support minimum, signed plane gap, active contact generators and compatible no-slip translation velocity and instantaneous pose derivative for prescribed angular velocity.

It still does **not** implement a full oloid rolling dynamics solver, a mechanically closed trajectory model, symbolic/exact arithmetic, or cryptographic functions. See research/MATHEMATICAL_FOUNDATION_IMPLEMENTATION.md for the equations, scope and tests.

The mathematical specifications are ahead of the software implementation. This distinction is intentional and is tracked in the repository audit.

## How the research is evaluated

Every result is classified as one of the following:

- **Established mathematics:** a known definition, theorem or construction from prior work.
- **SABNAM modelling choice:** a deliberate choice of state, coordinates or assumptions for this investigation.
- **Derived result:** a statement proved from the stated definitions and assumptions.
- **Conjecture:** a precise claim that still needs proof or refutation.
- **Numerical observation:** a result seen in computation, not yet a proof.
- **Original contribution:** a result shown to be distinct from relevant prior work and supported by appropriate mathematical evidence.

A complicated equation is not evidence of novelty. Reversibility is not evidence of computational hardness. Numerical agreement is not a substitute for proof.

## Research direction

The next phase is a literature-led investigation of oloid contact geometry and geometric mechanics. It will first reproduce known rolling results, then ask whether the actual contact geometry justifies an internal-state coupling that is not merely ordinary rotation or a standard matrix flow.

A candidate contribution must have:
1. a precise definition and explicit assumptions;
2. a comparison with related geometry, mechanics, representation theory and matrix dynamics;
3. a statement of what would falsify it;
4. a proof or reproducible characterization;
5. independent review before strong novelty claims.

## Repository guide

| Document | Purpose |
|---|---|
| MASTERPLAN.md | Overall research stages, milestones and current direction |
| NORTH_STAR.md | Mission, core question and research principles |
| research/MATHEMATICAL_STEP_1_STATE_SPACE.md | State-space definition and oloid reference geometry |
| research/MATHEMATICAL_STEP_2_ALGEBRA_AND_ACTION.md | Matrix algebra and spatial rotation action |
| research/MATHEMATICAL_STEP_3_DYNAMICS_REVERSIBILITY_INVARIANTS.md | Time-dependent transport, inverse and invariant audit |
| research/WORKED_EXAMPLES_AND_PURPOSE.md | Worked examples and explanation of what the model does |
| research/LITERATURE_AND_NOVELTY_AUDIT.md | External literature comparison and novelty boundaries |
| research/REPOSITORY_AUDIT_2026-12-05.md | Repository inspection, implementation status and audit findings |
| research/IMPLEMENTATION_TRACEABILITY.md | Maps mathematical statements to software and test coverage |
| research/RESEARCH_NOTEBOOK.md | Chronological research record |
| research/RESEARCH_PLAN.md | Research methodology and next-phase plan |
| research/SECURITY_FOUNDATIONS_AND_MATHEMATICAL_GATES.md | Formal security requirements, corrected reference equations and readiness gates |
| research/MATHEMATICAL_FOUNDATION_IMPLEMENTATION.md | Equations implemented in the Python reference layer and numerical limitations |
| paper/SABNAM_preliminary_research_note.md | Preliminary concept and mathematical summary |
| src/sabnam/ | Python reference implementation |
| tests/ | Automated tests |
| pyproject.toml | Package metadata and development configuration |
| CITATION.cff | Citation metadata |
| LICENSE | MIT software license |

File names above are repository paths, not external references.

## Software and verification status

The package is pre-alpha and currently contains the complex-rotation baseline only. The automated test suite covers the closed-form result, magnitude preservation, inverse recovery, negative-time evolution and rejection of non-finite angular velocity or time.

The repository's GitHub Actions test workflow completed successfully for the audited main-branch commit on 5 December 2026. That workflow checks the configured Python versions and builds a distribution on its designated matrix entry. A passing workflow validates the tested software paths; it does not validate the entire mathematical research programme.

## Authorship, acknowledgement and licence

SABNAM is the research programme of **Md Safarujjaman**. The repository is maintained under the AssayFlux project namespace. Established mathematical results and prior publications are acknowledged in the relevant research documents.

The software is distributed under the MIT License. The license does not turn established mathematical facts or cited third-party research into original SABNAM discoveries.

---

**The guiding principle:** define carefully, compare honestly, calculate reproducibly, and claim originality only when it has been demonstrated.
