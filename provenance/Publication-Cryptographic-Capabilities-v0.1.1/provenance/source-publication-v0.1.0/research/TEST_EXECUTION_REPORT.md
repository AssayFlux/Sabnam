

## 10. Publication branch baseline and pending exact-head verification

The publication branch was created from Alpha commit `fdd5e9a50e793948733964de7e21a8198d00d87f`. That Alpha head's README workflow run `47607212789` completed successfully on all four configured Python jobs. The preceding full implementation/benchmark run `47607126725` on `8d07baa347fd9950038d30e2a6ef406a90149e32` recorded 196 passing tests, 14 worked examples, benchmark execution, figure generation, package build and Twine validation. These results apply to those exact commits. The publication branch contains additional documentation consolidation and must receive its own exact-head CI before its source snapshot is frozen.


## Exact-head verification boundary — 2026-12-06

Publication-branch CI run `47608136308` passed all four jobs on commit `475a5e2301aadcb02e8be816e9442233c300f20c`. The Python 3.12 log confirms 196 tests passed, all 14 worked examples, benchmark and figure generation, package build and Twine validation; artifacts: research `15970191386`, distributions `15970450843`. Subsequent documentation-only commits advanced the branch to `4136a0b2852b6a9ff4b61150a11fdbcf12f132c2`. Therefore run 47608136308 does **not** verify the current final branch head. A fresh exact-head run is still required before freezing/tagging. Do not report the current head as CI-passed until that run exists.


## Final publication-head verification — 2026-12-06

