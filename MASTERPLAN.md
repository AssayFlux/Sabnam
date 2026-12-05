# SABNAM Masterplan

**Full name:** Spatial Algebraic Basis for Nonlinear Analysis of Motion  
**Project:** AssayFlux/Binary  
**Researcher:** Md Safarujjaman  
**Version:** 1.3 (three-step reference construction documented)  
**Status:** Exploratory research programme

## 1. Mission

Develop and investigate a mathematically precise framework inspired by spatial geometry and the rolling motion of the oloid. The research will explore the relationship between geometric configurations, algebraic and complex-valued states, transformations, reversibility, and invariants.

The objective is to discover whether this programme leads to useful new mathematical definitions, theorems, algorithms, or applications. Novelty and cryptographic relevance are questions to be tested, not assumptions.

## 2. North-star research question

Can a spatial configuration be paired with an internal algebraic state through a precisely defined mathematical structure, and can transformations on that structure yield properties that are rigorously characterized and genuinely distinguishable from existing mathematics?

## 3. Scope and non-goals

### In scope
- Oloid geometry, pose, contact and rolling kinematics.
- Configuration spaces and geometric representations of orientation.
- Complex vector spaces and candidate algebraic structures.
- Geometry–algebra coupling, if mathematically justified.
- Transformations, continuous-time dynamics, invariants and reversibility.
- Reproducible Python experiments and mathematical proofs.
- Later evaluation of scientific and computational applications.

### Explicit non-goals at the current stage
- Claiming that SABNAM is already a new branch of mathematics.
- Claiming the baseline complex rotation is original.
- Assuming that pairing geometry with complex values creates novelty.
- Designing or deploying encryption before a defensible hard problem exists.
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

## 5. Three-step mathematical construction

The initial mathematical build is divided into three explicit steps. These are research stages, not a promise that all desired properties will exist.

### Step 1 — Define the state space (formal proposed baseline)

For a fixed reference body \(B\) and integer \(m\geq1\), define

\[
\boxed{\mathcal M_m=SE(3)\times\mathbb C^m,\qquad
\mathsf X=(T,z).}
\]

Here \(T=(R,p)\) is the rigid-body pose, with \(R\in SO(3)\) and \(p\in\mathbb R^3\); \(z\in\mathbb C^m\) is an internal complex-valued vector. The real dimension is \(6+2m\).

For the oloid reference, the fixed body is the convex hull of two congruent circles in perpendicular planes, specified in the Step 1 document. The \(\mathbb C^m\) factor is presently only a vector space: no new multiplication or coupling is assumed.

**Deliverable:** [Step 1 — Mathematical State Space](research/MATHEMATICAL_STEP_1_STATE_SPACE.md).

**Status:** Proposed modelling definition using standard mathematical ingredients. Not a novelty claim. It defines configuration plus internal data, not a complete second-order mechanical phase state.

**Validation still required:** verify the oloid coordinate convention against primary literature; check frame conventions; decide whether the chosen internal space is justified.

### Step 2 — Define the algebra and interaction (not started)

Tasks:
- Decide whether the internal state should remain \(\mathbb C^m\) or carry an additional algebraic operation.
- If an operation is proposed, define its domain, codomain, identities and inverses where applicable.
- Test closure, associativity, distributivity, continuity and other axioms only where relevant.
- Define a geometry–algebra interaction only after its mathematical purpose is clear.
- Compare every candidate with known algebras, representations, bundles, actions and coupled systems.

**Exit gate:** precise definitions, nontrivial worked examples, counterexample search and a documented literature comparison. No novelty claim without evidence.

### Step 3 — Define transformations and prove properties (not started)

Tasks:
- Define a transformation or evolution law on the chosen state space.
- State its domain, regularity assumptions and valid parameter range.
- Establish existence and uniqueness where a differential equation is used.
- Define reversibility precisely and determine whether an inverse exists.
- Propose invariants and prove preservation or record counterexamples.
- Distinguish exact mathematical reversibility from numerical reversibility.

**Exit gate:** at least one fully specified model with proved properties or a transparent account of why the proposed properties fail.

## 6. Wider research work packages

### WP0 — Project governance and mathematical notebook
Maintain this masterplan, North Star, glossary and dated notebook. Give each candidate equation an identifier and version. Label every statement by its epistemic status.

**Exit gate:** every active claim has a precise status and source or derivation.

### WP1 — Literature and prerequisite audit
Study oloid construction and kinematics, rigid-body motion and \(SE(3)\), differential equations, dynamical systems, complex linear algebra, Lie groups, differential geometry, geometric mechanics and reversible computation.

Build an annotated bibliography and identify the exact gap, if any.

**Exit gate:** a reviewed literature map and a defensible research question.

### WP2 — Validate the geometric reference model
Verify the oloid construction, coordinate conventions, pose representation, contact conditions and rolling constraints. Distinguish pure rolling, slipping and unconstrained motion.

**Exit gate:** an internally consistent geometric model with sources, assumptions and tests.

