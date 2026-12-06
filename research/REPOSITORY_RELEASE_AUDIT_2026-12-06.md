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

CI evidence is SHA-specific. For any release, verify the latest successful Actions run against the exact publication commit being tagged. Python 3.12 is the workflow job that runs benchmarks, figure generation, package build and Twine validation.

## Tag operation required

The existing `v0.1.0` tag is an obsolete earlier snapshot. The owner will delete all existing tags locally and remotely after the final branch verification. Once the final publication branch commit passes exact-head CI, the owner will create a fresh `v0.1.0` tag on that exact commit. Do not tag Alpha. Verify the new tag's peeled SHA equals the publication branch head.

## Zenodo status

Software record: candidate after final exact-head CI, fresh owner-created `v0.1.0` tag, source-archive checksum and Zenodo custom Rights preview verification. Paper record: not ready until a real typeset PDF is generated and visually inspected. Keep the software and article deposits separate if both are deposited. Do not upload a Markdown file renamed as PDF.

## Scientific scope

This is mathematical/computational research. Physical object tests, specimen measurements, material/friction characterization, traction calibration and laboratory validation are explicitly out of scope. No generally novel theorem has passed independent novelty review. Current SU(2) conjugation is reversible when its propagator is known; no cryptographic primitive, hardness reduction or post-quantum security claim is established.


## Deep release audit and cross-branch consolidation — 2026-12-06

The repository had three branches at audit start: `Alpha`, canonical `Publication/Mathmatics-Foundation/v0.1.0`, and temporary `Publication/Mathmatics-Foundation/v0.1.1`. The v0.1.1 branch was 18 commits ahead and 2 behind v0.1.0 and contained material updates to the Vancouver manuscript, numbered references, BibTeX, package metadata, Zenodo software metadata and preprint/upload manifests. The publication files were recovered into the canonical v0.1.0 branch; version fields and primary release references were normalized to 0.1.0. The v0.1.1 branch is to be deleted only after local/remote verification of the recovered content.

The Vancouver manuscript contains twelve numbered references. A text-level check found citation numbers 1–12 all used, no out-of-range citation, and no uncited numbered bibliography entry. The standalone Vancouver list was rewritten to match the manuscript order; BibTeX contains the corresponding source records. This check does not replace manual source/DOI verification or editorial review.

The package metadata now declares package name `sabnam`, version 0.1.0, Python >=3.10, proprietary All Rights Reserved metadata and explicit source-distribution contents. Zenodo software and preprint metadata, CFF, README, upload guide and changelog were normalized to v0.1.0. No unverified DOI is asserted; Zenodo must mint the identifier for the actual deposit.

The final typeset PDF is not present as a verified repository artifact. Three SVG figures are present; the remaining planned figures are not release blockers if the article's current diagrams adequately support its claims. Exact-head CI must be rerun after the latest consolidation commit. The pre-audit tag points to the old publication head and must be deleted/recreated by the owner after final CI.

Research boundaries remain: no generally novel theorem has passed independent novelty review; standard SU(2) conjugation is reversible when the propagator is known; no cryptographic primitive, hardness reduction or post-quantum security result is established; the compliant-contact theorem is model-scoped; the impact solver is finite-contact, frictionless and instantaneous. Physical specimen testing and laboratory validation are explicitly out of scope.
