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
- [x] Complete internal equation-level proof audit of the support-face, segment-twist and regularized ODE arguments; independent verification remains external.
- [ ] Obtain independent line-by-line mathematical proof review.
- [ ] Complete exact theorem/formula comparison with primary sources.
- [x] Record established equivalences, model boundaries and numerical counterexamples/limitations in the internal audit.

## B. Computational correctness

- [x] Test support geometry and contact kinematics.
- [x] Test reduced inertia derivatives against finite differences.
- [x] Test quaternion sign invariance in adaptive error control.
- [x] Add fail-fast behaviour when adaptive error cannot be met at minimum step.
- [x] Replace fixed principal-minor thresholds with scaled Cholesky SPD validation.
- [x] Scale impact velocity, impulse and energy tolerances to the problem.
- [x] Add a test-only independently assembled three-contact LCP oracle and randomized comparison cases (internal test oracle, not an external solver).
- [x] Add a near-rank-deficiency classification regression; broad conditioning sweeps remain open.
- [x] Add deterministic randomized small-LCP feasibility, complementarity and energy checks; broader property coverage remains open.
- [x] Add smooth and stiff analytic reference tests; broad stiffness/tolerance sweeps remain open.
- [x] Add finite diagonal/rotated SPD condition families and inertia scale-covariance experiments; broader parameter coverage remains open.
- [x] Record deterministic benchmark configurations, including a three-stiffness analytic RK4 sweep, and archive machine-readable output.

## C. Software quality and reproducibility

- [x] Maintain source, tests and worked examples.
- [x] Run CI on Python 3.10–3.13.
- [x] Verify the consolidated source snapshot passes the complete CI matrix (2026-12-06; exact SHA recorded in the test report).
- [x] Record the observed CI Python/pytest/build environment and exact source SHA; broader environment pinning remains open.
- [x] Generate three version-controlled SVG figures and a provenance manifest; four additional figures remain planned.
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
- [x] Include explicit model limitations and state that independent review has not occurred.
- [ ] Verify package build, metadata and exact-commit CI before archive/release.

## Explicitly out of scope

- Physical specimen characterization or measurement.
- Specimen-specific traction-law identification.
- Material/friction calibration.
- Calibrated physical trajectories or motion-capture data.
- Held-out physical experiments or experimental validation.

## Current decision

The repository contains a substantial mathematical and computational reference framework. It is not yet established as an original mathematical theory or a cryptographic construction. The main remaining gates are numerical independent benchmarking, proof/novelty review, manuscript consolidation and reproducible release preparation.


## Exact-head execution addendum — 2026-12-06

- [x] Exact-head GitHub Actions matrix passed on Python 3.10–3.13.
- [x] 195 tests passed on the Python 3.12 job.
- [x] All 14 configured worked examples passed in the matrix.
- [x] Source distribution and wheel built; both passed Twine checks on Python 3.12.
- [x] Exact source SHA, workflow run and environment are recorded in `../research/TEST_EXECUTION_REPORT.md`.
- [x] Preliminary quantitative diagnostics are recorded with explicit limitations in `../research/NUMERICAL_ASSESSMENT_REPORT.md`.
- [x] Internal mathematical claim audit recorded in `../research/MATHEMATICAL_PROOF_AUDIT.md`.
- [ ] Complete parameter sweeps, tolerance/convergence studies and conditioning benchmarks.
- [ ] Complete primary-source theorem/equation comparison.
- [ ] Obtain independent external mathematical proof review and novelty assessment.
- [ ] Generate final figures/tables from versioned scripts and freeze the manuscript/source snapshot.
- [ ] Complete publication venue formatting and final reference verification.

The passing CI snapshot above is the tested implementation commit. Documentation commits made after that snapshot require their own exact-head CI result before they can be treated as a tested publication snapshot. No external reviewer has been engaged or represented as approving the work.


## v0.1.0 candidate evidence update — 2026-12-06

- [x] 196 tests passed on Python 3.12; complete CI matrix passed on Python 3.10–3.13 for implementation snapshot 2d5aa8e9aeff97b7029b3c1ad28696c41fa9db23.
- [x] All 14 standalone worked examples passed in CI.
- [x] Package 0.1.0 source distribution and wheel built; both passed Twine checks.
- [x] Deterministic numerical benchmark JSON generated and archived.
- [x] Three SVG figures generated from source-controlled script; source and copies committed.
- [x] Mathematical proof/claim audit and expanded literature/novelty audit recorded.
- [x] Run CI on the final documentation/source head: 1a0c6f761fafc4c3057a4395cc39982d549bb23d, run 47605894403; rerun if further changes are made.
- [ ] Obtain independent specialist proof review and written novelty assessment. Reviewer packet and response log are prepared under research/. 
- [ ] Complete primary-source bibliography verification and final journal formatting.
- [x] Tag plan settled: owner deletes all existing tags and creates a fresh v0.1.0 tag on the final publication commit after exact-head CI.
- [ ] Inspect final source archive for secrets/temporary files and create a reproducible archive.

This checklist distinguishes completed internal work from external review. The v0.1.0 package metadata does not mean a release has been published. Final research artifact: 15969017279; final distribution artifact: 15968918133.


## v0.1.0 Mathematics Foundation status — 2026-12-06

Publication branch: `Publication/Mathmatics-Foundation/v0.1.0`. Exact-head CI run 47608136308 passed all four Python jobs; Python 3.12 recorded 196 tests passed, 14 examples, benchmark/figure generation, package build and Twine checks. The exact tested publication commit and artifact IDs are recorded in `research/TEST_EXECUTION_REPORT.md`.

