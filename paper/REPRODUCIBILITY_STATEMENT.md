# Reproducibility Statement

**Frozen software snapshot:** `v0.1.0`  
**Publication commit:** `59a2e07c6b22a02a5d55f60936d33aa5e56b5143`  
**Freeze workflow:** [47608596769](https://github.com/AssayFlux/Sabnam/actions/runs/47608596769)  
**Revision branch:** `Publication/Mathmatics-Foundation/v0.1.0-Revision`

## Frozen v0.1.0 verification

The publication freeze workflow completed successfully. Its Python 3.10, 3.11, 3.12 and 3.13 jobs all succeeded. The Python 3.12 job executed the tests, 14 worked examples, deterministic numerical benchmark campaign, SVG figure generation, source distribution and wheel build, and Twine validation. The dedicated tag job succeeded after checking that the historical pre-foundation commit remained preserved on `Archive/pre-foundation-v0.1.0`.

The earlier exact-source campaign records 196 passing tests, all 14 examples, Python 3.10–3.13, benchmark/figure generation, distribution build and Twine checks. Exact run/commit provenance is maintained in `../research/TEST_EXECUTION_REPORT.md`. The tag target and the branch head must be verified from Git before archive deposit; do not infer a tag target from a display label.

## Clean reproduction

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

## Revision boundary

The branch `Publication/Mathmatics-Foundation/v0.1.0-Revision` contains post-freeze manuscript and documentation corrections, including the expanded manuscript and cryptographic-potential assessment. These later commits are **not** covered by the v0.1.0 tag or workflow 47608596769. The revision branch has its own CI trigger; its exact-head workflow must pass before that revised snapshot is called verified or frozen.

## Interpretation

A test pass establishes only the tested software behaviours on the exact commit. It does not establish independent theorem review, novelty, physical validation, general solver stability, cryptographic hardness or post-quantum security. All trajectories are numerical simulations. Physical specimen validation remains explicitly out of scope. The current SU(2) conjugation flow is reversible when its propagator is known.
