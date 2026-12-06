# SABNAM Mathematical and Computational Research Checklist

**Owner:** Md Safarujjaman  
**Branch:** Alpha  
**Scope:** Mathematical and computational research only  
**Status:** Draft; external review and release gates remain open

Physical specimen validation is explicitly out of scope. This checklist supersedes the former specimen/experiment-dependent publication checklist.

## A. Mathematical correctness

- [x] Define the oloid convex-hull reference geometry and support function.
- [x] State spatial/body frame and twist conventions.
- [x] Derive point/segment no-slip conditions under stated assumptions.
- [x] Keep thin-lamina and homogeneous-solid mass models separate.
- [x] Distinguish standard SU(2)/SO(3) transport from any proposed contribution.
- [x] State the connection-under-determination limitation.
- [ ] Independently verify every displayed algebraic simplification and sign convention.
- [ ] Obtain independent line-by-line mathematical proof review.
- [ ] Complete exact theorem/formula comparison with primary sources.
- [ ] Record counterexamples and equivalences to established mathematics.

## B. Computational correctness

- [x] Test support geometry and contact kinematics.
- [x] Test reduced inertia derivatives against finite differences.
- [x] Test quaternion sign invariance in adaptive error control.
- [x] Add fail-fast behaviour when adaptive error cannot be met at minimum step.
- [x] Replace fixed principal-minor thresholds with scaled Cholesky SPD validation.
- [x] Scale impact velocity, impulse and energy tolerances to the problem.
- [ ] Compare multi-contact impacts with an independently implemented reference solver.
- [ ] Add near-singular/rank-deficient active-set diagnostic and benchmark coverage.
- [ ] Add property tests for impulse feasibility, complementarity, momentum balance and energy.
- [ ] Compare adaptive integration against independent smooth and stiff reference solutions.
- [ ] Expand dimensional scale-family and conditioning studies.
- [ ] Record reproducible benchmark configurations and generated outputs.

## C. Software quality and reproducibility

- [x] Maintain source, tests and worked examples.
- [x] Run CI on Python 3.10–3.13.
- [ ] Verify all new remediation commits pass the complete CI matrix.
- [ ] Record exact dependency/environment versions for manuscript results.
- [ ] Generate figures and tables from versioned scripts.
- [ ] Freeze an exact source snapshot and archive manuscript source together.
- [ ] Synchronize package, citation, archive and release metadata before creating a new release.

## D. Literature and novelty

- [x] Identify the principal oloid rolling and geometric-mechanics references.
- [x] Attribute standard Pauli, SU(2), SO(3), connection and holonomy structures.
- [ ] Expand the literature search and compare exact theorem statements/equations.
- [ ] Obtain an independent specialist's novelty assessment.
- [ ] If no original theorem survives, describe the contribution as expository, computational or software research rather than claiming novelty.

## E. Publication package

- [x] Maintain a mathematical manuscript draft.
- [ ] Finalize title, abstract and contribution statement after novelty assessment.
- [ ] Complete references, identifiers and bibliography checks.
- [ ] Include software version, reproducibility instructions and code availability.
- [ ] Include an explicit limitations and independent-review statement.
- [ ] Verify package build, metadata and exact-commit CI before archive/release.

## Explicitly out of scope

- Physical specimen characterization or measurement.
- Specimen-specific traction-law identification.
- Material/friction calibration.
- Calibrated physical trajectories or motion-capture data.
- Held-out physical experiments or experimental validation.

## Current decision

The repository contains a substantial mathematical and computational reference framework. It is not yet established as an original mathematical theory or a cryptographic construction. The main remaining gates are numerical independent benchmarking, proof/novelty review, manuscript consolidation and reproducible release preparation.
