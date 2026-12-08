# SABNAM theorem research — masterplan

**Controlled branch:** `Publication/Novel-Theorem/v0.1.2`  
**Repository:** `AssayFlux/Sabnam`  
**Researcher:** Md Safarujjaman  
**Programme date:** 2026-12-08

## 1. Mission

Build a mathematically correct, source-traceable foundation for SABNAM and determine the strongest theorem that can be proved about admissible hybrid contact paths of the oloid support model. The outcome may be a global classification theorem, a narrower theorem, or a counterexample that rules out the desired classification.

## 2. Scope

The programme has two coupled workstreams:

1. **Repository audit:** extract and assess every mathematical formula and mathematical claim from the frozen Alpha, Mathematics Foundation, and Cryptographic Capabilities source snapshots.
2. **Theorem research:** independently re-prove the restricted point-mode homotopy result, then investigate the larger path space admitting positive-duration segment-contact arcs.

The task is mathematical and computational. Physical specimen validation is not a prerequisite and must not be implied by numerical simulations.

## 3. Governance

- Write only to `Publication/Novel-Theorem/v0.1.2`.
- Do not create branches or pull requests.
- Do not modify the three source branches.
- Preserve provenance snapshots byte-for-byte.
- Inspect the live branch head and expected SHA before each update.
- Use non-forced, expected-SHA ref updates.
- No tags, releases, or DOI changes without a separate explicit instruction.

## 4. Model separation

The following are distinct models and may not be merged by terminology alone:

- support geometry and prescribed-control no-slip kinematics;
- thin-lamina reduced Lagrangian;
- homogeneous-solid convex-hull reduced Lagrangian;
- supplied-wrench Newton–Euler evaluation;
- finite-site regularized compliant-contact ODE;
- finite-contact frictionless impact complementarity problem;
- standard SU(2) transport and the separate translational rolling one-form.

A result proved for one model is not transferred to another without a proof.

## 5. Proof standard

For each formula or claim, record:
1. exact source branch, commit, path, line range and blob SHA;
2. canonical identifier and exact expression;
3. symbol meanings, units, frames, domains and regularity;
4. assumptions and excluded cases;
5. derivation or primary-source justification;
6. independent verification method;
7. implementation mapping and adversarial tests, where applicable;
8. literature relationship and novelty boundary;
9. status and review record.

Statuses must distinguish at least: unreviewed, needs correction, conditionally verified, verified for stated model, standard result, numerical observation, conjecture, and rejected. Passing tests alone never earns theorem status.

## 6. Main theorem question

Let the admissible path class be specified by the support-face mode, no-slip constraints, regularity at junctions, and an endpoint map into (SE(3)). Determine whether two paths with the same complete pose endpoints are homotopic through paths in that class. If the answer depends on whether junctions are piecewise-(C^1) or globally (C^1), state separate theorems.

A complete classification requires both:
- **invariance:** every proposed invariant is constant under the allowed homotopies;
- **completeness:** paths with the same invariant values and endpoint data are homotopic.

The spinor lift, segment orbit phase, translational holonomy, and endpoint pose must not be conflated.

## 7. Stop conditions

Stop and narrow the claim if a counterexample invalidates a proposed invariant, if a required continuation does not exist, or if the path-space definition is inconsistent. Do not repair a failed theorem by silently changing its hypotheses.

## 8. Deliverables

- complete formula occurrence ledger;
- source-branch reconciliation and discrepancy log;
- independently checked geometry, kinematics, mechanics, algebra, topology and holonomy;
- independently reconstructed restricted homotopy proof;
- precise hybrid path-space definition;
- theorem or counterexample with all hypotheses;
- adversarial tests and reproducibility records;
- literature comparison and independent review packet;
- fresh, internally consistent documentation and manuscript workspace.
