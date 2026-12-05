# SABNAM Research Notebook

This notebook records the evolution of the research. Keep entries chronological; do not erase failed approaches. Add new dated entries rather than rewriting historical observations.

## Entry 000 — Project initiation

**Date:** 2026-12-05  
**Researcher:** Md Safarujjaman  
**Status:** Initial concept

### Origin of the idea
The project began with an interest in the oloid and its continuous rolling motion. The intended mathematical direction combines geometry, complex-valued algebra, continuous transformations and reversibility. A possible later interest is whether a resulting mathematical problem could have computational or cryptographic applications.

### Initial research hypothesis
An oloid-inspired geometric state model may provide a useful setting in which to investigate coupled spatial and complex-valued continuous dynamics, reversible evolution and conserved quantities.

This is a hypothesis for investigation, not an established result.

### Initial mathematical reference
The standard complex differential equation

    dz/dt = i * omega * z

has solution

    z(t) = z(0) * exp(i * omega * t).

For real constant omega, it preserves |z| and can be reversed by evolving for negative time. This is established mathematics and is used as a reference example only.

### Initial questions
1. What is the precise geometric construction and configuration space of the oloid?
2. What equations describe its rolling motion under clearly stated constraints?
3. How should orientation and position be represented?
4. What complex-valued state should be coupled to the geometry?
5. Which properties are invariant under the proposed evolution?
6. Under what conditions does a unique inverse evolution exist?
7. Does the resulting construction reduce to known mathematics?

### Assumptions not yet justified
- That the oloid is the best geometric inspiration for the intended mathematics.
- That coupling complex variables to oloid kinematics will produce a nontrivial new result.
- That any resulting structure will be useful for cryptography.

These assumptions must be tested rather than accepted.

### First action
Complete the annotated literature review and formalize the oloid geometry before proposing a new coupled equation.

---

## Entry template

Copy this template for every new research session.

### Entry NNN — [Short title]

**Date:** YYYY-MM-DD  
**Researcher:**  
**Status:** Idea / Definition / Hypothesis / Conjecture / Numerical observation / Proof / Refuted

#### 1. Question
What exact question is being investigated?

#### 2. Existing knowledge
Which known definitions, theorems or papers are relevant? Include citations.

#### 3. Proposed definition or equation
Write every symbol, domain, parameter, unit and assumption.

#### 4. Derivation
Show the reasoning step by step. Do not skip algebraic transformations.

#### 5. Examples
Record hand-worked examples and edge cases.

#### 6. Computational experiment
Record code version, software versions, parameters, random seed and commands.

#### 7. Results
Separate observed numerical behaviour from proven statements.

#### 8. Counterexamples and failure cases
What did not work? What would falsify the conjecture?

#### 9. Conclusion
What is established, what remains uncertain, and what is the next test?

#### 10. References
List sources and the specific claims they support.
