# Reproducibility Statement — SABNAM v0.1.0

**Author:** Md Safarujjaman  
**ORCID:** 0009-0003-0132-332X  
**Publication branch:** `Publication/Mathmatics-Foundation/v0.1.0`  
**Pre-update source head:** `650e12d57d2a2dea89c19728c731f2d830b1b441`  
**Previously recorded exact-head CI:** run [47614493508](https://github.com/AssayFlux/Sabnam/actions/runs/47614493508).  
**Status:** a fresh exact-head run is required after the present metadata/documentation consistency commit.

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
