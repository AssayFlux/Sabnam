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

- [ ] Run the full Python 3.10–3.13 CI matrix on the exact final commit.
- [ ] Run every worked example from a clean environment.
- [ ] Build sdist and wheel.
- [ ] Validate package metadata and distributions.
- [x] Execute the deterministic benchmark campaign on Python 3.12 and preserve the JSON artifact; broaden parameter coverage before a stronger numerical claim.
- [ ] Review all theorem statements, hypotheses, signs and boundary cases.
- [ ] Complete citation/DOI/bibliography verification against primary sources.
- [ ] Obtain independent proof review and novelty assessment, or explicitly publish without a novelty claim.
- [x] Align README, package metadata, `CITATION.cff` and `.zenodo.json` to candidate version 0.1.0; final source SHA and tag collision still require resolution.
- [ ] Inspect the source archive for secrets, private data and temporary artifacts.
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
