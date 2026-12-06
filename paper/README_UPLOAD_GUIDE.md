# SABNAM — Zenodo Upload Guide

**Author:** Md Safarujjaman  
**ORCID:** 0009-0003-0132-332X  
**Publication branch:** `Publication/Mathmatics-Foundation/v0.1.0`  
**Development branch:** `Alpha`  
**Release:** 0.1.0 Mathematics Foundation  
**Tag target:** owner-created fresh `v0.1.0` tag on the final exact-head-verified publication commit

## Choose the record type

1. **Software archive:** upload the exact source archive for the verified publication commit. Use Zenodo upload type **Software**.
2. **Research paper:** upload a typeset and visually inspected PDF of `SABNAM_Vancouver_Manuscript.md`, with the bibliography and figures. Use Zenodo upload type **Publication**. Do not upload the Markdown source as a PDF.
3. If you want both, create separate, clearly cross-linked records; do not imply the software record is a peer-reviewed article.

## Software upload contents

- Exact source archive from the publication commit (ZIP or TAR.GZ).
- `LICENSE` and `RIGHTS_AND_REUSE.md`.
- `CITATION.cff`, `.zenodo.json`, and `README.md`.
- `research/TEST_EXECUTION_REPORT.md`, `research/PROOF_AND_CLAIM_REGISTER_v0.1.0.md`, `research/MATHEMATICAL_PROOF_AUDIT.md`, `research/LITERATURE_AND_NOVELTY_AUDIT.md`, `research/BIBLIOGRAPHY_VERIFICATION.md`, and `research/RESEARCH_SCOPE_AND_EVIDENCE_POLICY.md`.
- `paper/figures/generated/` and `paper/Vancouver_References.txt`.

## Paper upload contents

- Final PDF generated from `paper/SABNAM_Vancouver_Manuscript.md` and visually inspected.
- `paper/Vancouver_References.txt` and the figure source/renderings.
- `LICENSE` and `RIGHTS_AND_REUSE.md`.
- Optional editable Markdown manuscript and reproducibility statement.

A final typeset PDF is not currently committed in the repository. Generate it after the manuscript and figure review; do not fabricate a PDF filename or rename Markdown to PDF.

## Zenodo metadata

- Title: SABNAM v0.1.0: Mathematics Foundation — Spatial Algebra and Bidirectional Nonlinear Analytical Mechanics
- Creator: Md Safarujjaman
- ORCID: 0009-0003-0132-332X
- Version: 0.1.0 only for an exact matching snapshot
- Access: Open (publicly readable)
- License: Other/Closed (`other-closed`); include the complete All Rights Reserved notice
- Article status: Not peer reviewed
- Description: include the exact Git commit SHA and successful exact-head CI run ID

## Rights notice

Copyright © 2026 Md Safarujjaman. All rights reserved. Public access is for reading and evaluation only. No permission is granted to reproduce, modify, redistribute, publish, sublicense or commercially exploit SABNAM without prior written permission, subject to applicable statutory exceptions and third-party licenses. Do not select MIT or a Creative Commons/open-source license.

## DOI

Let Zenodo mint a new DOI for this deposit. The previously supplied identifier `10.5281/zenodo.24885770` remains unverified and is not used as the identifier for this release.

## Final checks

- [ ] Fresh exact-head CI passes on the final publication commit after the last repository change.
- [ ] Owner deletes all pre-existing tags locally/remotely, then creates `v0.1.0` on that exact publication commit.
- [ ] Archive SHA-256 and commit SHA are recorded.
- [ ] PDF equations, symbols, fonts, figures, captions and references are visually checked.
- [ ] License selection is Other/Closed and matches the included notice.
- [ ] All claims are bounded as in the manuscript; no physical test or cryptographic-hardness claim is implied.
- [ ] Zenodo preview is checked before publishing.
