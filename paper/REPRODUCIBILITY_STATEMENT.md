# Reproducibility Statement

The v0.1.0 candidate implementation snapshot assessed for this manuscript is SABNAM commit `772da711cb531d07f88962d794380bfb4497400b` on branch `Alpha`. The GitHub Actions run is [47605682878](https://github.com/AssayFlux/Sabnam/actions/runs/47604057636).

The workflow passed on Python 3.10, 3.11, 3.12 and 3.13. On Python 3.12.16 with pytest 9.2.0, 196 tests passed. All 14 configured standalone examples passed in the matrix. The Python 3.12 job ran the deterministic benchmark campaign, generated three SVG figures and a manifest, built the 0.1.0 source distribution and wheel, and passed `twine check` for both distributions. The benchmark and figures are preserved in CI artifact `sabnam-v0.1.0-research-artifacts (artifact ID 15969495972); distributions artifact 15969485947`. Full details are in `../research/TEST_EXECUTION_REPORT.md` and `../research/NUMERICAL_ASSESSMENT_REPORT.md`.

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
