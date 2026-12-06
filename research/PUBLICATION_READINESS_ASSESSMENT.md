# SABNAM — Publication Readiness Assessment

**Assessment date:** 2026-12-06  
**Author:** Md Safarujjaman  
**ORCID:** 0009-0003-0132-332X  
**Development branch:** `Alpha`  
**Canonical publication branch:** `Publication/Mathmatics-Foundation/v0.1.0`  
**Release version:** 0.1.0 Mathematics Foundation  
**Governing rights:** Copyright © 2026 Md Safarujjaman. All rights reserved.

## Decision

The publication branch is the canonical software-archive source. The latest pre-synchronization publication head `e3baf47667d3e5cc8cfa4fbffc2c9d2865941316` passed exact-head GitHub Actions run [47616860739](https://github.com/AssayFlux/Sabnam/actions/runs/47616860739), all four Python matrix jobs. The final documentation synchronization commit must pass its own exact-head CI before the source archive is frozen. The software record can be deposited once the final source archive, checksums, metadata and Zenodo rights preview are verified. A separate paper record is not ready until a real typeset PDF is generated and visually inspected. The manuscript is not peer reviewed.

## Branch recovery and responsibilities

Exactly two branches are maintained:

- `Alpha` — ongoing development, code, tests, examples, benchmarks and shared research dossiers.
- `Publication/Mathmatics-Foundation/v0.1.0` — canonical software release, Vancouver manuscript, numbered bibliography, dedication/authorship note, upload guide and publication evidence.

Deleted-branch recovery was checked against PR history: PR #2 merged geometry/contact implementation; PR #3 and #4 recovered the expanded mathematical manuscript and security boundaries; PR #5 merged Vancouver manuscript and publication documents; PR #6 merged the research-scope/evidence policy into Alpha. The cryptographic-potential assessment and proof/claim register are retained as shared research records on both maintained branches. Publication-only manuscript and upload documents remain publication-specific. No third branch is required or created.

## License and metadata

All first-party SABNAM material is governed by the proprietary/source-available **All Rights Reserved** notice, copyright © 2026 Md Safarujjaman. Public repository visibility permits reading and evaluation only; it does not grant a general reuse license. Applicable statutory exceptions, non-waivable rights and third-party licenses remain in force. The root `LICENSE` and `RIGHTS_AND_REUSE.md` are authoritative. Package metadata remains proprietary/other, not MIT or OSI-approved open source. Zenodo may provide open access for reading, but the Rights field must use the custom **SABNAM — All Rights Reserved** text and be checked in the final preview.

No unverified DOI is assigned to this release. Zenodo must mint a DOI for the exact uploaded snapshot.

## Mathematical and computational scope

The repository contains oloid support geometry, point/segment no-slip kinematics, separate reduced mechanics models, supplied-wrench Newton–Euler evaluation, a regularized finite-site compliant-contact ODE, a finite-contact frictionless impact LCP, Pauli-basis matrix algebra, standard SU(2)/SO(3) transport and restricted winding/degree diagnostics.

The current SU(2) conjugation is efficiently reversible when its propagator is known. No generally novel theorem has passed independent novelty review. No cryptographic primitive, hardness reduction, independent cryptanalysis or post-quantum security result is established. The compliant and impact models have finite-site/finite-contact and regularization limitations stated in the manuscript.

Physical specimen testing, laboratory experiments, material characterization, traction calibration and experimental validation are explicitly out of scope and are not publication blockers.

## Release procedure

1. Finish the final documentation synchronization and require exact-head CI on the publication branch.
2. The owner deletes all existing tags locally and remotely.
3. The owner creates a fresh `v0.1.0` tag on the exact publication-branch commit only. Do not tag Alpha.
4. Prepare the source archive from that exact SHA; record commit, CI run, artifact provenance and SHA-256 checksum.
5. Upload the software record to Zenodo with `LICENSE`, `RIGHTS_AND_REUSE.md`, `README.md`, `CITATION.cff`, `.zenodo.json`, source, tests, examples, figures and research/reproducibility evidence. Verify the custom Rights field in the preview before publishing.
6. For a separate paper deposit, first generate and visually inspect a real PDF and verify Vancouver citation-number alignment. Do not rename Markdown as PDF.

Zenodo is an archive and DOI service, not peer review. Independent proof and novelty review remain external scholarly processes.
