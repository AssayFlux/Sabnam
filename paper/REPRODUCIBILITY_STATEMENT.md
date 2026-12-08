# Reproducibility statement — theorem research branch

**Branch:** `Publication/Novel-Theorem/v0.1.2`  
**Status:** protocol defined; current exact-head full reproduction not yet certified.

## Environment and commands

Use a clean Python environment compatible with the constraints in `pyproject.toml`. Record the exact Python and dependency versions before running:

```bash
python -m pip install --upgrade pip
python -m pip install -e ".[dev]"
python -m pytest -q
python scripts/reproduce_examples.py
python benchmarks/run_benchmarks.py --output benchmark-results/results.json
```

Run optional manuscript figure generation only with the script and arguments supported by the current tree. Record all output paths and checksums.

## Required run record

Every accepted run must record:
- full Git commit SHA and branch;
- operating system, Python version and dependency lock/state;
- exact command and exit code;
- test counts and skipped/xfail cases;
- random seeds, parameter values, tolerances and solver settings;
- output artifact checksums;
- known limitations and failed cases.

## Evidence interpretation

A test suite checks selected implementation behaviour. It does not establish a mathematical theorem, novelty, physical validity, universal solver stability, or cryptographic hardness. Numerical trajectories are simulations, not measurements. Independent mathematical derivation and external review are separate gates.

No current theorem-branch full test run is certified by this statement.
