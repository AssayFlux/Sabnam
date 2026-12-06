# SABNAM — Release and Zenodo Archive Checklist

**Current working version:** 0.2.0.dev0  
**Current branch:** Alpha  
**Release status:** Not released  
**Scope:** Mathematical and computational research only

## Archive meaning

The next archive must preserve the exact reviewed source and manuscript snapshot for SABNAM, a mathematical/computational research software framework. It must not be described as an experimentally validated oloid simulator, a novel mathematical discipline or a cryptographic system.

Physical specimen validation is explicitly out of scope. Simulated trajectories are not physical measurements.

## Current metadata

- Package version: `0.2.0.dev0` (unreleased development version).
- Creator: Md Safarujjaman.
- License: MIT.
- Citation source: `CITATION.cff`.
- Zenodo metadata source: `.zenodo.json`.
- Repository: https://github.com/AssayFlux/Sabnam

The old `v0.1.0` archive instructions are superseded. Do not create a `v0.1.0` release from the current tree and do not move an existing tag. The eventual release version must be chosen only after the test/assessment phase and source freeze.

## Required before release

- [ ] Run the full Python 3.10–3.13 CI matrix on the exact final commit.
- [ ] Run every worked example from a clean environment.
- [ ] Build sdist and wheel.
- [ ] Validate package metadata and distributions.
- [ ] Execute the independent numerical benchmark suite and preserve its configuration/results.
- [ ] Review all theorem statements, hypotheses, signs and boundary cases.
- [ ] Complete citation/DOI/bibliography verification against primary sources.
- [ ] Obtain independent proof review and novelty assessment, or explicitly publish without a novelty claim.
- [ ] Confirm README, manuscript, package version, `CITATION.cff` and `.zenodo.json` agree.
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
