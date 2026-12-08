# SABNAM theorem branch — execution roadmap

**Branch:** `Publication/Novel-Theorem/v0.1.2`  
**Status:** active research; not publication-ready

## Phase 0 — Documentation and source control

- Rebuild all active documentation and README files on this branch.
- Preserve all provenance snapshots unchanged.
- Inventory every tracked source file and every mathematical-document occurrence.
- Audit all three source branches by exact commit, tree, path, blob and claim status.
- Record every discrepancy and its disposition.

**Exit gate:** complete active-document inventory, source comparison, and internally consistent navigation.

## Phase 1 — Conventions and geometry

- Freeze spatial/body frames, twist signs, cross-product convention, pose derivative, quaternion ordering and SU(2) lift convention.
- Derive support minima directly from the generating circles.
- Prove convex-hull exposed-face classification, including vanishing projected radii and all tie arcs.
- Derive segment endpoints, direction, length and tie-set regularity.

**Exit gate:** exact derivations cover all domains and degenerate cases; source and code mappings are complete.

## Phase 2 — Kinematics and switching

- Derive point and segment no-slip equations from rigid-body velocity.
- Prove frame covariance.
- Derive the discriminator derivative and segment-stratum tangency.
- Distinguish transversal piecewise-(C^1) switches, grazing switches, and globally (C^1) junctions.
- Prove local and global continuation conditions separately.

**Exit gate:** all junction conventions are explicit; no mode label is carried through a tie independently of geometry.

## Phase 3 — Model-specific mechanics and solvers

- Audit thin-lamina and homogeneous-solid mass models independently.
- Re-derive reduced inertia, potential, Euler–Lagrange equations and endpoint charts.
- Audit supplied-wrench Newton–Euler calculations.
- Prove only the stated regularized finite-site ODE properties.
- Audit the finite frictionless impact LCP and its degeneracies.

**Exit gate:** derivations, assumptions, independent numerical oracles and adversarial tests are traceable.

## Phase 4 — Algebra, topology and holonomy

- Verify Pauli multiplication and SU(2)/SO(3) conventions.
- Re-derive transport, inverse, determinant/unitarity and adjoint action.
- Define the winding map before using degree.
- Re-derive the point-contact translational one-form and curvature.
- Re-derive segment-orbit period, orientation lift and translation holonomy.

**Exit gate:** exact statements, domains, branch choices and numerical cross-checks agree.

## Phase 5 — Existing theorem re-proof

Independently re-prove the specific winding-1/winding-3 pairwise homotopy, including relative transversality, piecewise path regularity, translation continuity and endpoint correction.

**Exit gate:** complete proof under the exact original admissibility convention, or a documented correction/counterexample.

## Phase 6 — Hybrid classification

Define the path space and equivalence relation for:
- point-only paths;
- isolated point-mode switches;
- grazing transitions;
- positive-duration segment-flow arcs;
- repeated and reversed segment circuits;
- each permitted junction regularity class.

Prove invariance and completeness or construct counterexamples.

**Exit gate:** a precise theorem with proof and adversarial review, or a rigorously stated obstruction.

## Phase 7 — Novelty and publication

- Search primary literature for the exact mathematical statement and hypotheses.
- Separate known results, reformulations, special cases and genuinely stronger claims.
- Obtain independent specialist review.
- Prepare a manuscript and reproducibility package only for results that pass all prior gates.

No phase is marked complete merely because a document or test exists.
