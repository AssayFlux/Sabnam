# Zenodo upload guide — SABNAM v0.1.1 candidate

**Frozen baseline:** `v0.1.0` at `f734591ff0de3c76d14bc4722942fd8c4d241d22`  
**Candidate branch:** `Publication/Mathmatics-Foundation/v0.1.1`  
**Candidate package version:** `0.1.1` (unreleased)  
**Author:** Md Safarujjaman  
**ORCID:** 0009-0003-0132-332X  
**Rights:** Copyright © 2026 Md Safarujjaman. All rights reserved.  
**Status:** v0.1.0 tag is frozen and CI-validated; v0.1.1 metadata and manuscript corrections are implemented on a candidate branch. Exact-head CI passed on commit `5486e995865a86fce71e13e81f2b7803ec0a4247` ([run 47629430706](https://github.com/AssayFlux/Sabnam/actions/runs/47629430706)). Final PDF/DOCX generation and inspection, full equation/source review and the release tag remain outstanding.

## 1. Preserve release provenance

Do not move, delete, or recreate the existing `v0.1.0` tag. Its dedicated GitHub Actions run [47623433860](https://github.com/AssayFlux/Sabnam/actions/runs/47623433860) passed package/tag version consistency, the configured test suite, source/wheel build and Twine validation for the exact tag target. The tag is unsigned and its tagger email field contains the literal placeholder `YOUR_GITHUB_EMAIL`; this metadata imperfection does not change the peeled commit.

The `v0.1.1` branch bumps package/CFF/Zenodo version metadata together and corrects manuscript citations, bibliography and dedication. It is not a release until the final branch SHA passes exact-head CI, the manuscript PDF/DOCX are generated and inspected, and a new annotated `v0.1.1` tag is created on that exact commit. Never upload the candidate branch as v0.1.0.

## 2. Recommended Zenodo records

Use separate records if both software and manuscript are to be independently citable:

1. **Software record:** upload a source archive generated from the exact final `v0.1.1` tag, with repository-root `.zenodo.json` metadata.
2. **Preprint record:** upload the final visually inspected PDF as primary file, with optional DOCX/Markdown, references and figures. Identify it as a preprint, not a peer-reviewed journal article. Link the software DOI after it exists.

## 3. Required paper files

- `SABNAM_Vancouver_Manuscript.pdf` — generated and visually inspected PDF;
- `SABNAM_Vancouver_Manuscript.docx` — editable document;
- `SABNAM_Vancouver_Manuscript.md` — canonical source;
- `Vancouver_References.txt` and `references.bib`;
- figures, captions, generation script and provenance;
- metadata and reproducibility records.

The PDF and DOCX are not currently verified committed artifacts. Do not rename Markdown to PDF. Generate both from the same final source. Inspect every PDF page for glyphs, equations, line wrapping, figure placement, tables, citation mapping and page numbering.

## 4. Rights and metadata

Set access to Open for public reading if desired. In Zenodo's rights selector choose Other/Closed and enter `SABNAM — All Rights Reserved`, if the interface supports a custom label. Inspect the final preview. Do not choose MIT, Apache-2.0, BSD, CC0 or a Creative Commons reuse license. Include `LICENSE` and `RIGHTS_AND_REUSE.md`. Public access is not a reuse license; statutory exceptions and third-party rights remain applicable.

## 5. DOI and citation

Do not invent or prefill a DOI. Zenodo mints the DOI for the actual deposited record. After publication, verify the DOI landing page, title, author, ORCID, version, files, access and rights before updating citation instructions.

## 6. Final deposit gates

- [x] Exact-head CI passed on candidate SHA `5486e995865a86fce71e13e81f2b7803ec0a4247` ([run 47629430706](https://github.com/AssayFlux/Sabnam/actions/runs/47629430706)).
- [ ] Tests, all configured examples, benchmarks, figures, sdist/wheel and Twine checks pass.
- [x] Python package, runtime, CFF and Zenodo version metadata are aligned to 0.1.1 candidate.
- [x] Vancouver citation numbers are semantically mapped and first-citation order is 1–12.
- [ ] Verify all primary-source bibliographic details and equation-level attributions.
- [ ] Generate PDF and DOCX from the final canonical manuscript.
- [ ] Inspect every PDF page.
- [ ] Generate SHA-256 checksums for every deposited file.
- [ ] Generate source archive from exact v0.1.1 tag; exclude caches and machine-specific files.
- [ ] Confirm All Rights Reserved in the final Zenodo preview.
- [ ] Confirm no unverified DOI and no claims of peer review, novelty, cryptographic hardness or physical validation.

Zenodo is an archival DOI service, not peer review. Physical-object testing, specimen characterization, friction/material measurement and experimental validation are explicitly outside the declared mathematical/computational scope and are not deposit prerequisites.
