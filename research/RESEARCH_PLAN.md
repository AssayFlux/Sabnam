# SABNAM Research Plan

**Working expansion:** Spatial Algebraic Basis for Nonlinear Analysis of Motion  
**Project:** AssayFlux/Binary  
**Researcher:** Md Safarujjaman  
**Status:** Exploratory proposal; no new theorem or cryptographic security claim has yet been established.

## 1. Research vision

SABNAM is a proposed research programme investigating mathematical systems inspired by the geometry and rolling motion of the oloid. The intended combination is:

- spatial geometry and rigid-body configuration;
- complex-valued and algebraic state representations;
- continuous-time transformations (flows);
- reversibility and conservation laws;
- computational experiments followed by mathematical proofs.

The oloid is an inspiration and a concrete geometric model, not evidence that the proposed framework is new.

## 2. Core research question

Can we define a useful family of coupled geometric and algebraic continuous transformations whose evolution is mathematically well-posed, reversible under explicit conditions, and characterized by provable invariants?

## 3. Initial mathematical model

Use a state of the form

    X(t) = (q(t), R(t), z(t), p(t))

where q is position, R is orientation, z is a complex-valued state, and p is an optional auxiliary state. The exact state space and constraints remain to be specified.

A general continuous evolution is written

    dX/dt = V(X), for an autonomous system.

If the associated initial-value problem has a unique solution on the interval of interest, its flow map may be denoted by Phi_t. The flow property is

    Phi_(t+s) = Phi_t o Phi_s,

where defined. For non-autonomous systems, a two-time evolution map is needed instead. Reversibility means that Phi_(-t) is the inverse of Phi_t on the same domain:

    Phi_(-t)(Phi_t(X_0)) = X_0.

These are standard dynamical-systems concepts and are baseline requirements, not claimed discoveries.

## 4. Complex-plane baseline

Begin with the standard equation

    dz/dt = i * omega * z,

for constant real angular velocity omega. Its solution is

    z(t) = z(0) * exp(i * omega * t).

It preserves |z| and is inverted by evolving for negative time. This provides a test case for numerical implementations and notation. It is not proposed as a new cryptographic primitive.

## 5. Research stages

### Stage A — Literature and definitions
- Study oloid geometry, rigid-body kinematics, differential equations, Lie groups, complex analysis, and reversible dynamical systems.
- Define the exact oloid configuration space and constraints.
- Maintain a glossary and distinguish established results from hypotheses.

### Stage B — Mathematical construction
- Propose candidate state spaces and transformations.
- State domain, regularity, uniqueness, and invertibility conditions.
- Define candidate conserved quantities and prove or refute conservation.
- Compare every construction with known flows, group actions, Hamiltonian systems, and geometric mechanics.

### Stage C — Computational exploration
- Implement reference equations.
- Compare numerical trajectories with analytic solutions where available.
- Measure numerical reversibility error and invariant drift.
- Use randomized and property-based tests to search for counterexamples.
- Treat numerical evidence as evidence, not proof.

### Stage D — Novelty and proof assessment
- Search the mathematical literature for equivalent definitions and results.
- Form precise conjectures.
- Prove theorems or document counterexamples.
- Obtain independent review before describing any result as novel.

### Stage E — Applications
- Explore simulation and reversible computation first.
- Only investigate cryptography if a precisely stated computational problem emerges with a credible hardness rationale.
- Do not infer cryptographic security from complexity of notation, geometric appearance, invertibility, or a large parameter space.
- Compare against established cryptographic assumptions and known classical and quantum attacks.

## 6. Initial milestones

1. Complete annotated literature review.
2. Specify the oloid configuration and rolling constraints.
3. Define the state space and candidate flow.
4. Establish well-posedness and reversibility conditions.
5. Identify and prove at least one nontrivial property, or record why a candidate fails.
6. Validate numerical experiments and tests.
7. Prepare a research manuscript with clear novelty boundaries.
8. Release the Python research package after reproducible tests and metadata review.

## 7. Success criteria

A successful early result is a precise definition plus a correct proof, counterexample, or reproducible characterization. A successful software release is a tested implementation of documented mathematics. Neither by itself establishes cryptographic security.

## 8. Research integrity

- Label conjectures, hypotheses, established facts, and original results separately.
- Cite prior work and acknowledge independent contributions.
- Preserve failed experiments and negative results.
- Do not claim "unbreakable", "quantum-proof", or a quantified attack cost without a defensible model and evidence.
- Version equations and software together so results can be reproduced.
