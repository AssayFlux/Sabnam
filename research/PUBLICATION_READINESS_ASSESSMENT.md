# SABNAM — Publication Readiness Assessment

**Assessment date:** 2026-12-06  
**Branch:** Alpha  
**Assessment type:** internal evidence review  
**Decision:** not ready for an original-theory publication or public release yet

## 1. What is complete

- The mathematical reference and implementation architecture are consolidated.
- The tested implementation snapshot `602493a990fefe96f3d88361da48e6f7a4410df3` passed the four-version Python CI matrix.
- The Python 3.12 job passed all 195 tests, all 14 worked examples, source/wheel builds and Twine checks.
- Selected simulation residuals and the test-only independent impact-oracle results are documented with limitations.
- The manuscript draft now includes a reproducibility and limitations statement.
- Results, figure provenance plan and publication checklist are in the paper workspace.
- The internal mathematical claim audit distinguishes standard theory from model-specific results and open claims.

## 2. What is not complete

1. **Numerical assessment:** broad tolerance refinement, stiffness sweeps, conditioning sweeps and external solver comparisons are not yet performed.
2. **Mathematical review:** the internal audit is not a line-by-line independent proof review.
3. **Novelty:** no distinct original theorem has been established by an independent comparison with primary literature.
4. **Figures:** the figure catalog is ready, but final figures have not been generated from versioned scripts.
5. **Final snapshot:** the passing implementation SHA predates the new research and manuscript documents. The latest complete repository head must pass the full CI matrix before an archive/release.
6. **External review:** no independent reviewer has supplied a written report. This cannot be represented as complete by an internal assistant assessment.

## 3. Defensible publication positioning

The strongest current positioning is a transparent mathematical/computational study or software note documenting:
- the oloid convex-hull support formulation and its relation to established rolling literature;
- exact instantaneous point/segment no-slip compatibility;
- distinct reduced mass idealizations;
- standard SU(2)/SO(3) matrix transport and its endpoint-only limitation;
- a scoped regularized compliant finite-site ODE;
- a finite-contact frictionless instantaneous impact LCP implementation;
- reproducibility tests and explicit model boundaries.

An original-theory claim is not justified at this stage. If independent review finds no genuinely new theorem, use an expository, computational or software venue and state the contribution accurately.

## 4. Release decision

**Do not create a GitHub release, PyPI publication, Zenodo DOI or claim journal submission at this stage.** The current development version remains `0.2.0.dev0`. Archive metadata being present in the repository is preparation only.

## 5. Scope exclusions

Physical specimen characterization, measurements, traction calibration, material/friction tests and experimental validation are explicitly out of scope and are not publication blockers.

Cryptographic hardness, cryptographic security and post-quantum security are not established by this project and must not be claimed.
