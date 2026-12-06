# SABNAM — Release and Zenodo Archive Checklist

**Release candidate version:** 0.1.0  
**Current branch:** Alpha  
**Release status:** Candidate prepared; not tagged, uploaded or published  
**Scope:** Mathematical and computational research only

## Archive meaning

The next archive must preserve the exact reviewed source and manuscript snapshot for SABNAM, a mathematical/computational research software framework. It must not be described as an experimentally validated oloid simulator, a novel mathematical discipline or a cryptographic system.

Physical specimen validation is explicitly out of scope. Simulated trajectories are not physical measurements.

## Current metadata

- Package version: `0.1.0` (release-candidate metadata).
- Creator: Md Safarujjaman.
- License: MIT.
- Citation source: `CITATION.cff`.
- Zenodo metadata source: `.zenodo.json`.
- Repository: https://github.com/AssayFlux/Sabnam

A historical Git tag `v0.1.0` already points to an earlier source snapshot and does not contain the current Alpha work. Do not silently overwrite or move that tag. The package metadata is aligned to 0.1.0, but a new immutable tag/release for this source snapshot requires an explicit decision about the existing tag collision. No GitHub Release, PyPI publication or Zenodo DOI has been created.

## Required before release

- [x] Run the full Python 3.10–3.13 CI matrix on exact Alpha head 2d5aa8e9aeff97b7029b3c1ad28696c41fa9db23 (run 47605894403); rerun if further changes are made.
- [x] Run every worked example in the clean GitHub Actions matrix (Python 3.10–3.13).
- [x] Build the v0.1.0 source distribution and wheel on Python 3.12.
- [x] Validate both v0.1.0 distributions with Twine.
- [x] Execute the deterministic benchmark campaign on Python 3.12 and preserve the JSON artifact; broaden parameter coverage before a stronger numerical claim.
- [x] Complete internal theorem-statement, hypothesis, sign and boundary-case audit; external proof review remains open.
- [ ] Complete citation/DOI/bibliography verification against primary sources.
- [ ] Obtain independent proof review and written novelty assessment (not performed internally).
- [x] Align README, package metadata, `CITATION.cff` and `.zenodo.json` to candidate version 0.1.0; final source SHA and tag collision still require resolution.
- [ ] Inspect the final source archive for secrets, private data and temporary artifacts.
- [ ] Freeze the exact reviewed source SHA before tagging.

## Zenodo process

1. The account owner enables the GitHub integration and grants access to this repository.
2. After the assessment approves a release, create a new version tag from the frozen Alpha commit; do not overwrite old tags.
3. Review the imported title, creator, abstract, version, license and keywords.
4. Publish the record and obtain the DOI assigned by Zenodo.
5. Add the actual version DOI to citation metadata in a follow-up commit; never invent a DOI.

## Citation before DOI assignment

Safarujjaman M. SABNAM: Spatial Algebra and Bidirectional Nonlinear Analytical Mechanics. Research software. GitHub repository: https://github.com/AssayFlux/Sabnam.

## Integrity rule

A successful archive preserves a reproducible snapshot. It does not certify mathematical novelty, universal solver correctness, physical validation, cryptographic hardness or post-quantum security.


## Candidate evidence snapshot

The implementation snapshot 1a0c6f761fafc4c3057a4395cc39982d549bb23d passed run 47604803950 on Python 3.10–3.13, with 196 tests and all 14 examples passing on the matrix. Python 3.12 generated the benchmark JSON and three SVG figures, built the 0.1.0 source distribution and wheel, and passed Twine checks. The report and artifact links are recorded in research/TEST_EXECUTION_REPORT.md.

The current branch has continued to receive manuscript and release-documentation updates after that tested snapshot. Do not freeze or tag until the current exact Alpha head passes CI. The historical v0.1.0 tag collision also remains unresolved.