The release is a mathematics/computational foundation. Internal proof/claim and bibliography audits are documented; independent specialist proof review and novelty review remain open. No generally novel theorem or post-quantum security result is claimed. The obsolete existing tag will be deleted by the owner. The new `v0.1.0` tag must be created only after final publication-branch CI and must point to the exact publication commit. Zenodo deposit and DOI assignment remain owner actions.


## Exact-head verification boundary — 2026-12-06

Publication-branch CI run `47608136308` passed all four jobs on commit `475a5e2301aadcb02e8be816e9442233c300f20c`. The Python 3.12 log confirms 196 tests passed, all 14 worked examples, benchmark and figure generation, package build and Twine validation; artifacts: research `15970191386`, distributions `15970450843`. Subsequent documentation-only commits advanced the branch to `4136a0b2852b6a9ff4b61150a11fdbcf12f132c2`. Therefore run 47608136308 does **not** verify the current final branch head. A fresh exact-head run is still required before freezing/tagging. Do not report the current head as CI-passed until that run exists.


- [x] Final publication snapshot CI passed on commit `9b55e7407ecbeb062b93d7e89d791a2198e819a5`, run [47608309571](https://github.com/AssayFlux/Sabnam/actions/runs/47608309571), all Python 3.10–3.13 jobs; 196 tests, 14 examples, benchmark/figures, package build and Twine checks passed.
- [ ] Replace the historical annotated tag `v0.1.0` with an annotated tag on the final frozen publication SHA (manual Git operation required).
- [ ] Zenodo deposit and DOI assignment after tag/release.
- [ ] Independent external proof and novelty review.


## Zenodo deposit gate — 2026-12-06

- [x] All Rights Reserved copyright notice is the governing project notice; MIT/OSI license metadata must not appear.
- [x] Zenodo software metadata uses the closed/other license identifier and open access for public reading.
- [x] Current publication branch and Alpha are the only intended branches; no revision branch is required.
- [ ] Before tagging, verify a successful exact-head CI run for the final publication-branch SHA. Alpha CI is development evidence only.
- [ ] Generate and visually inspect the final typeset PDF; no verified PDF is currently committed.
- [ ] Confirm Vancouver in-text citation numbering matches the standalone bibliography.
- [x] No unverified DOI is embedded as the identifier for this release; Zenodo must mint a DOI for the exact new deposit.
- [ ] Upload exact commit source archive, rights notice, metadata, manuscript PDF and figures with checksums/provenance.
- [ ] Independent mathematical proof and novelty review remains external and outstanding; do not claim it has occurred.

Physical specimen testing, laboratory experiments, material/friction measurement and experimental validation are explicitly outside the scope and are not required for this mathematical/computational deposit.


## Branch and tag release policy — 2026-12-06

`Alpha` is development only. `Publication/Mathmatics-Foundation/v0.1.0` is the sole release source. Delete all old tags before release using the owner-run Termux commands; after final publication-branch CI, create one fresh `v0.1.0` tag on the publication SHA. Do not tag Alpha. Physical-object tests, specimen validation and laboratory work are explicitly out of scope and are not checklist items.


## Publication-readiness candidate update — 2026-12-11

**Candidate branch:** `Publication/Readiness-Candidate-2026-12-11`  
**Master thesis:** `thesis/mathematics-foundation/SABNAM_Vancouver_Thesis.md`  
**Audit:** `research/PUBLICATION_READINESS_AUDIT_2026-12-11.md`

### Completed on the isolated candidate branch

- [x] Correct all manuscript affiliation statements to “Independent researcher; no institutional affiliation.”
- [x] Identify AssayFlux only as the project/trademark namespace, not an institution or employer.
- [x] Synchronize sole-author, ORCID, corresponding email, funding and conflict-of-interest declarations.
- [x] Explain the full programme name and the technical meaning and limits of each word in the manuscript.
- [x] Include one dedication section in each current manuscript candidate.
- [x] Consolidate the latest expanded master draft into the separate Mathematics Foundation thesis directory.
- [x] Include all 17 theorem-like results identified by the current audit in the thesis appendix, with proof outlines and novelty classifications.
- [x] Align the 12-item Vancouver list and thesis BibTeX entries to first-citation order.
- [x] Remove the unverified Zenodo DOI from the thesis candidate.
- [x] Add the candidate branch to the test workflow and run the full CI matrix on the candidate snapshot.

### Still open — do not mark publication-ready

- [x] Candidate head `6aed1274501e2431c475d5ac0b8d3e23c9f6fad5` passed GitHub Actions run [48731150108](https://github.com/AssayFlux/Sabnam/actions/runs/48731150108): all four Python matrix jobs passed; Python 3.12 also passed tests, worked examples, benchmarks, cryptography/path-census experiments, SVG generation, distribution build and Twine validation.
- [ ] Complete primary-source verification and exact proposition-to-reference mapping for every citation.
- [ ] Obtain independent line-by-line mathematical proof review.
- [ ] Complete systematic novelty review; no generally novel theorem is currently established.
- [ ] Finish symbolic coefficient derivation and numerical tolerance remediation for the unilateral speed-interval routine.
- [ ] Generate DOCX and PDF from the frozen thesis master and inspect every rendered page. No DOCX/PDF is currently tracked in this candidate.
- [ ] Reconcile other publication/theorem/cryptographic branches separately; this candidate is Alpha-derived and does not silently synchronize those independent workstreams.
- [ ] Confirm target-journal scope, formatting, word limits and declarations before submission.
- [ ] Verify any Zenodo DOI and exact deposited artifact before adding it to a manuscript.

**Decision:** This is an improved and testable preprint candidate, not a certified publication-ready manuscript. Independent review, final reference audit, exact-head CI and final typeset inspection remain mandatory.
