# SABNAM — Figure Catalog and Provenance Plan

**Status:** three v0.1.0 figures generated from the exact benchmark artifact and committed as SVG; additional research figures remain planned.

| Figure | Content | Source / provenance | Publication status |
|---|---|---|---|
| 1 | Schematic of point-face versus segment-face support modes | `paper/figures/generated/figure_01_support_face_modes.svg`; geometry definitions in `src/sabnam/geometry.py` | Generated explanatory schematic; not a scale drawing |
| 2 | Segment no-slip spatial twist compatibility | `paper/figures/generated/figure_02_segment_twist.svg`; proposition and `src/sabnam/rolling.py` | Generated explanatory schematic |
| 3 | Smooth compliant ODE RK4 step-refinement diagnostic | `paper/figures/generated/figure_03_compliant_refinement.svg`; benchmark JSON and `paper/figures/generate_figures.py` | Generated from exact benchmark data |
| 4 | Pauli-vector/SU(2) conjugation and SO(3) action | `src/sabnam/transport.py` | Planned; label as standard representation action |
| 5 | Thin-lamina versus homogeneous-solid reduced model outputs | `src/sabnam/dynamics.py` | Planned; keep mass models separate |
| 6 | Compliant finite-site contact energy and penetration diagnostics | `src/sabnam/compliant_contact.py` | Planned; label as regularized penalty simulation |
| 7 | Frictionless simultaneous-impact complementarity residual | `src/sabnam/rigid_impact.py` | Planned; label as instantaneous frictionless LCP |

## Figure provenance

- Generator: `paper/figures/generate_figures.py`.
- Benchmark harness: `benchmarks/run_benchmarks.py`.
- Benchmark run: GitHub Actions 47604803950, source commit `1a0c6f761fafc4c3057a4395cc39982d549bb23d`.
- Generated artifact: `sabnam-v0.1.0-research-artifacts`; the SVGs and manifest are also committed under `paper/figures/generated/`.
- The first two figures are explanatory schematics. The third is generated from the numerical refinement data. None represents physical measurements.

## Publication requirements

- Preserve plotting/generation source and raw benchmark JSON.
- Record source commit, Python version, parameters, tolerances and model assumptions.
- Keep captions explicit about scope and limitations.
- Do not imply the Pauli/SU(2) construction is novel.
- Do not use figures to imply a general rigid Coulomb contact solver or cryptographic security.
- Final editorial review of captions, typesetting and legibility remains required.
