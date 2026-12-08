# Stage 2 — prescribed-control contact model

## Scope

Stage 2 is a kinematic model for prescribed pose/orientation controls subject to the declared oloid support geometry and no-slip constraints. It is not a force-driven rolling dynamics model.

## Data templates

- `specimen_metadata_template.yaml` records a proposed configuration and provenance fields.
- `trajectory_template.csv` records a proposed trajectory schema.

These are templates, not experimental records. No specimen measurements or physical validation are implied.

## Contact modes

Point contact uses the unique active support point on a strict support branch. Segment contact is possible only on the tie stratum and requires the segment-compatible angular velocity throughout any positive-duration interval.

Junction regularity must be declared. A piecewise-(C^1) model permitting velocity corners is not the same as a globally (C^1) model.

## Research boundary

The existing winding-1/winding-3 homotopy result is restricted to isolated transversal point-mode switches under its stated convention. It does not establish a classification including positive-duration segment-flow arcs.
