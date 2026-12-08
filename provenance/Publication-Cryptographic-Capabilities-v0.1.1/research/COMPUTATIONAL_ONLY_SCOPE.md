# SABNAM — Computational-Only Research Scope

**Effective decision:** 2026-12-06  
**Controlled branch:** `Alpha`  
**Researcher:** Md Safarujjaman  
**Project expansion:** Spatial Algebra and Bidirectional Nonlinear Analytical Mechanics

## 1. Binding scope decision

SABNAM is a mathematical and computational research project. Physical specimen validation is explicitly out of scope. No specimen acquisition, measurement, traction calibration, motion-capture experiment, held-out physical run, or experimental validation is a project exit requirement.

The oloid remains a mathematical reference geometry. It is not a claim that a manufactured specimen has been characterized or experimentally validated. Synthetic numerical experiments are permitted only when labelled as simulations and never as measurements.

## 2. Research objectives

1. Define the mathematical objects, domains, assumptions, conventions and model boundaries precisely.
2. Derive propositions and theorems with complete proofs or record counterexamples/equivalence to known results.
3. Audit novelty against primary literature; do not equate repository authorship with mathematical originality.
4. Implement the defined models with numerically stable algorithms and explicit failure modes.
5. Verify implementations using analytical oracles, independently derived reference cases, property tests, dimensional scaling, convergence studies and reproducible benchmarks.
6. Maintain traceability from equations to code, tests, examples and manuscript claims.
7. Keep cryptographic research separate and conditional. No security or post-quantum claim follows from the current mechanics or matrix transport.

## 3. Model boundaries

The repository currently contains distinct models which must not be conflated:

- ideal oloid support geometry and contact kinematics;
- reduced one-coordinate mechanics under explicitly stated mass idealizations;
- standard SU(2)/SO(3) matrix transport;
- a regularized finite-site compliant-contact ODE;
- a finite-contact frictionless Newton-restitution impact map.

A theorem for one model does not automatically apply to another. The compliant ODE is not rigid Coulomb contact; the instantaneous frictionless impact map is not a persistent-contact simulator. The implementation does not claim a general rigid frictional hybrid solver.

## 4. Two-step completion programme

### Step 1 — Mathematical and computational foundation

- Resolve known source-code and numerical reliability defects.
- Verify inertia, contact and impact calculations across declared numerical scales.
- Add independent analytical/reference cases and near-singular/degenerate tests.
- Run convergence and stability studies for smooth and stiff reference problems.
- Check theorem hypotheses against implementation assumptions.
- Reconcile all documentation with this computational-only scope.
- Produce an audit report and exact-commit CI evidence.

**Exit evidence:** source and tests pass; numerical limitations are explicit; independent analytical benchmarks agree; every mathematical claim has traceable assumptions and proof status. External specialist review remains identified as external evidence, not self-certified.

### Step 2 — Research consolidation and release preparation

- Consolidate definitions, derivations, propositions, proofs and counterexamples.
- Complete the targeted and systematic literature/equivalence review to the extent accessible.
- Finalize diagrams, worked examples, benchmark scripts and generated figures.
- Synchronize README, roadmap, master plan, research notes, manuscript and citation metadata.
- Freeze an exact source snapshot, build distributions, validate metadata and prepare an archive/release record.
- Publish only claims supported by the evidence.

**Exit evidence:** reproducible manuscript/software snapshot, clean CI, complete references, accurate metadata and explicit unresolved limitations.

## 5. Novelty and proof policy

A result is not called new merely because it is formulated in SABNAM. Each candidate contribution must be compared with established geometry, rigid-body mechanics, Lie-group actions, connections, holonomy, matrix flows and numerical analysis. If an independent novelty review has not occurred, say so. If a result is standard, attribute it. If a conjecture fails, preserve the counterexample.

No predetermined new theorem is promised. A valid negative result, equivalence result or carefully scoped computational contribution is preferable to an unsupported novelty claim.

## 6. Cryptography boundary

Cryptography is not part of the current completed mathematical foundation. Any later cryptographic direction requires a finite bit-level problem, threat model, security definition, concrete parameters, defensible hardness assumption or reduction, classical and quantum attack analysis, and independent cryptanalysis. Reversibility, complex numbers, SU(2), geometry and high runtime alone do not establish hardness.

## 7. Explicit exclusions

The following are not required and must not appear as pending project gates:

- physical specimen characterization;
- measured mass, centre of mass or inertia;
- material or friction measurements;
- calibrated physical trajectories;
- physical traction-law identification;
- physical validation or experimental replication.

Historical experiment templates and protocols may remain in Git history or the repository as archived research artefacts, but they are not active inputs or acceptance criteria.

## 8. Status vocabulary

Use these labels precisely: **proved**, **implemented**, **tested**, **numerically benchmarked**, **independently reviewed**, **conjectural**, **not established**, and **out of scope**. Do not use one label as a substitute for another.
