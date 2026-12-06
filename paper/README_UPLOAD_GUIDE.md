# Zenodo upload guide — SABNAM v0.1.1

**Canonical candidate branch:** `Publication/Mathmatics-Foundation/v0.1.1`  
**Version:** 0.1.1  
**Author:** Md Safarujjaman  
**ORCID:** 0009-0003-0132-332X  
**Rights:** Copyright © 2026 Md Safarujjaman. All rights reserved.  
**Status:** publication candidate; do not publish until exact-head CI and final PDF inspection pass.

## 1. Preserve version provenance

The existing `v0.1.0` tag is an immutable earlier snapshot at commit `5f99c4fde54292debf42baa95db0642ea2066617`. Do not move or overwrite it. This revision updates package metadata and the manuscript to 0.1.1. The new `v0.1.1` tag must be created only after the current branch head passes its own CI. Do not cite the v0.1.0 tag as the source of v0.1.1 files.

## 2. Recommended Zenodo records

Use two records if both the software and the paper are to be independently citable:

1. **Software record:** use repository-root `.zenodo.json` (upload type `software`). Upload the exact tagged source archive, the paper PDF, editable manuscript, bibliography, license/rights files, citation metadata, figures and reproducibility records.
2. **Preprint record:** use `paper/zenodo-paper-metadata.json` as the manual metadata template (upload type `publication`, subtype `preprint`). Upload the final PDF as the primary file, plus the editable Markdown/DOCX and supplementary figures if desired. Link the software record after its DOI exists.

If you prefer a single record, use the software record and include the PDF as a companion file; do not label the software record as a peer-reviewed journal article.

## 3. Software archive contents

Upload a source ZIP created from the exact `v0.1.1` tag, not from a moving branch. The archive should include:

- `src/`, `tests/`, `examples/`, `benchmarks/`, `scripts/`
- `research/`, `docs/`, `paper/`
- `README.md`, `CHANGELOG.md`, `LICENSE`, `RIGHTS_AND_REUSE.md`, `DEDICATION.md`
- `pyproject.toml`, `CITATION.cff`, `.zenodo.json`

Do not include caches, virtual environments, local build folders, or untracked machine-specific files. Preserve the full source tree, tests, examples, benchmark scripts, and figures.

## 4. Paper files

The paper package should contain:

- `SABNAM_Vancouver_Manuscript.pdf` — final inspected PDF;
- `SABNAM_Vancouver_Manuscript.docx` — editable document;
- `SABNAM_Vancouver_Manuscript.md` — source;
- `Vancouver_References.txt` and `references.bib`;
- figure files and the figure-generation script;
- this guide and the paper metadata JSON.

The PDF must be generated from the manuscript source, visually inspected page by page, and checked for missing glyphs, broken equations, clipped tables, incorrect page numbering, and citation/reference mismatches. A Markdown file is not a substitute for the PDF.

## 5. Zenodo rights settings

Set access to **Open** for reading. For the rights field choose the platform's **Other / Closed** custom-rights option, if available, and enter the exact name:

`SABNAM — All Rights Reserved`

Include both `LICENSE` and `RIGHTS_AND_REUSE.md` in the archive. Do not choose MIT, Apache-2.0, BSD, CC0, or a Creative Commons license that grants reuse rights. Public access does not itself grant permission to reproduce or adapt the protected work. Preserve statutory exceptions and third-party licenses. Inspect the final Zenodo preview before publishing; the JSON alone does not guarantee the platform's displayed rights wording.

## 6. DOI and citation

Do not invent or prefill a DOI. Zenodo will mint a DOI for the exact record when it is published. After publication:

1. Open the record and verify title, author, ORCID, version, files, license and access.
2. Copy the version-specific DOI and concept DOI separately.
3. Update repository citation instructions only after the DOI landing page resolves and matches the record.
4. Cite the exact version DOI in papers and software references.

## 7. Final pre-publication checklist

- [ ] Current v0.1.1 branch head is recorded.
- [ ] Exact-head CI passes all configured Python versions.
- [ ] Package source distribution and wheel build.
- [ ] Twine metadata check passes.
- [ ] Fourteen examples and benchmark campaign complete.
- [ ] Vancouver citations are sequential and every in-text number maps to one reference.
- [ ] PDF has been visually inspected.
- [ ] Source ZIP is generated from the exact v0.1.1 tag.
- [ ] SHA-256 checksums are recorded.
- [ ] Rights field says `SABNAM — All Rights Reserved`.
- [ ] No unverified DOI is present.
- [ ] The record description says the manuscript is not peer reviewed.
- [ ] No physical validation, novelty, or cryptographic claim is overstated.

Zenodo is an archival DOI service, not peer review. Do not describe the deposit as peer-reviewed publication.
