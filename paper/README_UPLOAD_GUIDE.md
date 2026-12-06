# Zenodo upload guide — SABNAM publication candidate

**Frozen baseline:** `v0.1.0` at `f734591ff0de3c76d14bc4722942fd8c4d241d22`  
**Remediation branch:** `Publication/Mathmatics-Foundation/v0.1.1`  
**Author:** Md Safarujjaman  
**ORCID:** 0009-0003-0132-332X  
**Rights:** Copyright © 2026 Md Safarujjaman. All rights reserved.  
**Status:** v0.1.0 software tag is CI-validated; v0.1.1 is an untagged remediation candidate and is not yet a release.

## 1. Preserve release provenance

Do not move, delete, or recreate the existing `v0.1.0` tag. It is an immutable baseline at commit `f734591ff0de3c76d14bc4722942fd8c4d241d22`. Its dedicated GitHub Actions run [47623433860](https://github.com/AssayFlux/Sabnam/actions/runs/47623433860) passed the configured tag validation, package version check, test suite, source/wheel build and Twine validation. That workflow did not generate the manuscript PDF/DOCX, perform the bibliography semantic audit, or establish independent mathematical review.

The current remediation branch corrects manuscript citation mapping and dedication text. It must receive its own exact-head CI, PDF/DOCX generation and inspection, and a complete metadata/version review before any v0.1.1 tag or deposit is considered. Never upload the remediation branch under the v0.1.0 label.

## 2. Recommended Zenodo records

Use separate records if both the software and manuscript are to be independently citable:

1. **Software record:** upload a source archive generated from the exact final release tag, plus repository software metadata. For the already tagged v0.1.0 baseline, use only if you intentionally deposit that exact baseline and clearly disclose that the separate manuscript typesetting package is not included in that source tag. Prefer waiting for a corrected release if the article and software are intended to describe the same snapshot.
2. **Preprint record:** upload the final visually inspected PDF as the primary file, with optional DOCX/Markdown, references, and figures. Identify it as a preprint, not a peer-reviewed journal article.

## 3. Required paper files

- `SABNAM_Vancouver_Manuscript.pdf` — final generated and visually inspected PDF;
- `SABNAM_Vancouver_Manuscript.docx` — editable document;
- `SABNAM_Vancouver_Manuscript.md` — canonical source;
- `Vancouver_References.txt` and `references.bib`;
- figures, captions, generation script and provenance;
- metadata and reproducibility records.

**Current audit status:** the PDF and DOCX are not present as verified committed files in the tagged v0.1.0 tree. Do not rename Markdown to PDF or claim that the manuscript is typeset. Generate both from the revised source and inspect every PDF page for equations, glyphs, line breaks, figure placement, citations and page numbering.

## 4. Rights and metadata

Set access to Open for public reading if desired. In the Zenodo rights selector choose Other/Closed and enter `SABNAM — All Rights Reserved`, if the interface supports a custom rights label. Inspect the final preview. Do not choose MIT, Apache-2.0, BSD, CC0 or a Creative Commons reuse license. Include `LICENSE` and `RIGHTS_AND_REUSE.md`. Public access is not a reuse license; statutory exceptions and third-party rights remain applicable.

## 5. DOI and citation

Do not invent or prefill a DOI. Zenodo mints the DOI for the actual deposited record. After publication, resolve the DOI landing page, confirm the metadata/files/rights, and then update citation instructions with the version-specific DOI and concept DOI as appropriate.

## 6. Final deposit gates

- [ ] Select one exact release commit and verify exact-head CI on that SHA.
- [ ] Verify source distribution, wheel and Twine checks.
- [ ] Run all configured tests and examples; preserve exact commit/run provenance.
- [ ] Re-run semantic citation-number audit and manually verify primary source records.
- [ ] Generate PDF and DOCX from the same canonical manuscript source.
- [ ] Inspect PDF page-by-page; verify figures, equations, references and page numbering.
- [ ] Generate SHA-256 checksums for every deposited file.
- [ ] Verify source archive contents and exclude caches/secrets/local artifacts.
- [ ] Confirm All Rights Reserved wording in the final Zenodo preview.
- [ ] Confirm no unverified DOI and no claims of peer review, novelty, cryptographic hardness or physical validation.

Zenodo is an archival DOI service, not peer review. Physical-object testing, specimen characterization, friction/material measurement and experimental validation are explicitly outside the declared mathematical/computational scope and are not deposit prerequisites.
