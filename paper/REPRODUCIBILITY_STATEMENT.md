# Reproducibility Statement

The software snapshot assessed for this manuscript is SABNAM commit `602493a990fefe96f3d88361da48e6f7a4410df3` on branch `Alpha`. The exact-head GitHub Actions run is [47602178922](https://github.com/AssayFlux/Sabnam/actions/runs/47602178922).

The workflow passed on Python 3.10, 3.11, 3.12 and 3.13. On Python 3.12.16 with pytest 9.2.0, 195 tests passed. All 14 configured standalone examples passed in the matrix. On Python 3.12 the source distribution and wheel were built, and both passed `twine check`. Full details are in `../research/TEST_EXECUTION_REPORT.md`.

Reproduction from a clean checkout:

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -e ".[dev]" build twine
python -m pytest
python scripts/reproduce_examples.py
python -m build
python -m twine check dist/*
```

The exact commit above is the tested software snapshot. Subsequent documentation commits are not covered by that run; the final publication snapshot must have its own successful exact-commit CI result. Benchmark parameter values, random seeds and metrics must be retained with any future generated dataset.

All trajectories are numerical simulations. Physical specimen validation is explicitly out of scope. Passing tests does not imply independent proof review, novelty, general solver stability or cryptographic security.
