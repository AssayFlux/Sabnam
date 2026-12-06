# Reproducibility Statement — SABNAM v0.1.0

**Author:** Md Safarujjaman  
**ORCID:** 0009-0003-0132-332X  
**Publication branch:** `Publication/Mathmatics-Foundation/v0.1.0`  
**Prior verified publication head:** `a211f23756d4494c8668d0750d0c67fe4b3314c7`  
**Prior exact-head CI:** run [47615898725](https://github.com/AssayFlux/Sabnam/actions/runs/47615898725), all four Python matrix jobs passed.  
**Status:** branch synchronization and README corrections are being committed; run exact-head CI again on the resulting final commit before retagging or depositing.

## Reproduction commands

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -e ".[dev]" build twine
python -m pytest -q
python scripts/reproduce_examples.py
python benchmarks/run_benchmarks.py --output benchmark-results/results.json
python paper/figures/generate_figures.py --benchmark-json benchmark-results/results.json --output-dir benchmark-results/figures
python -m build
python -m twine check dist/*
```

The GitHub Actions workflow tests Python 3.10–3.13. The benchmark, figure generation, package build and Twine validation are run in the Python 3.12 matrix job. Record the new workflow run ID and exact head SHA before claiming the updated snapshot is verified.

## Evidence interpretation

Tests establish selected software behaviours on the tested commit; they do not prove general mathematical novelty, independent theorem review, physical validity, universal solver stability, cryptographic hardness or post-quantum security. The reported trajectories are numerical simulations, not physical measurements. Physical specimen testing, characterization, material measurement and traction calibration are explicitly outside the declared research scope and are not release prerequisites.

## Model limitations

- SU(2) conjugation is a standard reversible unitary action; if the propagator is known, the inverse is explicit.
- The proposed path-sensitive connection is not uniquely determined by the current physical assumptions.
- The compliant contact implementation is a finite-site regularized ODE, not exact set-valued rigid Coulomb contact.
- The impact solver is a finite-contact frictionless Newton-restitution model, not a general frictional hybrid solver.
- Newton–Euler evaluation uses supplied external wrenches and does not infer contact reactions.

## Snapshot and artifact integrity

Every deposited archive, figure set, benchmark artifact and manuscript must be tied to one exact commit. Do not combine artifacts from earlier runs without an explicit provenance table. Store the commit SHA, workflow run ID, artifact names and SHA-256 checksums in the Zenodo description or accompanying manifest. The old annotated `v0.1.0` tag is an obsolete snapshot and will be deleted by the owner. After exact-head CI succeeds, the owner will create a fresh `v0.1.0` tag on the exact publication-branch commit; do not tag Alpha.


## Current branch synchronization and tag target

Deleted-branch content has been reviewed through the closed pull requests and relevant commit trees. The geometry/contact implementation is present on Alpha from merged PR #2; the publication manuscript and Vancouver support documents are present on the canonical publication branch from merged PR #5; the security assessment and proof/claim register were recovered from the deleted publication revision and are also copied to Alpha for ongoing development. The `v0.1.0` tag is to be retargeted to the final publication-branch commit after exact-head CI. Do not cite the old peeled target as this synchronized snapshot.


## Frozen v0.1.0 tag and post-tag remediation boundary — 2026-12-06

The annotated `v0.1.0` tag resolves to commit `f734591ff0de3c76d14bc4722942fd8c4d241d22`. Its tag object is `3daa3c352d8fa70891b12eaf506ded67a108e496`; the tag is unsigned. Dedicated tag-validation workflow [47623433860](https://github.com/AssayFlux/Sabnam/actions/runs/47623433860) passed the version check, test suite, source/wheel build and Twine validation for that exact commit. This does not cover later manuscript corrections or produce the paper PDF/DOCX.

A separate remediation branch, `Publication/Mathmatics-Foundation/v0.1.1`, is based on that frozen tag. It corrects semantic Vancouver citation numbering and adds the agreed dedication passage. It is not yet tagged or independently CI-verified. Do not describe it as a released v0.1.1 until its metadata is version-bumped, exact-head CI passes, and the publication artifact set is generated and inspected.

The tag object currently records tagger email `YOUR_GITHUB_EMAIL` and GitHub reports it as unsigned. The commit author identity on the target commit is `Md Safarujjaman <assayflux@gmail.com>`. This metadata issue does not alter the peeled commit target or invalidate the passing workflow; future tags should use the intended configured Git identity and, if available, a verified signing key.
