# SABNAM — Publication Readiness Checklist

**Sole author:** Md Safarujjaman  
**ORCID:** 0009-0003-0132-332X  
**Frozen baseline:** `v0.1.0` → `f734591ff0de3c76d14bc4722942fd8c4d241d22`  
**Candidate:** `Publication/Mathmatics-Foundation/v0.1.1`, package version `0.1.1` (unreleased)  
**Scope:** Mathematical and computational research only.

## A. Verified baseline

- [x] Annotated v0.1.0 tag exists and peels to the recorded commit.
- [x] Dedicated tag workflow [47623433860](https://github.com/AssayFlux/Sabnam/actions/runs/47623433860) passed version check, configured tests, sdist/wheel build and Twine validation on the exact tag commit.
- [x] Source contains mathematical modules, tests, examples, benchmark harness, three SVG figures, manuscript, references and research dossiers.
- [x] Preserve All Rights Reserved; do not imply an OSI/open-source or general reuse license.

## B. v0.1.1 remediation implemented

- [x] Correct semantic Vancouver citation mapping and reorder references by first citation.
- [x] Synchronize embedded manuscript bibliography, standalone Vancouver list and BibTeX record order.
- [x] Correct Huisman arXiv date and Hairer–Wanner–Nørsett author order; add publisher identifiers where available.
- [x] Add approved “A Dedication Beyond Equations” passage; retain sole-author clarification.
- [x] Correct Zenodo guidance, provenance, CI branch coverage and artifact naming.
- [x] Bump package, runtime, CFF and Zenodo metadata to candidate version 0.1.1.
- [x] Exact-head CI passed on candidate commit `5486e995865a86fce71e13e81f2b7803ec0a4247` ([workflow 47629430706](https://github.com/AssayFlux/Sabnam/actions/runs/47629430706)).
- [ ] Review the complete candidate diff before merging or tagging.

## C. Manuscript and bibliography gates

- [x] Citation numbers 1–12 appear and first-appearance order is 1–12.
- [x] Embedded and standalone Vancouver reference lists match exactly.
- [x] BibTeX contains twelve corresponding records in the same order with stable keys.
- [x] Primary publisher/host metadata spot-checks recorded for all twelve records.
- [ ] Complete equation-by-equation primary-source comparison and reference copyedit.
- [ ] Independently verify all displayed derivations, theorem hypotheses and numerical claims.
- [ ] Generate PDF and DOCX from the same final source.
- [ ] Inspect every PDF page for glyphs, equations, figures, captions, tables, references and pagination.

## D. Release and archive gates

- [x] Exact-head CI passed on `5486e995865a86fce71e13e81f2b7803ec0a4247`: Python 3.10–3.13 tests/examples; Python 3.12 benchmarks, figures, sdist/wheel and Twine ([run 47629430706](https://github.com/AssayFlux/Sabnam/actions/runs/47629430706)).
- [ ] Generate PDF/DOCX and checksums from the final source.
- [ ] Generate source archive from the exact v0.1.1 tag; exclude caches and machine-specific files.
- [ ] Inspect Zenodo metadata, access and custom All Rights Reserved rights preview.
- [ ] Create a new annotated v0.1.1 tag only after exact-head CI and manuscript checks; preserve v0.1.0 unchanged.
- [ ] Deposit and verify the Zenodo record; only then record the minted DOI.

## E. Research claim boundaries

- [x] Physical-object testing, specimen characterization, material/friction measurement, traction calibration and experimental validation are explicitly out of scope.
- [x] SU(2) conjugation is identified as standard and invertible when its propagator is known.
- [x] No general rigid Coulomb hybrid solver or uniquely derived physical SU(2) connection is claimed.
- [x] No generally novel theorem, cryptographic primitive, hardness reduction or post-quantum security result is claimed.
- [ ] Independent mathematical proof review and novelty assessment (external; not completed).

## Current decision

The v0.1.0 tag passed its dedicated configured validation workflow and remains immutable. The v0.1.1 candidate contains the citation, dedication, bibliography and metadata corrections, but it is not yet released. The exact-head CI now passes. Typeset PDF/DOCX generation and inspection, full equation/source review, and independent external mathematical review remain outstanding. Physical-object testing is not a publication gate.
