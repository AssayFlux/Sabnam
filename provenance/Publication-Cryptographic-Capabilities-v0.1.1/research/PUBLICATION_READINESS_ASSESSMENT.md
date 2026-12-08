# SABNAM — Development and Publication Readiness Assessment

**Assessment date:** 2026-12-06  
**Author:** Md Safarujjaman  
**ORCID:** 0009-0003-0132-332X  
**Development branch:** `Alpha`  
**Canonical publication branch:** `Publication/Mathmatics-Foundation/v0.1.0`  
**Governing rights:** Copyright © 2026 Md Safarujjaman. All rights reserved.

## Decision

The mathematical/computational implementation and shared research records are maintained on Alpha. Alpha is not the Zenodo release source. The publication branch alone is the v0.1.0 source for software archiving. The Alpha CI run is development verification only. Before release, verify a successful exact-head Actions run against the final publication-branch SHA; do not substitute a passing Alpha run.

## Branch responsibilities and recovered material

- `Alpha`: implementation, tests, examples, benchmarks, development roadmap, shared proof/claim register, cryptographic-potential assessment and research-scope policy.
- `Publication/Mathmatics-Foundation/v0.1.0`: release source, Vancouver manuscript, numbered bibliography, canonical dedication (`DEDICATION.md`) and authorship note, upload guide, reproducibility statement and publication evidence.
- Deleted geometry/contact implementation work was merged through PR #2.
- Security-foundation development from deleted history was continued into the current mathematical and computational work; the security assessment and claim register are retained as shared research documents.
- Publication revisions were merged through PRs #3–#5. PR #6 merged the canonical research-scope policy into Alpha.

The two maintained branches are intentionally distinct. Publication-only files are not copied into Alpha merely to make the branches identical.

## License and metadata

All first-party SABNAM material is governed by the proprietary/source-available All Rights Reserved notice, copyright © 2026 Md Safarujjaman. The project is not MIT-licensed or OSI-approved open source. Public visibility permits reading and evaluation; it does not grant a general reuse license. Statutory exceptions, non-waivable rights and third-party licenses remain applicable. The root `LICENSE` and `RIGHTS_AND_REUSE.md` are authoritative. Package metadata must remain proprietary/other; Zenodo access may be open for reading while its Rights field uses the custom **SABNAM — All Rights Reserved** notice. Verify the actual Zenodo form preview.

No unverified DOI is assigned to this release. Zenodo should mint a DOI for the exact deposited snapshot.

## Scientific boundaries

The repository implements oloid support geometry, point/segment no-slip kinematics, distinct reduced mechanics models, supplied-wrench Newton–Euler evaluation, a regularized finite-site compliant-contact ODE, a finite-contact frictionless impact LCP, Pauli-basis matrix algebra, standard SU(2)/SO(3) transport and restricted winding/degree diagnostics.

The current SU(2) conjugation is reversible when its propagator is known. No generally novel theorem has passed independent novelty review. No cryptographic primitive, hardness reduction, independent cryptanalysis or post-quantum security result is established. Physical specimen testing, laboratory experiments, material characterization, traction calibration and experimental validation are explicitly out of scope and are not publication blockers.

## Release gates

1. The final publication-branch commit must pass its exact-head CI matrix.
2. The owner deletes the pre-audit tag locally/remotely after final branch verification.
3. The owner creates a fresh `v0.1.0` tag on the exact publication-branch commit only; Alpha must not be tagged.
4. The software source archive, metadata, rights notice, checksums and CI provenance are uploaded to Zenodo; the final custom Rights field is checked before publication.
5. A separate paper deposit remains blocked until a real typeset PDF is generated and visually inspected and Vancouver numbering is checked. Do not rename Markdown as PDF.

Zenodo is an archive and DOI service, not peer review. Independent specialist proof and novelty review remain external scholarly processes. Physical-object experiments are not release gates.


## Cross-branch consolidation audit — 2026-12-06

The former `Publication/Mathmatics-Foundation/v0.1.1` branch was found to contain 18 commits and substantive manuscript, bibliography, Zenodo metadata and package metadata changes. Those publication files have been recovered into the canonical v0.1.0 branch and normalized to version 0.1.0. The temporary branch is to be deleted only after verifying the recovered files and final CI. The existing v0.1.0 tag points to the pre-audit snapshot and must be replaced by the owner after final exact-head CI.
