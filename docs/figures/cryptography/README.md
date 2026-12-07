# Cryptographic research visual assets

This directory contains the primary README visuals for the cryptographic research branch.

| File | Purpose | Interpretation |
|---|---|---|
| `01_research_architecture.svg` | Maps geometry/mechanics, SU(2) transport, finite endpoint encoding, cryptanalysis, security gates and independent review | Research architecture, not a deployed cryptosystem |
| `02_rolling_holonomy_path_dependence.svg` | Illustrates two paths with common endpoints and the local curvature result | Geometric path dependence under the stated smooth point-contact chart; not computational hardness |
| `03_finite_endpoint_collision_census.svg` | Visualizes the finite mixed-axis endpoint census | Verified exhaustive observations: 6/6, 22/36, 46/216 and 70/1,296 distinct endpoints at lengths 1–4; length four has maximum multiplicity 56 |

## Reproducibility and claim discipline

The three SVGs are authored vector sources and are embedded directly in the branch README using relative image paths.

Do not interpret curvature, holonomy, path dependence, endpoint collisions, or the diagrams as evidence of one-wayness, average-case hardness, a security reduction, or post-quantum resistance.

The finite census corresponds to the six-control mixed-axis alphabet and fixed-point setting `t=1/5000`, for word lengths one through four. The length-four run enumerated all 1,296 words and found 70 distinct endpoints. It is a bounded experiment, not an asymptotic attack and not a universal impossibility result.

Historical geometry and mechanics figures remain in `paper/figures/generated/` and `docs/figures/oloid/`; they are intentionally retained rather than deleted.