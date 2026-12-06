# SABNAM — v0.1.0 Mathematics Foundation Release Checklist

**Version:** 0.1.0  
**Development branch:** `Alpha`  
**Publication branch:** `Publication/Mathmatics-Foundation/v0.1.0`  
**Author:** Md Safarujjaman  
**Scope:** mathematical and computational research software  
**Status:** snapshot prepared; exact-head CI, tag replacement, external review and archive deposit remain gates.

## Release meaning

v0.1.0 is the **Mathematics Foundation**: a reproducible mathematical/computational reference project. It is not a completed new mathematical discipline, experimentally validated specimen model, cryptographic primitive or post-quantum security product. Physical specimen validation is explicitly out of scope.

## Snapshot and tag history

- Publication branch created from Alpha commit `fdd5e9a50e793948733964de7e21a8198d00d87f`.
- Existing annotated tag `v0.1.0`: tag object `91cd41bf39271949dfbe66d91d5ac94da51993ba`; target commit `8795a5b1773968602f841c20062b2003764667de`.
- Old target preserved on `Archive/pre-foundation-v0.1.0`.
- New branch: `Publication/Mathmatics-Foundation/v0.1.0`. Git ref names cannot contain spaces; the branch uses a hyphen in “Mathmatics-Foundation”.
- Existing tag initially pointed to the historical snapshot; its commit is preserved on `Archive/pre-foundation-v0.1.0`. The publication workflow is being equipped with a guarded tag job that runs only for the designated freeze commit, after all test-matrix jobs pass, and verifies the archival branch before replacing the annotated tag. Do not treat the old tag as the new snapshot until the new ref is verified.

## Internal preparation gates

- [x] Create publication branch from current Alpha source.
- [x] Preserve historical tag target on archival branch.
- [x] Create consolidated mathematics foundation dossier.
- [x] Create proof/claim register with assumptions and evidence classes.
- [x] Create bibliography/source verification map.
- [x] Retain adverse numerical evidence and explicit model boundaries.
- [x] Separate future security/post-quantum work from v0.1.0.
- [ ] Run exact-head CI after publication-branch documentation commit.
- [ ] Reconcile all remaining stale status statements and manuscript citations.
- [ ] Inspect final sdist/wheel and repository archive for secrets, credentials and temporary files.
- [ ] Freeze final publication SHA.

## Exact release/tag operation (repository owner)

Only after publication-branch CI passes and the final SHA is frozen, inspect the archival branch and then replace the stale tag with an annotated tag on the exact publication SHA:

```bash
git fetch origin --tags
git switch --detach <FINAL_PUBLICATION_SHA>
git tag -d v0.1.0
git tag -a v0.1.0 <FINAL_PUBLICATION_SHA> -m "SABNAM v0.1.0 — Mathematics Foundation"
git push origin :refs/tags/v0.1.0
git push origin refs/tags/v0.1.0
```

Do not execute before the final commit is frozen. Verify that `Archive/pre-foundation-v0.1.0` still points to the old target before deleting the old tag.

## Zenodo deposit

1. Connect the repository to Zenodo and enable GitHub release archiving.
2. Publish the GitHub Release from the exact new annotated tag.
3. Review imported title, author, abstract, license, version, keywords and related identifiers.
4. Publish the Zenodo record and record the DOI actually assigned.
5. Add that DOI to citation metadata in a separate follow-up commit; never invent one.
6. Journal or other publication-house submission and peer review are separate external processes.

Zenodo provides archive persistence and DOI assignment; deposit does not certify peer review or novelty.

## External scholarly gates

- [ ] Independent proof review of registered statements and ODE hypotheses.
- [ ] Independent prior-art/novelty assessment.
- [ ] Exact equation-by-equation comparison with primary oloid sources.
- [ ] Independent numerical reproduction or solver comparison where feasible.
- [ ] Reviewer comments and author responses recorded.

## Explicit non-claims

No physical specimen validation; no unique physical SU(2) connection; no general rigid Coulomb hybrid solver; no cryptographic hardness proof; no quantum-resistance claim.


## Exact-head verification boundary — 2026-12-06

Publication-branch CI run `47608136308` passed all four jobs on commit `475a5e2301aadcb02e8be816e9442233c300f20c`. The Python 3.12 log confirms 196 tests passed, all 14 worked examples, benchmark and figure generation, package build and Twine validation; artifacts: research `15970191386`, distributions `15970450843`. Subsequent documentation-only commits advanced the branch to `4136a0b2852b6a9ff4b61150a11fdbcf12f132c2`. Therefore run 47608136308 does **not** verify the current final branch head. A fresh exact-head run is still required before freezing/tagging. Do not report the current head as CI-passed until that run exists.


- [x] Final publication snapshot CI passed on commit `9b55e7407ecbeb062b93d7e89d791a2198e819a5`, run [47608309571](https://github.com/AssayFlux/Sabnam/actions/runs/47608309571), all Python 3.10–3.13 jobs; 196 tests, 14 examples, benchmark/figures, package build and Twine checks passed.
- [ ] Replace the historical annotated tag `v0.1.0` with an annotated tag on the final frozen publication SHA (manual Git operation required).
- [ ] Zenodo deposit and DOI assignment after tag/release.
- [ ] Independent external proof and novelty review.


**Latest exact-head CI:** commit `c814603d670fd50b26451609935e9e3366b1fb05`, run [47608410089](https://github.com/AssayFlux/Sabnam/actions/runs/47608410089), all four Python jobs passed; 196 tests, 14 examples, benchmark/figures, build and Twine checks passed. The final annotated tag operation, Zenodo deposit and independent review remain outstanding.
