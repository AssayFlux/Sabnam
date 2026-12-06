# SABNAM — v0.1.0 Mathematics Foundation Release Checklist

**Version:** 0.1.0  
**Development branch:** `Alpha`  
**Frozen publication branch:** `Publication/Mathmatics-Foundation/v0.1.0`  
**Revision branch:** `Publication/Mathmatics-Foundation/v0.1.0-Release-Candidate`  
**Author:** Md Safarujjaman  
**Scope:** mathematical and computational research software  
**Assessment date:** 2026-12-06

## Release meaning

v0.1.0 is a Mathematics Foundation software/research snapshot. It is not a peer-reviewed original-theory paper, physical specimen validation, a general rigid Coulomb solver, a cryptographic primitive or a post-quantum security product.

## Tag and branch integrity

- Frozen publication snapshot commit: `59a2e07c6b22a02a5d55f60936d33aa5e56b5143`.
- The publication freeze workflow completed and created the annotated `v0.1.0` tag at that snapshot (workflow run 47608596769).
- The historical pre-foundation target `8795a5b1773968602f841c20062b2003764667de` is preserved on `Archive/pre-foundation-v0.1.0`.
- The tag must remain immutable. Never use `git push --force`, delete/recreate the tag, or move it to the revision branch.
- The `Publication/Mathmatics-Foundation/v0.1.0-Release-Candidate` branch carried post-freeze manuscript and documentation corrections and was merged by PR #4. The resulting publication-branch merge commit is `dedb25e9dd5733401f745f9126f0f19e7a679161`. The immutable `v0.1.0` tag still points to the earlier frozen commit and does not include these revisions.
- A tag points to a commit; it is not a branch label. The v0.1.0 tag is on the publication branch's frozen commit, and remains reachable from that branch even after later commits are added.

## Evidence already recorded for the frozen snapshot

- CI run 47608596769 completed successfully for the freeze operation after the test job.
- The preceding exact source verification recorded 196 tests, 14 worked examples, Python 3.10–3.13, benchmark/figure generation, package build and Twine checks.
- These results are tied to their exact tested commit and are not independent proof review or cryptographic validation.

## Revision-branch work

- [x] Add a dedicated cryptographic-potential assessment with formal boundaries and falsification gates.
- [x] Expand the manuscript from a positioning note into a structured mathematical/computational manuscript with explicit scoped proofs and limitations.
- [ ] Reconcile README, paper index, reproducibility statement, results tables and all remaining stale provenance.
- [ ] Correct the tag workflow so it refuses to overwrite an existing tag.
- [x] Revision-branch CI passed on commit `1be93e8d6fac4743a1d45c9c34d841c4fff21a34` (run `47610111201`). A documentation-only provenance update followed; run exact-head CI again on the final synchronized head.
- [ ] Inspect generated artifacts, package metadata and repository archive.
- [ ] Obtain independent mathematical and novelty review before presenting the work as independently validated.

## Cryptographic claims

The existing SU(2) conjugation map (X\mapsto QXQ^\dagger) is efficiently invertible when (Q) is known. It is not a one-way function. Geometry, nonlinearity, numerical sensitivity and runtime do not prove hardness. The companion document `research/CRYPTOGRAPHIC_POTENTIAL_ASSESSMENT.md` specifies what must be defined and tested before any candidate primitive can be considered.

No cryptographic primitive, hardness reduction, classical or quantum security bound, or post-quantum claim is established by v0.1.0.

## Zenodo

1. Verify the exact tagged commit and repository archive.
2. Connect the GitHub repository to Zenodo and publish the GitHub Release from the existing annotated `v0.1.0` tag.
3. Review title, author, abstract, license, version and keywords.
4. Record the supplied software archive DOI `10.5281/zenodo.24885770` and author ORCID `0009-0003-0132-332X`; verify the DOI's Zenodo landing-page title, creator and files before asserting record contents.
5. If metadata changes are required, make a follow-up commit without altering the tag.
6. Peer review and journal submission are separate processes; Zenodo is an archive/DOI service, not a peer-review authority.

## Termux tag verification

Run the guarded, idempotent command sequence in the project handoff instructions. It must confirm that the remote tag resolves to the frozen publication commit and that the tag commit is reachable from the publication branch. If the tag already exists at the correct commit, it must make no change. If the tag is missing, create it only after checking the archival branch and exact CI evidence. If the tag exists at another commit, stop and investigate; never force it.


## Persistent identifiers

- Software archive DOI supplied by the author: https://doi.org/10.5281/zenodo.24885770
- Author ORCID: https://orcid.org/0009-0003-0132-332X
- DOI landing-page metadata was not independently verified during this repository update; the identifier is recorded as supplied.
