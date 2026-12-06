# SABNAM — Computational Research Status Dossier

**Date:** 2026-12-06  
**Branch:** Alpha  
**Researcher:** Md Safarujjaman  
**Status:** Computational-only scope adopted; no physical validation

## 1. Binding decision

SABNAM is a mathematical and computational research project. Physical specimen validation is explicitly out of scope. No specimen data, traction calibration, material measurements, motion capture, or held-out physical experiment is required for completion.

The oloid is a mathematical reference geometry. Numerical simulation data must be labelled as simulated and must never be represented as physical measurements.

The controlling policy is [COMPUTATIONAL_ONLY_SCOPE.md](COMPUTATIONAL_ONLY_SCOPE.md), and the active two-step plan is [ROADMAP.md](../ROADMAP.md).

## 2. Existing mathematical/software baseline

The repository includes:
- convex-hull oloid support geometry and ideal point/segment contact kinematics;
- reduced one-coordinate mechanics for two separately declared mass idealizations;
- standard complex 2x2 matrix and Pauli-coordinate operations;
- standard SU(2)/SO(3) lifts and unitary-conjugation transport;
- a regularized finite-site compliant-contact ODE with a model-specific well-posedness argument;
- a finite-contact frictionless Newton-restitution simultaneous-impact LCP reference map;
- tests, worked examples, a manuscript draft and equation/code traceability.

## 3. Exact scope boundaries

The compliant ODE theorem applies only to the specified regularized finite-site vector field. The frictionless impact solver is an instantaneous reset map, not persistent rigid contact. The repository does not implement a general rigid Coulomb hybrid solver.

The SU(2) conjugation and connection framework use established mathematics. The connection-under-determination observation does not establish a new differential-geometric theorem. The branch-specific winding result is restricted to its explicitly stated domain. No new theorem has passed independent novelty review.

## 4. Current evidence and remaining obligations

Internal tests and CI support only the tested code paths. They do not establish general numerical stability, independent solver validity, mathematical novelty or cryptographic hardness.

Remaining computational research obligations include:
1. execute the newly added independent three-contact LCP oracle and extend it to broader randomized cases;
2. execute near-singular active-set conditioning regressions and expand explicit failure classification;
3. execute the newly added stiff linear contact reference test and broaden stiff-ODE convergence studies;
4. systematic equation-level comparison with primary literature;
5. independent mathematical and numerical review;
6. reproducible manuscript figures, tables and exact source snapshot.

These are computational/research quality obligations, not physical validation gates.

## 5. Explicit exclusions

The following former Stage 2 items are retired and are not pending:
- specimen characterization and measurements;
- specimen-specific traction law;
- material/friction calibration;
- calibrated physical trajectories;
- physical internal-coupling identification;
- experimental validation.

Historical experiment templates may remain in the repository as archived artefacts only.

## 6. Publication integrity

A publication may be a mathematical, computational, expository or software contribution depending on what survives proof and novelty review. Do not claim an original theorem without independent assessment. Do not claim physical validation. Do not claim cryptographic or post-quantum security.

The final publication status must state exactly which results are proved, implemented, numerically benchmarked and independently reviewed.


## 7. Step 1 and Step 2 implementation consolidation

The controlling mathematical reference, research architecture diagrams, computational reproducibility protocol, benchmark manifest, all-example runner, manuscript integration and current citation/archive metadata have been added or synchronized. See [STEP_1_AND_2_IMPLEMENTATION_RECORD.md](STEP_1_AND_2_IMPLEMENTATION_RECORD.md).

The independent LCP oracle and stiff reference test have been added to the source test suite. The author has requested that the consolidated suite and examples be executed only after Step 1 and Step 2 implementation. Therefore this dossier makes no claim that these new cases have passed on the final consolidated commit.
