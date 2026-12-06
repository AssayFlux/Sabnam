# SABNAM — Computational Evidence and Milestone Gates

**Branch:** Alpha  
**Scope:** Mathematical and computational research only  
**Revision:** 2026-12-06

## 1. Evidence levels

| Level | Meaning | Required evidence |
|---|---|---|
| E1 — analytic derivation | Formula follows from stated assumptions | Complete derivation and domain |
| E2 — implementation consistency | Code matches declared equations | Tests and equation-to-code traceability |
| E3 — independent computational benchmark | Results agree with a separately derived or implemented oracle | Reproducible reference cases and residuals |
| E4 — independent review | Specialist review of proofs, novelty or numerical method | Written review and response record |

Physical experiment is not an evidence level in the active SABNAM programme; physical specimen validation is out of scope.

## 2. Current mathematical baseline

- Oloid support geometry and point/segment contact kinematics: analytic derivations and tests present.
- Reduced thin-lamina and homogeneous-solid mechanics: separate model implementations; independent verification obligations remain.
- SU(2)/SO(3) transport: standard representation-theoretic construction.
- Connection underdetermination: standard affine-space fact applied to current modelling assumptions.
- Compliant-contact ODE: well-posedness argument scoped to the specified regularized finite-site vector field.
- Rigid impact: finite-contact frictionless instantaneous Newton-restitution LCP; no general rigid Coulomb hybrid solver.

## 3. Numerical gates

### N1 — Adaptive integration
- [x] SO(3)-geodesic quaternion error metric.
- [x] Explicit failure when tolerance cannot be met at minimum step.
- [x] Added a stiff linear spring-contact comparison against a closed-form harmonic-oscillator reference case.
- [ ] Execute that case on the final consolidated head and add broader tolerance/convergence studies.

### N2 — Inertia and conditioning
- [x] Scale-normalized Cholesky positive-definiteness validation.
- [x] Tests for highly anisotropic resolvable SPD and invalid tensors.
- [ ] Conditioning diagnostics and tests near binary64 resolution limits.

### N3 — Impact solver
- [x] Scale-relative velocity, impulse and energy tolerances.
- [x] Central one-contact analytic effective-mass oracle.
- [x] Randomized orthogonal multi-contact closed-form oracle.
- [x] Nearly redundant-contact deterministic feasibility regression.
- [x] Added a separate test-only randomized three-contact LCP oracle using independent Delassus assembly and Gauss–Jordan subset enumeration.
- [x] Added near-rank-deficiency classification regression.
- [ ] Execute these cases on the final consolidated head and expand randomized property/conditioning studies.

### N4 — Reproducibility
- [x] CI matrix for Python 3.10–3.13.
- [ ] Run the final consolidated Alpha head through every CI job and package check in the requested assessment phase.
- [ ] Pin final figure/benchmark environment and preserve generated outputs.

## 4. Research and publication gates

- [ ] Complete exact theorem/formula comparison against primary literature.
- [ ] Obtain independent proof review.
- [ ] Obtain independent novelty assessment.
- [ ] Generate manuscript figures/tables from versioned scripts.
- [ ] Freeze exact source and manuscript snapshot.
- [ ] Verify citation and archive metadata before creating a release.

## 5. Explicitly out of scope

Specimen characterization, physical measurements, traction calibration, material/friction tests, physical trajectories, held-out physical runs and experimental validation are not milestones and must not be shown as blocked tasks.

## 6. Integrity rule

CI validates only the code paths and environments it runs. Internal tests are not an independent review. No result is called novel, universally stable, physically validated or cryptographically secure without the corresponding evidence.


## 7. Exact-head verification update — 2026-12-06

The consolidated implementation commit `602493a990fefe96f3d88361da48e6f7a4410df3` passed GitHub Actions run 47602178922:
- Python 3.10, 3.11, 3.12 and 3.13 jobs: success.
- Python 3.12: 195/195 pytest cases passed.
- All 14 configured standalone examples: success in the matrix.
- Python 3.12 source distribution and wheel build: success.
- Twine checks for both distributions: passed.

See [TEST_EXECUTION_REPORT.md](TEST_EXECUTION_REPORT.md) for the exact evidence and [NUMERICAL_ASSESSMENT_REPORT.md](NUMERICAL_ASSESSMENT_REPORT.md) for the selected example diagnostics.

### Updated gate interpretation

- N1–N3 implementation and committed regression coverage: present; exact-head suite passed.
- N1–N3 broad numerical refinement and conditioning studies: still open.
- N4 exact-head CI and package checks: passed for the implementation snapshot.
- Research proof audit: internal preliminary audit recorded; external review open.
- Novelty review: open; no original theorem is asserted.
- Publication figures: catalog prepared; generated figures remain open.
- Publication snapshot: documentation/manuscript updates have been committed after the tested implementation snapshot and must be re-run as one exact final head before release.

This update does not elevate internal tests to independent review. Physical specimen validation remains out of scope.



## 8. v0.1.0 candidate verification update — 2026-12-06

**Implementation snapshot:** b44fa332cb845136e91bb081ca255430361e4256  
**CI run:** 47604057636  
**CI status:** success on Python 3.10, 3.11, 3.12 and 3.13.

- Python 3.12: 196 tests passed.
- All 14 worked examples passed.
- Python 3.12 source distribution and wheel for package 0.1.0 built and passed Twine.
- The deterministic benchmark campaign ran and emitted a JSON result.
- Three SVG figures and a figure manifest were generated and archived.
- The benchmark shows a smooth-case RK4 diagnostic order of approximately 4.005 and a separate exact linear-spring sweep over k=1e2,1e3,1e4 with observed orders approximately 4.000 at N=8,16,32. Both are restricted to smooth active-contact cases.
- The rotated SPD inertia experiment shows relative error approximately 4.63% at condition number 1e8; this is a documented limitation.
- The one-/three-candidate-contact impact examples are finite frictionless LCP checks; the three-contact candidate case activates one impulse under the deterministic selection convention.

### Updated gate decisions

- N1 implementation/tests, one N=32,64,128 refinement and an exact three-stiffness N=8,16,32 sweep: **PASS for tested smooth cases**; nonsmooth contact-onset, damping-activation and broader tolerance sweeps remain open.
- N2 finite diagonal/rotated SPD and scale-covariance families: **PARTIAL**; high-condition rotated accuracy loss is recorded.
- N3 test-only randomized LCP oracle and selected impact campaign: **PASS for tested cases**; external solver comparison and broader degeneracy sweeps remain open.
- N4 implementation snapshot CI, worked examples, build, Twine, benchmark and figure generation: **PASS for b44fa...**; final documentation/source head must still pass before release.
- Mathematical proof audit: **internal audit complete**; independent proof review remains open.
- Literature/novelty audit: **expanded preliminary comparison complete**; independent novelty opinion and exhaustive primary-source verification remain open.
- Manuscript: **v0.1.0 software-research candidate prepared**; final editorial and venue review remain open.
- Release: **not yet deposited**; owner deletes old tags and creates a fresh v0.1.0 tag on the exact publication-branch commit after final CI. Alpha is not a release target.

Physical specimen validation remains explicitly out of scope. No cryptographic hardness or post-quantum security claim is made.
