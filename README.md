# SABNAM — theorem research branch

**Full name:** Spatial Algebra and Bidirectional Nonlinear Analytical Mechanics  
**Research namespace:** AssayFlux  
**Author:** Md Safarujjaman  
**Repository:** [AssayFlux/Sabnam](https://github.com/AssayFlux/Sabnam)  
**Controlled branch:** `Publication/Novel-Theorem/v0.1.2`

> **Research status:** foundational results are being independently re-audited. The global hybrid contact-path classification theorem is a research target, not an established result. No novelty, physical validation, or cryptographic-security claim is made.

## Purpose

This branch is the single working destination for a rigorous, traceable investigation of the repository's mathematical foundations and the classification of admissible point/segment contact paths. It consolidates the mathematical record, audits every formula occurrence in the frozen source branches, and determines which claims can be proved, corrected, narrowed, or rejected.

## Branch governance

- All new work for this programme is committed only to this branch.
- The source branches `Alpha`, `Publication/Mathmatics-Foundation/v0.1.0`, and `Publication/Cryptographic-Capabilities/v0.1.1` are read-only inputs.
- No additional branches and no pull requests are to be created.
- Historical source snapshots under `provenance/` are immutable evidence. Audit them; do not rewrite them.
- Do not create tags, releases, or DOI records as part of this research programme.

## Research map

| Document | Purpose |
|---|---|
| [Masterplan](MASTERPLAN.md) | Scope, governance and proof standards |
| [North Star](NORTH_STAR.md) | Scientific purpose and claim boundaries |
| [Roadmap](ROADMAP.md) | Ordered work programme and exit gates |
| [Theorem research plan](THEOREM_RESEARCH_PLAN.md) | Main theorem question and proof obligations |
| [Branch provenance](BRANCH_PROVENANCE.md) | Frozen source heads and preservation policy |
| [Three-branch audit](docs/BRANCH_AUDIT_2026-12-08.md) | Current structural and documentary comparison |
| [Mathematical architecture](docs/SABNAM_MATHEMATICAL_ARCHITECTURE.md) | Definitions and model dependency |
| [Research architecture](docs/SABNAM_RESEARCH_ARCHITECTURE.md) | Evidence and verification workflow |
| [Formula ledger](research/theorem/FORMULA_LEDGER.md) | Occurrence-level formula register |
| [Pending work register](research/theorem/PENDING_WORK_REGISTER.md) | Outstanding verification and theorem tasks |
| [Baseline theorem boundary](research/theorem/BASELINE_THEOREM_AND_EXTENSION_TARGET.md) | Existing restricted result and exclusions |
| [Segment-stratum analysis](research/theorem/SEGMENT_STRATUM_FLOW_AND_HYBRID_EXTENSION_ANALYSIS.md) | Segment-mode flow reduction and open hybrid extension |

## Current mathematical position

The frozen source work contains established convex geometry, rigid-body kinematics, standard Lie-group and matrix representations, model-specific mechanics, numerical solvers, and restricted topological results. These are not automatically new mathematics.

A previously documented homotopy connects a particular winding-1 and winding-3 pair under a prescribed-control, piecewise-(C^1) convention that permits isolated transversal point-mode switches with velocity corners. It does not classify all paths and does not insert positive-duration segment-flow intervals.

The segment-contact tie stratum also admits a constrained tangent flow. Its orbit and holonomy must be treated as a separate mode, with exact junction conditions. The central open question is whether the enlarged admissible path space has a complete endpoint-preserving classification, or whether counterexamples prevent one.

## Evidence rules

A derivation, implementation, unit test, benchmark, literature comparison and independent review are different forms of evidence. No one substitutes for another. Each formula must be tied to a frozen source occurrence, definitions, domain, derivation, independent check, implementation mapping and status.

The three diagrams in [research/theorem/figures/](research/theorem/figures/) are explanatory proof maps. They are not experimental evidence.

## Reproduction

The repository's Python package and tests can be explored with the project metadata in `pyproject.toml`. Before reporting a test result, record the exact commit, Python version, command, and output. A test run on a different commit does not certify this branch head.

## Current limitations

- The global hybrid path-space classification is not proved.
- Full formula extraction and independent verification are incomplete.
- External mathematical review and equation-level novelty assessment remain outstanding.
- The reduced mechanics are idealized mathematical models, not specimen validation.
- No cryptographic primitive or post-quantum security result is established.

See [CHANGELOG.md](CHANGELOG.md) for changes on this branch. Historical files under `provenance/` preserve source-branch content and are not active guidance.
