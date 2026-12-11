# SABNAM repository-wide publication-readiness audit

**Date:** 2026-12-11  
**Candidate branch:** `Publication/Readiness-Candidate-2026-12-11`  
**Base:** `Alpha` at `26d10410c1a5a51f8ca1a58b8d2a1ba42921ed1f`  
**Purpose:** inventory, document control, author metadata, manuscript consolidation and publication-gate assessment.  
**Disposition:** **Improved candidate; not yet publication-ready or approved for submission.**

## 1. Repository inventory and branch structure

The repository has multiple distinct workstreams and snapshots, not one synchronized manuscript tree:

- `Alpha`: development branch, 135 tracked files in the inspected tree; contains the broadest mechanics/software research record and the current expanded mathematical manuscript draft.
- `Publication/Mathmatics-Foundation/v0.1.0`: earlier publication candidate with a Vancouver manuscript and v0.1.0 documentation. It is not identical to Alpha.
- `Publication/Novel-Theorem` and `Theorem`: separate theorem-focused workstreams with their own proof ledgers, source maps and manuscript drafts.
- `Publication/Cryptographic-Capabilities/v0.1.1`: separate cryptographic-capabilities research programme with 240 tracked files, including extensive provenance copies. It must not be conflated with the mechanics thesis.
- The inspected Alpha and Mathematics Foundation trees contain no tracked `.doc`, `.docx` or `.pdf` manuscript outputs. No Word file or typeset PDF has been silently assumed to exist.

The branch names and inventories show that earlier branch-specific changes are not automatically present on other branches. The present candidate is based on Alpha and preserves the other branches.

## 2. Work completed on this candidate branch

The following files were updated or added:

1. `paper/SABNAM_mathematical_manuscript_draft.md` — corrected affiliation wording; separated AssayFlux as project/trademark namespace; added corresponding-author metadata; added a reasoned programme-name explanation; added the dedication once; added author declarations; removed the repeated dedication block.
2. `paper/SABNAM_v0.1.0_software_note.md` — corrected affiliation and added programme-name rationale, dedication and author declarations.
3. `paper/SABNAM_preliminary_research_note.md` — corrected affiliation and added programme-name rationale, dedication and author declarations.
4. `thesis/mathematics-foundation/SABNAM_Vancouver_Thesis.md` — created as the current thesis master by synchronizing it to the expanded Alpha-derived manuscript; contains 12 numbered references, the programme-name rationale, one dedication section and author declarations.
5. `paper/AUTHOR_DECLARATIONS.md` — canonical author and disclosure statements.
6. `thesis/README.md` and `thesis/mathematics-foundation/README.md` — directory and version-control policy.
7. `research/PUBLICATION_READINESS_AUDIT_2026-12-11.md` — this audit report.
8. `thesis/mathematics-foundation/SABNAM_Complete_Theorem_Catalogue.md` — 17-result catalogue with proof outlines and explicit novelty classifications.
9. `thesis/mathematics-foundation/Vancouver_References.txt` and `references.bib` — thesis-scoped reference files aligned to the 12 numbered references.

The master thesis now contains an Appendix A with all 17 theorem-like results identified in the current Mathematics Foundation audit. The catalogue distinguishes known geometry, standard mathematics, model-specific results and the candidate speed-interval result; it does not claim that all are novel. The main journal-style manuscript remains scoped to the central oloid geometry/kinematics paper rather than being inflated with every result from separate research notes.

The programme name is explained accurately and with scope limits:

- Spatial: three-dimensional rigid-body pose and geometry, including standard SE(3) descriptions.
- Algebra: complex matrices, Pauli coordinates and standard SU(2)/SO(3) actions.
- Bidirectional: invertibility of prescribed unitary-conjugation transport when its propagator is known; this does not make dissipative contact or impact reversible.
- Nonlinear: nonlinear geometry and reduced mechanical equations.
- Analytical Mechanics: Lagrangian and Newton–Euler modelling.

This is a descriptive programme name, not a claim of a new mathematical discipline or novel underlying machinery.

## 3. Author metadata consistency

The manuscript declarations now state:

- Md Safarujjaman is the sole author.
- ORCID: 0009-0003-0132-332X.
- Independent researcher; no institutional affiliation.
- AssayFlux is a project/trademark namespace, not an institution or employer.
- Corresponding email: assayflux@gmail.com.
- No external funding; the research was funded personally by the author.
- No conflicts of interest declared.
- The work is mathematical/computational and did not involve human participants, identifiable personal data or live vertebrate animals.

The same declarations must still be propagated to any additional paper or thesis not present in this candidate branch, and to submission-system fields where applicable.

## 4. Mathematical and novelty status

The earlier theorem audit concluded that the current theorem inventory does not establish a generally new mathematical theorem. Most results are established convex geometry, rigid-body kinematics, oloid-specific restatements, standard degree theory, standard SU(2) transport, standard ODE theory or model-scoped contact mechanics.

The pointwise unilateral speed-interval result has a conditional derivation: for the stated conservative one-coordinate model and compatible two-endpoint wrench reconstruction, each endpoint normal reaction has the form
`N_i(chi,u,G) = G A_i(chi) + u^2 B_i(chi)`.
The simultaneous nonnegative-normal set is an interval in `|u|`. The result is model-specific; its abstract interval step is elementary. The implementation still needs scale-aware tolerance and degenerate-boundary remediation. See the separate proof audit on branch `Audit/Unilateral-Speed-Proof-2026-12-11`.

