# Cryptographic research visual assets

This directory contains the primary README visuals for the cryptographic research branch.

| File | Purpose | Interpretation |
|---|---|---|
| `01_research_architecture.svg` | Maps geometry/mechanics, SU(2) transport, finite endpoint encoding, cryptanalysis, security gates and independent review | Research architecture, not a deployed cryptosystem |
| `02_rolling_holonomy_path_dependence.svg` | Illustrates two paths with common endpoints and the local curvature result | Geometric path dependence under the stated smooth point-contact chart; not computational hardness |
| `03_finite_endpoint_collision_census.svg` | Visualizes the finite mixed-axis endpoint census | Small-instance observations only: 6/6, 22/36 and 46/216 distinct endpoints at lengths 1–3 |
| `cryptographic_research_loop.gif` | Twelve-frame loop showing a marker moving around a transport circuit | Conceptual motion graphic, not a cryptographic protocol or evidence of security |

## Reproducibility and claim discipline

The SVGs are authored vector sources and are embedded directly in the branch README using relative image paths. The GIF is a palette-based 320 × 180, 12-frame loop at 12.5 frames per second.

Do not interpret the animation as a physical rolling simulation. Do not interpret curvature, holonomy, path dependence, endpoint collisions, or the diagrams as evidence of one-wayness, average-case hardness, a security reduction, or post-quantum resistance.

The finite census corresponds to the six-control mixed-axis alphabet and fixed-point setting `t=1/5000`, for word lengths one through three. It is a bounded experiment, not an asymptotic attack and not a universal impossibility result.

Historical geometry and mechanics figures remain in `paper/figures/generated/` and `docs/figures/oloid/`; they are intentionally retained rather than deleted.