### WP3 — Computational experiments
Implement reference models and candidate equations. Compare numerical and analytical solutions where possible. Measure reconstruction error, invariant drift and stability. Record versions, parameters, seeds and commands.

**Exit gate:** reproducible experiments with tests and limitations.

### WP4 — Novelty assessment and theorem development
Search for equivalent formulations, state conjectures precisely, attempt proofs and counterexamples, and seek independent mathematical review.

**Exit gate:** a scoped original result supported by proof and review, or an honest report that the candidate is known or unsuccessful.

### WP5 — Scientific publication
Prepare a manuscript with related work, precise definitions, proofs, experiments, limitations and references. Publish only when it accurately distinguishes established theory from original contribution.

### WP6 — Python package and release
Keep the API aligned with the mathematics; maintain tests, documentation and supported Python versions; build and test distributions in a clean environment. Publish only after release review.

### WP7 — Optional cryptographic research
This phase is conditional. It requires a precisely defined computational problem, attacker model, defensible hardness argument, assessment of classical and quantum algorithms, and independent cryptanalysis. No experimental construction is to protect real data.

## 7. Milestone sequence

| Milestone | Completion evidence |
|---|---|
| M0 — Governance | Masterplan, North Star and notebook |
| M1 — State space | Step 1 specification and internal consistency review |
| M2 — Literature baseline | Annotated bibliography and gap statement |
| M3 — Geometry baseline | Verified oloid definition, coordinates and constraints |
| M4 — Algebraic baseline | Defined state operations and verified properties |
| M5 — Dynamics baseline | Evolution law and reversibility analysis |
| M6 — Computational baseline | Reproducible simulations and test suite |
| M7 — Mathematical result | Proof, counterexample or known-result comparison |
| M8 — Manuscript | Audited research paper |
| M9 — Software release | Tested package and release review |
| M10 — Application review | Independent assessment of any proposed application |

Milestones are gates, not calendar promises. Documentation alone does not complete a mathematical validation gate.

## 8. Current position and next actions

**Completed in the documentation:** Step 1 has a formal candidate state-space definition, coordinate conventions, dimension count, assumptions and explicit limitations.

**Not yet completed:** literature verification, independent review of the state-space choice, Step 2 algebra construction, Step 3 transformations, and any proof of novelty.

**Next:** perform the focused literature comparison for the product state \(SE(3)\times\mathbb C^m\), validate the oloid coordinate model, then begin Step 2 without presuming a new algebra exists.

## 9. Definition of success

SABNAM succeeds scientifically by producing precise definitions, correct proofs, reproducible results and a transparent account of what is new and what is established. It does not succeed merely by producing complicated equations, large codebases, or security claims.
## Step 2 status — documented baseline

The internal factor is now specialized to \(\mathcal A=M_2(\mathbb C)\cong\mathbb C^4\), giving the working state space \(SE(3)\times M_2(\mathbb C)\) of real dimension 14. Spatial orientation acts by \(\alpha_R(X)=U_RXU_R^\dagger\), using the standard double cover \(SU(2)\to SO(3)\). Translation acts trivially in this reference model. The algebra and action are established mathematics, not a novelty claim. See [Step 2 specification](research/MATHEMATICAL_STEP_2_ALGEBRA_AND_ACTION.md).

**Remaining validation:** verify conventions, check the group-action identities and implementation, and compare with representation theory and geometric mechanics. Step 3 dynamics have not started.



## Step 3 status — reference dynamics completed

For a prescribed pose path \(T(t)\), define the spatial twist by \(\widehat{\xi}_s=\dot T T^{-1}\), and lift the orientation to \(U(t)\in SU(2)\) with \(\Omega=\dot U U^\dagger=-\frac{i}{2}\omega_s\cdot\sigma\). With \(Y=U^\dagger XU\), the transport identity is

\[
\dot X-[\Omega,X]=U\dot YU^\dagger.
\]

The baseline choice \(\dot Y=0\) gives

\[
\dot T=\widehat{\xi}_sT,\qquad
\dot X=-\frac{i}{2}[\omega_s\cdot\sigma,X].
\]

This prescribed-path transport is explicitly invertible. It preserves trace, determinant, spectrum and Frobenius norm. In Pauli coordinates it is \(\dot a=0,\ \dot w=\omega_s\times w\). These are standard consequences of rigid-body kinematics and unitary conjugation, not novel SABNAM results.

The no-slip contact condition for a material point \(b\) in contact with a fixed plane is \(v_s+\omega_s\times(Rb+p)=0\), with the contact set and non-penetration conditions defined in the Step 3 document. Oloid-specific contact constraints must be compared with Kuleshov et al. (2011), who already analyzed horizontal-plane oloid motion and reported integrable no-slip constraints.

See [Step 3 specification](research/MATHEMATICAL_STEP_3_DYNAMICS_REVERSIBILITY_INVARIANTS.md).

**Three-step reference framework:** documented.  
**Original SABNAM theorem, invariant, or oloid-specific coupling:** not yet established.  
**Next phase:** literature comparison, reproduce known oloid kinematics, then investigate whether a justified contact-dependent coupling yields anything mathematically new.
