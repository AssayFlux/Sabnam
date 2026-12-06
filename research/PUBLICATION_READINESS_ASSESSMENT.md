# SABNAM — Publication Readiness Assessment

**Assessment date:** 2026-12-06  
**Author:** Md Safarujjaman  
**ORCID:** 0009-0003-0132-332X  
**Development branch:** `Alpha`  
**Canonical publication branch:** `Publication/Mathmatics-Foundation/v0.1.0`  
**Requested release tag:** `v0.1.0`  
**License:** All Rights Reserved

## Decision

The publication branch is a complete **software-archive candidate**, subject to a fresh exact-head CI run after the current synchronization/documentation commit and successful verification of the tag target. A separate paper deposit is not ready until a real typeset PDF is generated and visually inspected. The manuscript remains not peer reviewed.

## Branch recovery and repository organization

The intended maintained branches are exactly:

- `Alpha` — ongoing mathematical/computational development.
- `Publication/Mathmatics-Foundation/v0.1.0` — canonical v0.1.0 source, manuscript, bibliography and release documentation.

Deleted branch work was traced through PR records and commit trees:

- PR #2 merged `research/geometry-contact-engine` into Alpha. Its algebra, oloid geometry, transport, rolling-kinematics and tests are in the current codebase.
- PR #1 (`research/security-foundations`) was not merged as a PR, but its security-foundations work was continued and implemented through PR #2. Its research/security-foundations and mathematical-foundation documents were preserved in the project history; the relevant security-boundary assessment is now present on both maintained branches.
- PR #4 merged the conflict-free release-candidate documentation into the publication branch.
- PR #5 merged the Vancouver manuscript, numbered references, dedication/authorship note, scope policy and upload guide into the publication branch.
- PR #6 merged the canonical research-scope/evidence policy into Alpha.
- The deleted publication revision's cryptographic-potential assessment and proof/claim register were checked against the current publication branch; the current copies were already identical. These are also being copied into Alpha as shared research records.

No new branch is created. The two branches intentionally remain distinct: Alpha is development; the publication branch is the release snapshot.

## License consistency

Copyright © 2026 Md Safarujjaman. All rights reserved. The project is proprietary/source-available, not MIT or OSI-approved open source. Public visibility is for reading and evaluation only. Reuse requires prior written permission, subject to statutory exceptions and separate third-party licenses. Both branches contain the same `LICENSE`, `RIGHTS_AND_REUSE.md`, proprietary package classifier and Zenodo closed/other metadata. For Zenodo, use the custom license option titled **SABNAM — All Rights Reserved** and verify the final Rights field in the preview.

## Technical and mathematical boundaries

The repository contains the oloid support geometry, point/segment no-slip kinematics, separate reduced mechanics models, supplied-wrench Newton–Euler evaluation, regularized finite-site compliant-contact ODE, finite-contact frictionless impact LCP, Pauli-basis matrix algebra, standard SU(2)/SO(3) transport, winding/degree diagnostics, tests, examples and numerical benchmark infrastructure.

The current SU(2) conjugation is explicitly reversible when its propagator is known. No generally novel theorem has passed independent novelty review. No cryptographic primitive, hardness reduction, independent cryptanalysis or post-quantum security result is established. Physical specimen testing, laboratory experiments, material characterization, traction calibration and physical validation are explicitly out of scope and are not publication blockers.

## CI evidence and release provenance

The previous publication head `a211f23756d4494c8668d0750d0c67fe4b3314c7` passed exact-head GitHub Actions run [47615898725](https://github.com/AssayFlux/Sabnam/actions/runs/47615898725), with all four Python matrix jobs (3.10–3.13) succeeding. The Python 3.12 job includes the benchmark, figure-generation, distribution-build and Twine-validation steps. Alpha head `37f8247278d6f88ce107ab48126c6a81202cc2cc` passed run [47615950163](https://github.com/AssayFlux/Sabnam/actions/runs/47615950163), all four Python matrix jobs. The latest synchronization commit is a new source snapshot and must receive its own CI run before release tagging.

The currently existing annotated `v0.1.0` tag peels to the older commit `59a2e07c6b22a02a5d55f60936d33aa5e56b5143`. The user has explicitly directed that `v0.1.0` point to the canonical publication branch. Retarget the existing annotated tag to the final publication commit only after exact-head CI succeeds, then verify with `git ls-remote --tags origin 'v0.1.0*'` and `git rev-parse v0.1.0^{}`.

## Zenodo readiness

### Software archive

Ready after the synchronization commit passes exact-head CI and the tag is verified. Upload the exact publication commit source archive with `LICENSE`, `RIGHTS_AND_REUSE.md`, `README.md`, `CITATION.cff`, `.zenodo.json`, tests/examples, research proof and numerical documents, Vancouver references, figures and reproducibility statement. Record commit SHA, CI run ID and artifact checksums. Let Zenodo mint the new DOI. The author-supplied `10.5281/zenodo.24885770` has not been verified against a matching landing page and is not asserted as the DOI for this deposit.

### Separate paper deposit

Not ready yet. The repository has the editable Vancouver manuscript and SVG figures, but no verified final typeset PDF. Generate and visually inspect the PDF, confirm equations, symbols, figure placement, captions, fonts, page breaks and Vancouver citation-number alignment before creating a paper record.

## Remaining gates

1. Complete current README/document synchronization commits on both maintained branches.
2. Run fresh exact-head CI on the publication branch.
3. Run fresh exact-head CI on Alpha after its synchronization commit.
4. Retarget `v0.1.0` to the exact publication commit and verify the peeled tag target.
5. Generate and inspect the paper PDF if depositing a separate article.
6. Confirm Zenodo custom license, creator/ORCID, metadata, files and preview before publishing.

External proof/novelty review remains a separate scholarly process. Zenodo archiving does not confer peer review.
