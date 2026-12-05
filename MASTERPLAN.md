# SABNAM Masterplan

**Full name:** Spatial Algebraic Basis for Nonlinear Analysis of Motion  
**Project:** AssayFlux/Binary  
**Researcher:** Md Safarujjaman  
**Version:** 1.0 (planning baseline)  
**Status:** Exploratory research programme

## 1. Mission

Develop and investigate a mathematically precise framework inspired by the geometry and rolling motion of the oloid. The research will explore the interaction of spatial geometry, algebraic and complex-valued states, continuous transformations, reversibility, and conserved quantities.

The objective is to discover whether this programme leads to useful new mathematical definitions, theorems, algorithms, or applications. Novelty and cryptographic relevance are questions to be tested, not assumptions.

## 2. North-star research question

Can an oloid-inspired geometric state space be coupled to algebraic and complex-valued variables through continuous transformations for which well-posedness, reversibility, and nontrivial invariants can be rigorously characterized?

## 3. Scope and non-goals

### In scope
- Oloid geometry, pose, contact and rolling kinematics.
- Configuration spaces and geometric representations of orientation.
- Complex variables and algebraic operations.
- Continuous-time dynamical systems and flow maps.
- Invariants, symmetries, reversibility and numerical stability.
- Reproducible Python experiments and mathematical proofs.
- Later evaluation of scientific and computational applications.

### Explicit non-goals at the current stage
- Claiming that SABNAM is already a new branch of mathematics.
- Claiming the baseline complex rotation is original.
- Designing or deploying an encryption algorithm before a defensible hard problem exists.
- Claiming quantum resistance, unbreakability, or million-year security.
- Treating numerical experiments as mathematical proofs.

## 4. Research principles

1. **Definitions before equations:** specify domains, variables, units, constraints and assumptions.
2. **Literature before novelty claims:** compare each construction with known mathematics.
3. **Proof before theorem claims:** distinguish definitions, conjectures, numerical evidence and proved results.
4. **Reproducibility:** version equations, code, parameters, datasets and experiment instructions together.
5. **Negative results matter:** preserve failed hypotheses and counterexamples.
6. **Security discipline:** reversibility and complexity of appearance do not imply cryptographic hardness.
7. **Independent scrutiny:** seek external mathematical and security review before strong claims or deployment.

## 5. Work packages and phase gates

### WP0 — Project governance and mathematical notebook
**Tasks**
- Maintain this masterplan, a North Star document, glossary and dated research notebook.
- Give every candidate equation an identifier and version.
- Label each statement as established fact, definition, hypothesis, conjecture, numerical observation or theorem.

**Exit gate**
- Every active research claim has a precise status and source or derivation.

### WP1 — Literature and prerequisite audit
**Topics**
- Oloid construction, rolling and contact kinematics.
- Rigid-body motion and the configuration space SE(3).
- Differential equations, existence and uniqueness.
- Dynamical systems and flow maps.
- Complex analysis and linear algebra.
- Lie groups, differential geometry and geometric mechanics.
- Reversible computation and numerical integration.

**Tasks**
- Build an annotated bibliography.
- Record what is already known and which notation will be adopted.
- Identify the precise gap, if any, that SABNAM will investigate.

**Exit gate**
- A reviewed literature map and a defensible, narrow research question.

### WP2 — Oloid geometric model
**Tasks**
- Define the oloid from its generating circles or another cited construction.
- Specify coordinate frames, dimensions, pose and orientation representation.
- Derive geometric constraints and contact conditions.
- Distinguish pure rolling, slipping and unconstrained motion.
- Validate the model against published descriptions and independent calculations.

**Exit gate**
- A complete, internally consistent geometric model with assumptions and tests.

### WP3 — Algebraic and complex state model
**Tasks**
- Define the algebraic state variables and their domains.
- Establish how complex values couple to geometric variables.
- Specify candidate operations, identity elements and inverses where relevant.
- Check closure, associativity, continuity and other properties only where applicable.
- Compare the construction with known algebraic structures.

**Exit gate**
- Formal definitions and examples, plus a literature comparison.

### WP4 — Continuous reversible dynamics
**Tasks**
- Define a state space and evolution law.
- State regularity and conditions for existence and uniqueness.
- Define the flow map and its valid domain.
- Derive conditions for inverse evolution.
- Identify candidate invariants and test them analytically.
- Separate exact mathematical reversibility from numerical reversibility.

**Exit gate**
- At least one complete model with proved properties or documented counterexamples.

