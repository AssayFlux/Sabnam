# SABNAM — Publication Upload Checklist

## Source branch
Use **Publication/Mathmatics-Foundation/v0.1.0-Vancouver-Revision** for review of the updated manuscript and documentation. It is based on publication snapshot commit 12e81e1b1da72c061f8f4ced1380af890fb69777.

The established publication branch Publication/Mathmatics-Foundation/v0.1.0 remains the base snapshot. The historical annotated Git tag v0.1.0 remains untouched and points to the older frozen snapshot. Do not say the updated Vancouver paper is already contained in that old tag.

## Files for a paper deposit
1. SABNAM_Vancouver_Research_Paper.pdf — primary article PDF (generate and verify before upload).
2. SABNAM_Vancouver_Manuscript.md — editable manuscript source.
3. figures/ — source and rendered diagrams used by the paper.
4. Vancouver_References.txt — standalone numbered bibliography.
5. README_UPLOAD_GUIDE.md — scope and upload notes.

## Optional software archive deposit
If archiving software alongside the paper, include the source archive and exact CI research/distribution artifacts for the same commit. Do not mix artifacts from different commits without stating provenance.

## Metadata
- Author: Md Safarujjaman
- ORCID: 0009-0003-0132-332X
- Article status: not peer reviewed
- Physical-object testing: explicitly out of scope
- DOI supplied by author: 10.5281/zenodo.24885770 — verify the landing page and version metadata before assigning it to this exact manuscript.

## License
The revised repository branch states All Rights Reserved. Confirm the actual Zenodo license/terms supported by the deposit interface before upload. Do not select an open license that contradicts the author's stated restrictions. Public repository visibility and platform features may still permit platform-level forking; a LICENSE notice cannot override platform terms or statutory exceptions.

## Before publishing
- [ ] Review final PDF rendering, equations, figure captions and references.
- [ ] Confirm all figure files are included and readable.
- [ ] Confirm author and ORCID metadata.
- [ ] Verify DOI ownership and whether it is a concept DOI or version DOI.
- [ ] Ensure the deposit describes only the exact files and commit uploaded.
- [ ] Keep the manuscript labelled not peer reviewed unless review actually occurs.