**Exact tested publication commit:** `9b55e7407ecbeb062b93d7e89d791a2198e819a5`  
**GitHub Actions run:** [47608309571](https://github.com/AssayFlux/Sabnam/actions/runs/47608309571)  
**Result:** all four Python jobs (3.10, 3.11, 3.12, 3.13) succeeded. Python 3.12 recorded **196 tests passed**, all 14 standalone examples, deterministic benchmark execution, three SVG figure generation, source distribution/wheel build and Twine validation. Research artifact ID `15970546256`; distribution artifact ID `15970101898`. These results are tied to this exact SHA and do not constitute external mathematical review.


## Latest exact publication-head CI — 2026-12-06

Commit `c814603d670fd50b26451609935e9e3366b1fb05` passed GitHub Actions run [47608410089](https://github.com/AssayFlux/Sabnam/actions/runs/47608410089): Python 3.10, 3.11, 3.12 and 3.13 all succeeded. The Python 3.12 log confirms 196 tests passed, all 14 examples, benchmark/figure generation, distribution build and Twine validation. Research artifact `15970221120`; distribution artifact `15969763172`. This is the exact verified source-and-documentation snapshot before this report synchronization commit. Any later commit must be checked by its own CI run before tag freeze.

## Frozen v0.1.0 tag verification — 2026-12-06

The publication freeze workflow run [47608596769](https://github.com/AssayFlux/Sabnam/actions/runs/47608596769) completed successfully. All four Python matrix jobs (3.10, 3.11, 3.12, 3.13) succeeded. The Python 3.12 job ran tests, worked examples, numerical benchmarks, SVG figure generation, distribution build and Twine validation. The dedicated tag job also succeeded after verifying the archival branch. The frozen publication commit is `59a2e07c6b22a02a5d55f60936d33aa5e56b5143`; the annotated `v0.1.0` tag is intended to identify this immutable snapshot. Confirm the remote peeled tag target with `git ls-remote` before using it in a citation or archive deposit.

The later revision branch `Publication/Mathmatics-Foundation/v0.1.0-Revision` contains documentation and manuscript changes after the frozen tag. These changes are not covered by run 47608596769. A fresh exact-head CI run is required for the revision branch before treating it as a revised publication snapshot.

## Revision-branch exact-head CI — 2026-12-06

The revised publication branch head `1be93e8d6fac4743a1d45c9c34d841c4fff21a34` passed GitHub Actions run [47610111201](https://github.com/AssayFlux/Sabnam/actions/runs/47610111201). All four Python jobs (3.10, 3.11, 3.12, 3.13) completed successfully. The Python 3.12 job passed tests and all configured worked examples, ran the deterministic benchmark campaign and figure generation, built the source distribution and wheel, and passed Twine validation. Artifacts: research `15970912962`; distributions `15971036305`.

This CI result verifies the exact revision-branch source and documentation snapshot at the SHA above. It does not change the frozen `v0.1.0` tag at commit `59a2e07c6b22a02a5d55f60936d33aa5e56b5143`, and it does not constitute external mathematical, novelty or cryptographic review.


## Conflict-free publication revision merge CI — 2026-12-06

The revised publication branch was rebuilt from the current publication base to remove PR merge conflicts. Replacement PR [#4](https://github.com/AssayFlux/Sabnam/pull/4) merged successfully at commit `dedb25e9dd5733401f745f9126f0f19e7a679161`. The exact candidate head `758890f30a344bddc471e65d7c9762d2d90a4ff7` passed workflow run [47612657229](https://github.com/AssayFlux/Sabnam/actions/runs/47612657229). The resulting publication-branch merge commit passed post-merge workflow run [47612752325](https://github.com/AssayFlux/Sabnam/actions/runs/47612752325): Python 3.10, 3.11, 3.12 and 3.13 all succeeded; Python 3.12 ran the test suite, worked examples, numerical benchmarks, SVG figure generation, source/wheel build and Twine validation. Research artifact `15972380458`; distribution artifact `15971833973`.

The immutable annotated tag `v0.1.0` remains pointed at `59a2e07c6b22a02a5d55f60936d33aa5e56b5143`. The DOI `10.5281/zenodo.24885770` and ORCID `0009-0003-0132-332X` were added as supplied by the author; DOI landing-page metadata was not independently verified during this update.


## Current verified branch heads before synchronization — 2026-12-06

- Publication branch commit `a211f23756d4494c8668d0750d0c67fe4b3314c7`: workflow run [47615898725](https://github.com/AssayFlux/Sabnam/actions/runs/47615898725), all four Python matrix jobs passed.
- Alpha commit `37f8247278d6f88ce107ab48126c6a81202cc2cc`: workflow run [47615950163](https://github.com/AssayFlux/Sabnam/actions/runs/47615950163), all four Python matrix jobs passed.



The existing annotated `v0.1.0` tag points to an obsolete snapshot. The owner will delete all tags before creating a fresh `v0.1.0` tag on the exact final publication commit after CI.


## Latest pre-synchronization branch-head verification — 2026-12-06

- Publication branch commit `e3baf47667d3e5cc8cfa4fbffc2c9d2865941316`: run [47616860739](https://github.com/AssayFlux/Sabnam/actions/runs/47616860739), all four Python matrix jobs passed.
- Alpha commit `172fa842eeff76d87cf9112591cb8c85973c987e`: run [47616764008](https://github.com/AssayFlux/Sabnam/actions/runs/47616764008), all four Python matrix jobs passed.

These runs verify only the stated pre-synchronization commit SHAs. The final documentation synchronization commits require their own exact-head CI. The Python 3.12 job is responsible for the benchmark, figure generation, distribution build and Twine validation. Preserve artifact and numerical claims with their original tested commit provenance.


## Cross-branch consolidation and final retag boundary — 2026-12-06

The owner retagged `v0.1.0` to the pre-audit commit `f2ba7b93aac572b023481cbc12bd0f2152771f59`. The former `Publication/Mathmatics-Foundation/v0.1.0` branch contained 18 commits and material manuscript, bibliography, package and Zenodo metadata changes. Those files were recovered into the canonical v0.1.0 branch and normalized. The publication branch has since advanced beyond the old tested snapshots recorded above. None of the historical CI runs in this report verifies the current consolidated head. A new exact-head CI run is mandatory before the owner creates the final annotated v0.1.0 tag. The old tag must be deleted/recreated by the owner after CI; do not infer current CI success from historical run IDs.


## Consolidated v0.1.0 publication head — exact CI verification — 2026-12-06

**Exact publication commit:** `789586a46bf7d7490fb0bf5f906f55e7192631c6`  
**GitHub Actions:** [run 47622011025](https://github.com/AssayFlux/Sabnam/actions/runs/47622011025)  
**Result:** all four Python matrix jobs (3.10, 3.11, 3.12 and 3.13) succeeded. The Python 3.12 job passed tests, all fourteen worked examples, numerical benchmark execution, three SVG figure generation, source distribution and wheel build, and Twine validation. This verifies the exact SHA above only; any later commit requires its own exact-head run. It does not constitute independent mathematical or novelty review.


## Annotated v0.1.0 tag validation — 2026-12-06

**Tag:** `v0.1.0`  
**Peeled commit:** `f734591ff0de3c76d14bc4722942fd8c4d241d22`  
**Tag object:** `3daa3c352d8fa70891b12eaf506ded67a108e496`  
**Workflow:** [47623433860](https://github.com/AssayFlux/Sabnam/actions/runs/47623433860)  
**Result:** success. The dedicated tag workflow completed package installation, tag/package version consistency, the configured test suite, source distribution and wheel build, Twine validation, and CI artifact upload. It did not run the separate 14-example/benchmark/figure matrix workflow and did not generate the PDF/DOCX. The exact job log shows the test step succeeded but the summary in this record does not assert a test count not captured in the tag workflow record.

The tag object is annotated but unsigned; GitHub reports `verification.verified=false`, reason `unsigned`. Its tagger email is the literal placeholder `YOUR_GITHUB_EMAIL`; the target commit author/committer email is `assayflux@gmail.com`. The tag's peeled commit remains correct. Do not rewrite this immutable tag as part of manuscript remediation.

## Post-tag remediation boundary

The branch `Publication/Mathmatics-Foundation/v0.1.0` was created from the verified tag target for citation and dedication corrections. It requires its own exact-head workflow result. No CI claim for that branch is made in this report until the run is observed.


## v0.1.0 candidate exact-head CI — 2026-12-06

**Candidate branch:** `Publication/Mathmatics-Foundation/v0.1.0`  
**Exact tested commit:** `5486e995865a86fce71e13e81f2b7803ec0a4247`  
**Workflow run:** [47629430706](https://github.com/AssayFlux/Sabnam/actions/runs/47629430706)  
**Overall result:** success.

The four-version matrix (Python 3.10, 3.11, 3.12 and 3.13) completed successfully. All matrix jobs passed the version-metadata consistency check, Python test suite, manuscript bibliography consistency check, and all fourteen configured worked examples. The Python 3.12 job additionally passed the reproducible benchmark run, manuscript SVG figure generation, artifact upload, source/wheel build, Twine validation and distribution artifact upload. This run validates the exact candidate commit above; it does not generate the thesis PDF or DOCX, provide independent mathematical review, or constitute a release/tag/Zenodo deposit.