### WP5 — Computational experiments
**Tasks**
- Implement reference models and candidate equations.
- Compare numerical solutions with analytical solutions when available.
- Measure reconstruction error, invariant drift and numerical stability.
- Use deterministic seeds, documented parameter ranges and reproducible scripts.
- Add unit, property-based and regression tests.
- Record software versions and experiment outputs.

**Exit gate**
- A reproducible experiment suite with tests and a report of limitations.

### WP6 — Novelty assessment and theorem development
**Tasks**
- Search for equivalent or closely related formulations.
- State conjectures precisely.
- Attempt proofs and actively search for counterexamples.
- Ask an independent mathematician to review the definitions and proofs.
- Rewrite or withdraw claims that are not genuinely new.

**Exit gate**
- A clearly scoped original result supported by proof and independent review, or an honest report that the candidate is known or unsuccessful.

### WP7 — Scientific publication
**Deliverables**
- Research manuscript with abstract, motivation, related work, definitions, methods, results, proofs, experiments, limitations and references.
- Reproducibility instructions and versioned code.
- Author and contribution statements.
- Preprint only when the manuscript contains a defensible result or a clearly labelled survey/proposal.

**Exit gate**
- Internal audit complete; manuscript accurately distinguishes established theory from original contribution.

### WP8 — Python package and release
**Tasks**
- Keep mathematical API aligned with the manuscript.
- Maintain supported Python versions, type hints, documentation and tests.
- Build source distribution and wheel.
- Check metadata, license, README, citation file and dependency scope.
- Test installation in a clean environment.
- Configure PyPI Trusted Publishing and publish only after a release review.

**Exit gate**
- Reproducible build, passing CI, tested installation and reviewed release contents.

### WP9 — Optional cryptographic research
This phase is conditional, not guaranteed.

**Entry requirements**
- A precisely defined computational problem.
- A clear parameterization and attacker model.
- Evidence that the problem is not trivially invertible or reducible to a known easy problem.
- Review of classical and quantum algorithms.
- A credible security argument and independent cryptanalysis.

**Tasks**
- Compare against established cryptographic assumptions and post-quantum standards.
- Investigate reductions, parameter selection, leakage, side channels and implementation risks.
- Never use an experimental SABNAM construction to protect real data.

**Exit gate**
- Independent expert assessment supports further research. This is not equivalent to production readiness.

## 6. Milestone sequence

| Milestone | Completion evidence |
|---|---|
| M0 — Governance | Masterplan, North Star, notebook and glossary |
| M1 — Literature baseline | Annotated bibliography and gap statement |
| M2 — Geometry baseline | Oloid definition, coordinate model and constraints |
| M3 — Algebraic baseline | State space, operations and verified properties |
| M4 — Dynamics baseline | Evolution law, existence/uniqueness and reversibility analysis |
| M5 — Computational baseline | Reproducible simulations and test suite |
| M6 — Mathematical result | Proof, counterexample or documented known-result comparison |
| M7 — Manuscript | Audited research paper |
| M8 — Software release | Tested package and PyPI release |
| M9 — Application review | Independent assessment of any proposed application |

Milestones are sequential gates, not calendar promises. A phase is not complete merely because code or documentation exists.

## 7. First 30-day working sequence

### Week 1 — Understand the object
- Read and summarize primary oloid geometry and kinematics sources.
- Draw the generating geometry and define coordinates.
- Start the glossary and bibliography.

### Week 2 — Formalize motion
- Define pose and orientation.
- Determine the relevant rolling constraints.
- Write the state-space model and list assumptions.

### Week 3 — Add algebra
- Define the complex-valued state.
- Study candidate couplings without assuming they are novel.
- Derive simple examples and look for counterexamples.

### Week 4 — First reproducible model
- Implement one explicitly defined model.
- Test numerical forward/backward evolution.
- Measure error and invariant drift.
- Write a short technical report of findings and unresolved questions.

The sequence may take longer if the mathematics requires it. Correctness takes priority over deadlines.

## 8. Current baseline and next action

The repository currently includes:
- A preliminary research note.
- A research plan.
- A Python complex-rotation reference implementation.
- Automated tests and package metadata.

The complex rotation equation is standard mathematics. It is a baseline, not an original SABNAM result.

**Next action:** complete WP1's annotated literature review, then define the oloid geometry and configuration space before proposing a coupled SABNAM equation.

## 9. Definition of success

SABNAM succeeds scientifically by producing precise definitions, correct proofs, reproducible results and a transparent account of what is new and what is established. It does not succeed merely by producing complicated equations, large codebases, or security claims.
