# SABNAM v0.1.0 — Release and Zenodo Archive Checklist

**Author:** Md Safarujjaman  
**Software version:** 0.1.0  
**Prepared:** 2026-12-05  
**Target branch:** `Alpha`

## What this archive represents

This is a versioned archive of the SABNAM 0.1.0 research-software baseline. It contains the package source, tests, mathematical specifications, implementation traceability, and a preliminary software research note.

It does not represent a completed new mathematical theory, a complete physical oloid simulator, or a cryptographic system. The oloid support geometry and prescribed-angular-velocity no-slip kinematics are reference calculations; full force-driven dynamics and the search for an original coupling remain future work.

## Archive metadata

The repository-root `.zenodo.json` is the Zenodo deposition metadata source. `CITATION.cff` is the software citation metadata. Both identify:
- Creator: Md Safarujjaman
- Title: SABNAM: Spatial Algebra and Bidirectional Nonlinear Analytical Mechanics
- Version: 0.1.0
- Publication date: 2026-12-05
- Resource type: software
- License: MIT

No DOI is embedded because Zenodo must assign the concept DOI and version DOI after the first successful archive. Never invent or prefill a DOI. After Zenodo creates the record, add the actual version DOI to `CITATION.cff`, the README citation section and the release record in a follow-up commit on `Alpha`.

## Pre-deposition checks

- [ ] Confirm `Alpha` is the intended default branch and contains the final source.
- [ ] Confirm package version is exactly 0.1.0 in `pyproject.toml` and `src/sabnam/__init__.py`.
- [ ] Confirm `CITATION.cff` and `.zenodo.json` both describe version 0.1.0 and Md Safarujjaman.
- [ ] Run `python -m pip install -e ".[dev]"` and `python -m pytest`.
- [ ] Build and validate both distributions with `python -m build` and `python -m twine check dist/*`.
- [ ] Confirm the GitHub Actions run on the final Alpha commit passes.
- [ ] Inspect the exact source archive and confirm it contains `src/`, `tests/`, research documentation, license and metadata.
- [ ] Confirm no secrets, private data, temporary files or local build outputs are included.
- [ ] Check the MIT license and all third-party citations.

## Zenodo steps requiring the account owner

1. Sign in to Zenodo with the account that should own the archive.
2. Enable GitHub integration in Zenodo account settings and grant access to `AssayFlux/Sabnam`.
3. Create a GitHub Release for tag `v0.1.0` from the final, reviewed `Alpha` commit. Do not silently move an existing tag; if `v0.1.0` already points to an older commit, first inspect the tag and decide whether to preserve it or use a new version.
4. Wait for Zenodo to import the GitHub release. Review the imported metadata against `.zenodo.json`.
5. Confirm the archive is public, the version is 0.1.0, the source snapshot is correct, and the license is MIT.
6. Publish the record. Zenodo should issue a version-specific DOI and a concept DOI.
7. Save both DOI values and the public record URL. Update the citation metadata and README on `Alpha` with the actual version DOI. Do not change the archived source snapshot after publication; any correction should be a new version.

## Citation before and after archival

Before DOI assignment:

> Safarujjaman, M. (2026). *SABNAM: Spatial Algebra and Bidirectional Nonlinear Analytical Mechanics* (Version 0.1.0) [Computer software]. https://github.com/AssayFlux/Sabnam

After archival, cite the Zenodo version DOI, not merely the concept DOI, when referring to this exact release.

## Release gate

A successful archive means the exact software snapshot and its metadata are preserved and citable. It does not certify mathematical novelty, correctness beyond the stated tests, physical completeness, cryptographic hardness, or quantum resistance.


## Alpha theory documentation update

Before creating a new Zenodo snapshot, include and cross-check:
- `research/SABNAM_CONTACT_REDUCED_THEORY.md` — consolidated definitions and proofs;
- `docs/SABNAM_MATHEMATICAL_ARCHITECTURE.md` — model diagrams;
- `research/WORKED_EXAMPLES_AND_PURPOSE.md` — updated runnable examples and explicit synthetic-data warning;
- `examples/segment_contact_twist.py`, `examples/contact_axis_winding.py` and `examples/published_contact_axis.py`;
- `tests/test_contact_topology.py` and updated segment-contact tests.

The winding descriptor is standard circle-map degree applied to the contact axis; do not describe it as a novel invariant. Physical reachability, force-driven dynamics and any cryptographic security claim remain open. Do not deposit the old v0.1.0 tag as if it contains these additions.
