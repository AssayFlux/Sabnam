# SABNAM repository re-audit and remediation record — 2026-12-06

## Scope and immutable baseline

Repository: https://github.com/AssayFlux/Sabnam  
Frozen tag: `v0.1.0`  
Peeled commit: `f734591ff0de3c76d14bc4722942fd8c4d241d22`  
Annotated tag object: `3daa3c352d8fa70891b12eaf506ded67a108e496`  
Remediation branch: `Publication/Mathmatics-Foundation/v0.1.0`

The existing tag was independently read through GitHub's Git tag API. It points to the expected commit. The dedicated tag workflow [47623433860](https://github.com/AssayFlux/Sabnam/actions/runs/47623433860) completed successfully and passed its configured version check, test suite, source/wheel build and Twine validation. The tag is unsigned, and its tagger email field contains the literal placeholder `YOUR_GITHUB_EMAIL`; the target commit author/committer email is `assayflux@gmail.com`. The tag is left unchanged. Preserve the existing published baseline and issue a later version if required.

## Findings

1. **Vancouver citation mapping defect.** The prior text-only test merely checked that numbers 1–12 appeared; it missed semantic mismatches. Examples: the manuscript attributed the solid oloid inertia to reference 6, while the actual Huisman entry was 9; it cited reference 8 for LCP theory while Cottle et al. were entry 6; SU(2) theory was cited as 10 while Hall was entry 4. The reference order and affected in-text citations have been corrected on this branch using first-citation order. The new mapping is recorded in `research/BIBLIOGRAPHY_VERIFICATION.md`. Primary-source equation-by-equation review remains open.
2. **Missing typeset paper files.** The v0.1.0 tree contains the Markdown source, SVG figures and generation source, but not verified committed `SABNAM_Vancouver_Manuscript.pdf` or `.docx` deliverables. The manifest and upload guide now say so explicitly. No file is to be represented as typeset until generated and visually inspected.
3. **Dedication addition.** The agreed “A Dedication Beyond Equations” passage is added to root `DEDICATION.md` and the manuscript on this branch. Sabnam Sultana remains dedicatee only; Md Safarujjaman remains sole author; the authorship clarification is retained.
4. **Stale release instructions.** Some historical checklist/upload/reproducibility paragraphs still describe the tag as absent or obsolete. The new addenda establish the current tag/CI state and clearly separate the frozen v0.1.0 baseline from this untagged v0.1.0 remediation candidate. Historical records are preserved as dated history, not silently rewritten.
5. **Scientific claim boundaries.** Retain all explicit caveats: the contact ODE result is model-scoped; impact LCP is finite-contact/frictionless/instantaneous; Newton–Euler uses supplied wrenches; SU(2) conjugation is efficiently invertible when its propagator is known; no cryptographic primitive, hardness reduction, post-quantum result, general rigid Coulomb solver, or generally novel theorem is claimed. Independent mathematical/novelty review remains external. Physical-object testing is out of scope.

## Changes made on this branch

- Corrected semantic citation numbering and reordered the Vancouver list by first citation.
- Reordered BibTeX records to the same reference sequence while preserving keys.
- Added the agreed dedication passage to root dedication and paper.
- Rewrote the upload guide to distinguish frozen v0.1.0 from the v0.1.0 candidate and to identify absent PDF/DOCX files.
- Bumped pyproject, runtime __version__, CFF, Zenodo software metadata and preprint metadata together to 0.1.0; updated README, changelog, paper README, release checklist and documentation URLs. The v0.1.0 tag has not been created.
- Updated the Zenodo manifest, reproducibility statement, bibliography verification, publication checklist and test execution report with exact tag provenance and outstanding gates.

## Remaining release gates

- [x] Exact-head CI passed on `5486e995865a86fce71e13e81f2b7803ec0a4247` (workflow 47629430706).
- Generate PDF and DOCX from the canonical Markdown source and inspect every PDF page.
- Verify each bibliographic record and DOI at primary publisher/author records; perform equation-by-equation source comparison.
- Run exact-head CI on the aligned v0.1.0 candidate; create the v0.1.0 tag only after all release gates pass.
- Generate source archive and SHA-256 checksums from the exact final tag.
- Obtain independent mathematical proof and novelty review; do not claim it has occurred.
- Zenodo deposit and DOI minting remain user actions.

The v0.1.0 candidate exact-head CI passed on the recorded commit. PDF/DOCX generation and inspection, full equation/source review, independent mathematical proof/novelty review, tag creation and Zenodo deposit remain outstanding. This record documents repository remediation, not peer review, independent validation, or publication acceptance.
