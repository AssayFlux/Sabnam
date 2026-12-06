# SABNAM Repository Synchronization and Release Audit — 2026-12-06

## Current target state

- Repository: https://github.com/AssayFlux/Sabnam
- Maintained development branch: `Alpha`
- Maintained publication branch: `Publication/Mathmatics-Foundation/v0.1.0`
- Required release tag: `v0.1.0`, pointing to the final publication-branch commit after exact-head CI.
- No new branch is created; all deleted revision branches remain deleted.
- Governing license: Copyright © 2026 Md Safarujjaman. All rights reserved.

## Recovered work

| Deleted branch / PR | Relevant work | Current disposition |
|---|---|---|
| `research/geometry-contact-engine`, PR #2 | Pauli algebra, SU(2) transport, oloid support geometry, rolling/no-slip kinematics, tests | Merged into Alpha; code and tests are present on both current branches. |
| `research/security-foundations`, PR #1 | Security research boundaries and mathematical foundation notes | PR #1 itself was not merged; follow-on implementation landed through PR #2. Relevant security assessment and proof/claim records are preserved in publication and copied to Alpha. |
| `Publication/Mathmatics-Foundation/v0.1.0-Revision`, PR #3 | Expanded mathematical manuscript, cryptographic-potential assessment, proof register, evidence updates | The assessment and proof register were checked and already match current publication branch; required shared research records are being copied to Alpha. |
| `Publication/Mathmatics-Foundation/v0.1.0-Release-Candidate`, PR #4 | Conflict-free publication revision and research/security documentation | PR #4 was merged into the publication lineage; its relevant content is retained. |
| `Publication/Mathmatics-Foundation/v0.1.0-Vancouver-Revision`, PR #5 | Vancouver manuscript, numbered bibliography, dedication, upload instructions and scope policy | Merged into canonical publication branch. |
| `Alpha-Research-Scope-Policy`, PR #6 | Research-scope and evidence policy | Merged into Alpha. |

The recovered publication tree already includes the relevant historical research dossiers and the full source/tests. No missing core code from PR #2 was found in the current Alpha/publication trees. The two maintained branches are intentionally not identical: Alpha is development; Publication is the release/documentation snapshot.

## Rights and metadata

Both branches use the same All Rights Reserved `LICENSE` and `RIGHTS_AND_REUSE.md`; `pyproject.toml` identifies a proprietary/other license, not MIT. `CITATION.cff` uses `LicenseRef-All-Rights-Reserved`; `.zenodo.json` uses `other-closed` while allowing public reading. Zenodo's upload UI must be set to the custom title **SABNAM — All Rights Reserved** and checked in the final preview. This is a copyright notice, not an OSI open-source license. Platform terms and statutory exceptions remain applicable.

The author-supplied DOI `10.5281/zenodo.24885770` was not independently verified against the corresponding record. It has been removed from release-facing manuscript/README metadata pending verification. Zenodo should mint the DOI for the new exact deposit.

## Existing branch heads and CI before this synchronization commit

- Alpha: `37f8247278d6f88ce107ab48126c6a81202cc2cc`; run [47615950163](https://github.com/AssayFlux/Sabnam/actions/runs/47615950163), all four Python jobs passed.
- Publication: `a211f23756d4494c8668d0750d0c67fe4b3314c7`; run [47615898725](https://github.com/AssayFlux/Sabnam/actions/runs/47615898725), all four Python jobs passed.

Those CI runs verify those exact commits only. New synchronization commits require new exact-head CI. Python 3.12 is the workflow job that runs benchmarks, figure generation, package build and Twine validation.

## Tag operation required

The current annotated `v0.1.0` tag object `fb743b530c7a79f7bb326a8df553d70303ba7a6d` peels to old commit `59a2e07c6b22a02a5d55f60936d33aa5e56b5143`. The user requires `v0.1.0` to point to the canonical publication branch. After final publication CI passes, retarget the annotated tag to the final publication commit and force-push that tag deliberately. Verify that the remote peeled tag SHA equals the publication branch head. Do not move it before the final commit is fixed and tested.

## Zenodo status

Software record: candidate after fresh exact-head CI and verified tag retarget. Paper record: not ready until a real typeset PDF is generated and visually inspected. Keep the software and article deposits separate if both are deposited. Do not upload a Markdown file renamed as PDF.

## Scientific scope

This is mathematical/computational research. Physical object tests, specimen measurements, material/friction characterization, traction calibration and laboratory validation are explicitly out of scope. No generally novel theorem has passed independent novelty review. Current SU(2) conjugation is reversible when its propagator is known; no cryptographic primitive, hardness reduction or post-quantum security claim is established.
