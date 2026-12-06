# Reproducibility Statement

The v0.1.0 candidate implementation snapshot assessed for this manuscript is SABNAM commit `2d5aa8e9aeff97b7029b3c1ad28696c41fa9db23` on branch `Alpha`. The GitHub Actions run is [47605894403](https://github.com/AssayFlux/Sabnam/actions/runs/47604057636).

The workflow passed on Python 3.10, 3.11, 3.12 and 3.13. On Python 3.12.16 with pytest 9.2.0, 196 tests passed. All 14 configured standalone examples passed in the matrix. The Python 3.12 job ran the deterministic benchmark campaign, generated three SVG figures and a manifest, built the 0.1.0 source distribution and wheel, and passed `twine check` for both distributions. The benchmark and figures are preserved in CI artifact `sabnam-v0.1.0-research-artifacts (artifact ID 15969017279); distributions artifact 15968918133`. Full details are in `../research/TEST_EXECUTION_REPORT.md` and `../research/NUMERICAL_ASSESSMENT_REPORT.md`.

Reproduction from a clean checkout:

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -e ".[dev]" build twine
python -m pytest
python scripts/reproduce_examples.py
python benchmarks/run_benchmarks.py --output benchmark-results/results.json
python paper/figures/generate_figures.py --benchmark-json benchmark-results/results.json --output-dir benchmark-results/figures
python -m build
python -m twine check dist/*
```

The exact commit above is the tested implementation snapshot. Subsequent documentation commits are not covered by that run; the final publication snapshot must have its own successful exact-commit CI result. The historical Git tag `v0.1.0` points to an earlier snapshot, so the current candidate has not been tagged or published. Benchmark parameter values, random seeds and metrics must be retained with any future generated dataset.

All trajectories are numerical simulations. Physical specimen validation is explicitly out of scope. Passing tests does not imply independent proof review, novelty, general solver stability or cryptographic security.


## v0.1.0 Mathematics Foundation publication update — 2026-12-06

The publication snapshot is maintained on `Publication/Mathmatics-Foundation/v0.1.0`; ongoing development remains on `Alpha`. The historical annotated `v0.1.0` tag targets commit `8795a5b1773968602f841c20062b2003764667de`, preserved on `Archive/pre-foundation-v0.1.0`. The new tag must be created on the final frozen publication commit after exact-head CI; the current connected GitHub tools cannot retarget annotated tags. The branch's full CI run 47608136308 passed on Python 3.10–3.13; Python 3.12 recorded 196 passing tests, all 14 examples, benchmark and figure generation, distribution build and Twine validation. See `research/TEST_EXECUTION_REPORT.md` for exact provenance.

v0.1.0 is the Mathematics Foundation, not a cryptographic product. The work is independent in authorship and development, while its mathematical ingredients are classified honestly as established theory, model-specific derivations, numerical evidence or open questions. No generally novel theorem, independent peer-review approval, hardness proof or post-quantum security claim is asserted. External proof and novelty review remain requested future gates; Zenodo is archival DOI infrastructure, not peer review.
