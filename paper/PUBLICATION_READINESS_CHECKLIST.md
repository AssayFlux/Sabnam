# SABNAM — Publication Readiness Checklist

**Sole author:** Md Safarujjaman  
**ORCID:** 0009-0003-0132-332X  
**Frozen baseline:** `v0.1.0` → `f734591ff0de3c76d14bc4722942fd8c4d241d22`  
**Remediation candidate:** `Publication/Mathmatics-Foundation/v0.1.1`  
**Scope:** Mathematical and computational research only.

## A. Verified baseline

- [x] Annotated `v0.1.0` tag exists and peels to the recorded publication commit.
- [x] Dedicated tag workflow [47623433860](https://github.com/AssayFlux/Sabnam/actions/runs/47623433860) passed package/tag version consistency, configured tests, sdist/wheel build, and Twine validation on the exact tag commit.
- [x] Source contains the mathematical modules, tests, worked examples, benchmark harness, SVG figure source, manuscript, references and research dossiers.
- [x] Explicitly distinguish standard mathematics and prior art from project-specific implementation and model-scoped propositions.
- [x] Preserve All Rights Reserved notice and do not imply an OSI/open-source or general reuse license.

## B. Remediation branch changes

- [x] Correct semantic Vancouver citation mapping and reorder the numbered bibliography by first citation.
- [x] Reorder BibTeX records to match the Vancouver sequence while retaining citation keys.
- [x] Add the approved “A Dedication Beyond Equations” passage to root dedication and manuscript; retain sole-author clarification.
- [x] Correct Zenodo upload guidance and distinguish the frozen v0.1.0 tag from the untagged remediation candidate.
- [x] Record exact tag provenance and unsigned/placeholder tagger metadata.
- [x] Enable the Python test matrix on the remediation branch.
- [ ] Exact-head CI passes on the final remediation branch SHA.
- [ ] Review all changed files and the complete PR diff before merging.

## C. Manuscript and bibliography gates

- [x] Every citation number 1–12 appears in the manuscript.
- [x] First appearance order is 1 through 12 and the standalone Vancouver list has entries 1–12.
- [x] In-text citation mapping was semantically corrected against the current bibliography records.
- [ ] Verify every source record against publisher/author primary records; resolve DOI and arXiv identifiers.
- [ ] Compare equations attributed to prior work against the primary sources line by line.
- [ ] Independently verify every displayed derivation, theorem hypothesis and numerical claim.
- [ ] Generate PDF and DOCX from the same final source.
- [ ] Inspect every PDF page for glyphs, equation layout, figures, captions, tables, references and pagination.

## D. Release and archive gates

- [ ] Decide whether to issue v0.1.1; do not retarget or delete the existing v0.1.0 tag.
- [ ] If issuing v0.1.1, update pyproject.toml, package __version__, CITATION.cff, .zenodo.json, paper metadata, README, changelog and manifests together.
- [ ] Run exact-head CI after the version metadata change.
- [ ] Create a new annotated tag only on the exact CI-passed publication commit; use the correct configured Git identity and preferably a verified signing key.
- [ ] Generate the source archive from that exact tag and record SHA-256 checksums.
- [ ] Inspect Zenodo metadata, access and custom All Rights Reserved rights preview.
- [ ] Deposit and verify the record; only then record the minted DOI.

## E. Research claim boundaries

- [x] Physical-object testing, specimen characterization, friction/material measurement, traction calibration and experimental validation are explicitly out of scope.
- [x] SU(2) conjugation is identified as standard and invertible when the propagator is known.
- [x] No general rigid Coulomb hybrid solver or uniquely derived physical SU(2) connection is claimed.
- [x] No generally novel theorem, cryptographic primitive, hardness reduction or post-quantum security result is claimed.
- [ ] Independent mathematical proof review and novelty assessment (external; not yet completed).

## Current decision

The v0.1.0 software tag passed its dedicated configured validation workflow. The separate remediation branch has corrected important manuscript citation and dedication issues, but it is not yet a release. The PDF/DOCX deliverables, exact-head CI for the remediation branch, primary-source citation verification, and independent external mathematical review remain outstanding. Do not call the thesis package publication-ready until the applicable gates above are completed.