No independent specialist review has been obtained. Targeted prior-art checks are not an exhaustive systematic review and cannot establish global priority. Do not label any result “novel” or “first” without documented external review.

## 5. Bibliography and citation status

The thesis master uses numbered citations and a Vancouver-style reference list. The thesis-scoped BibTeX file now contains 12 entries in first-citation order, matching the 12-item Vancouver list. Primary-source checks confirmed the Kuleshov et al. oloid paper's authors, journal, volume, pages and DOI; Dirnböck–Stachel's title, journal, volume, issue and pages; Huisman's 2026 arXiv paper title, author, submission date and arXiv-issued DOI; the ENOC 2011 Kuleshov conference paper; Kelly–Murray's journal details and DOI; and Lee's second-edition publisher, year and DOI. The remaining book metadata was checked against publisher/catalogue records: Hall (Springer, 2nd ed., 2015), Lynch–Park (Cambridge, 2017), Hairer–Wanner–Nørsett (Springer, 2nd revised ed., 1993), Cottle–Pang–Stone (Academic Press, 1992), Rockafellar (Princeton, 1970), and Lee (Springer, 2nd ed., 2012). The Hairer author order was corrected in the manuscript, BibTeX, thesis reference list, README and bibliography verification note. The metadata pass is now substantially complete; the proposition-to-source mapping and source-specific page/section checks remain open.

The arXiv record for Huisman's 2026 oloid inertia paper confirms its title, author, submission date (16 March 2026), and subject matter. It provides a primary source for the homogeneous-oloid inertia result. See https://arxiv.org/abs/2603.15145. The oloid literature also includes Dirnböck and Stachel (1997) and Kuleshov et al. (2011); the manuscript should cite the exact primary source for each geometric/dynamical claim rather than treating a bibliography entry as proof of every formula.

The previous Vancouver manuscript contained a Zenodo DOI in its header. The DOI landing page could not be independently verified during this audit. It has therefore been omitted from the new thesis master. Restore a DOI only after confirming the record, its publication status, creators, version and exact deposited files.

## 6. Remaining blockers before submission

- [ ] Independent line-by-line mathematical proof review by a qualified reviewer.
- [ ] Written theorem-by-theorem novelty/prior-art assessment, including the oloid rolling literature and 2026 inertia result.
- [ ] Symbolic derivation and dense independent verification of the unilateral speed-interval coefficient functions.
- [ ] Refactor the speed-interval tolerance handling and add degenerate/near-zero coefficient tests.
- [ ] Complete primary-source bibliographic verification and citation-to-reference audit.
- [ ] Reconcile the remaining older Vancouver manuscript and publication-branch documents with this candidate; do not assume branch synchronization.
- [ ] Editorially restructure the archival software note and preliminary concept note before treating either as a separate submission manuscript; their appended follow-up sections currently interrupt the original section/reference order.
- [ ] Review every figure, table, equation label, theorem number and cross-reference in the rendered manuscript.
- [ ] Run exact-head CI, all tests, all examples, benchmark and figure-generation workflows on this candidate branch; archive the exact run IDs and commit SHA.
- [ ] Build source/wheel if software release is intended; run package metadata and distribution checks.
- [ ] Generate DOCX and PDF from the frozen thesis master, then inspect every page.
- [ ] Confirm the target journal's article type, word limits, reference style, declaration requirements and scope fit.
- [ ] Verify any Zenodo record and deposited files before adding a DOI.
- [ ] Obtain any required permissions for third-party figures or materials and verify the repository's All Rights Reserved terms against intended sharing/submission.

## 7. Publication positioning recommendation

At present, the defensible positioning is a mathematical and computational research/software study with transparent model boundaries and established-result attribution. Do not submit it as a paper announcing a new mathematical theory. If a journal requires an original theorem, the current evidence does not meet that bar. A software or computational-methods venue may be a better fit, subject to its scope and independent review.

## 8. Latest execution status

The test workflow was extended to include this candidate branch. The publication checklist was updated on 2026-12-11. GitHub Actions run [48731150108](https://github.com/AssayFlux/Sabnam/actions/runs/48731150108) completed successfully on the final candidate head `6aed1274501e2431c475d5ac0b8d3e23c9f6fad5`. All four Python versions passed tests and worked examples. Python 3.12 additionally passed the reproducible benchmarks, rational quaternion research experiment, finite rolling-path endpoint census, SVG figure generation, source/wheel build and Twine validation. Do not treat the candidate as CI-verified until all four Python matrix jobs and the Python 3.12 benchmark/build/Twine steps finish successfully on the final head SHA. The repository tree still contains no DOCX or PDF files. The publication checklist now records the completed metadata/manuscript work and the remaining independent-review, citation, exact-head CI and typesetting gates.

## 9. Verification boundary

This audit has inspected repository trees across the listed branches, key manuscripts, metadata and author declarations, the 17-result catalogue, bibliography structure and prior proof-audit records. Candidate CI completed successfully on the recorded final candidate head. The audit has not typeset the thesis, checked every line of every research note, performed a full systematic literature review, or obtained external peer review. Therefore this is a substantive first-stage repository/document audit, not a certification of publication readiness.
