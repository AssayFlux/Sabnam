# SABNAM Repository and Zenodo Readiness Audit — 2026-12-06

## Decision

**Status: publication candidate; not yet ready to press Publish on Zenodo.** The mathematical/computational scope is documented and the repository has a Vancouver manuscript, bibliography, figures, software package, tests and prior CI evidence. This consistency update addresses metadata and documentation drift. The resulting commit must pass fresh exact-head CI and the manuscript still needs a visually inspected typeset PDF before a paper deposit.

## Repository state at audit start

- Repository: https://github.com/AssayFlux/Sabnam
- Default/development branch: `Alpha`
- Publication branch: `Publication/Mathmatics-Foundation/v0.1.0`
- Publication pre-update head: `650e12d57d2a2dea89c19728c731f2d830b1b441`
- Alpha pre-update head: `ca8722c78e74a6018407937049e25eb02db18019`
- These branches had diverged; they are not interchangeable source snapshots.
- No new branch is required or created by this update.

## License consistency

The governing notice is proprietary/source-available **All Rights Reserved**, copyright © 2026 Md Safarujjaman. Public access permits reading and evaluation only. It does not grant a general reproduction, modification, redistribution, publication or commercial-use license. Written permission is required except for non-waivable statutory rights and third-party license terms.

The package metadata must not classify the project as MIT or OSI-approved open source. Zenodo metadata uses `other-closed` with public/open access for reading. Include both `LICENSE` and `RIGHTS_AND_REUSE.md` in the archive. Verify the actual Zenodo form selection before publishing. This notice does not override GitHub platform terms, platform-level forking, or statutory exceptions.

## Zenodo metadata and DOI

Zenodo should mint a new DOI for the exact deposit. The author-supplied identifier `10.5281/zenodo.24885770` was not independently verified against a landing page during this audit; it must not be treated as the DOI of this revised snapshot until its title, creator, version and files are checked. The DOI in a previous citation file was therefore removed from the version metadata pending verification.

## Scientific scope and claims

SABNAM is a mathematical and computational research project. Physical specimen tests, material characterization, traction calibration and laboratory validation are explicitly out of scope and are not publication prerequisites. The manuscript must continue to distinguish established mathematics from model-specific results and open conjectures. No generally novel theorem has passed independent novelty review; no cryptographic primitive, hardness reduction or post-quantum security result is established. SU(2) conjugation is reversible when its propagator is known. The compliant model is a finite-site regularized ODE; the impact map is finite-contact and frictionless.

## Existing evidence

The latest pre-synchronization Alpha head `172fa842eeff76d87cf9112591cb8c85973c987e` passed run [47616764008](https://github.com/AssayFlux/Sabnam/actions/runs/47616764008), all four Python matrix jobs. The publication branch pre-synchronization head `e3baf47667d3e5cc8cfa4fbffc2c9d2865941316` passed run [47616860739](https://github.com/AssayFlux/Sabnam/actions/runs/47616860739), all four Python matrix jobs. The final documentation synchronization commits require new exact-head runs. Historical numerical values remain attributed only to their recorded source commits.

## Zenodo package requirements

### Software record

- Exact source archive from the fresh-CI-verified publication commit.
- `LICENSE`, `RIGHTS_AND_REUSE.md`, `README.md`, `CITATION.cff`, `.zenodo.json`.
- Tests, worked examples, research proof/claim register, numerical results, bibliography audit and reproducibility statement.
- Three source-controlled SVG figures and their generation script/manifest.
- Commit SHA, CI run ID, artifact IDs and SHA-256 checksums.

### Separate paper record

- Typeset PDF generated from `paper/SABNAM_Vancouver_Manuscript.md` and visually checked.
- Vancouver references and all final figures.
- Rights notice and reproducibility statement.
- Clearly labelled not peer reviewed.

The repository did not contain a verified final PDF at audit start. Do not upload a fabricated or renamed Markdown file as a PDF.

## Historical tag safety

The annotated `v0.1.0` tag is historical and points to an earlier snapshot. Do not force-update, delete or recreate it. The revised manuscript and current publication branch are later content. If a new version is to be frozen, choose a new version identifier after exact-head CI and version review; this audit does not move tags.

## Outstanding gates

1. Complete the current documentation/metadata update on both existing branches.
2. Confirm both branch heads and ensure only the two intended branches remain.
3. Run fresh exact-head CI on the publication branch; verify all matrix jobs and Python 3.12 build/Twine/artifact jobs.
4. Inspect generated benchmark/figure artifacts and record exact provenance.
5. Verify Vancouver in-text citations against the numbered reference list and primary-source bibliographic details.
6. Generate a real typeset PDF and inspect equations, symbols, figures, captions, fonts and page breaks.
7. Verify the Zenodo license form, DOI handling, creator/ORCID, version and uploaded checksums.
8. Publish only after the owner reviews the final Zenodo preview.

## Out of scope

Physical-object tests and experiments are not release blockers. Independent mathematical proof review and novelty review are separate external scholarly processes; do not claim they have occurred. Peer review is not provided by Zenodo.
