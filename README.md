# SABNAM — Cryptographic Capabilities Research

**Branch:** `Publication/Cryptographic-Capabilities/v0.1.1` · **Status:** foundation preserved; **NO-GO** for a cryptographic primitive or post-quantum claim · **Updated:** 2026-12-07

SABNAM (Spatial Algebra and Bidirectional Nonlinear Analytical Mechanics) is a mathematical and computational research framework for oloid geometry, rigid-body contact, nonlinear mechanics, matrix transport and mechanics-derived path research. This branch preserves the original formula and records its evidence and limits. It is not a cryptosystem.

## 1. Current status

| Area | Result | Boundary |
|---|---|---|
| Oloid geometry and contact | Derivations and implementations retained | Declared geometric model |
| Local rolling connection | Independently re-derived for the stated chart | External specialist review open |
| Prescribed-control point/segment model | Documented and regression-tested | Kinematic, not force-driven Coulomb dynamics |
| Segment tie-stratum orbit | Exact period and translational holonomy derived | Positive mechanics result, not security |
| Spinor topology | Continuous SU(2) lift and central sign characterized | Standard, public and computable |
| Hybrid homotopy | Specified winding-1 and winding-3 strict point-mode loops proved pairwise homotopic with complete SE(3) endpoint fixed | Piecewise-C1 isolated-transversal-switch convention; no positive-duration segment intervals |
| Existing finite candidate | Equivalent-preimage attacks succeed on documented tested families | Bounded internal NO-GO |
| Cryptographic primitive / PQ security | Not established | No one-wayness, reduction, scalable hardness assumption or PQ claim |

The hybrid homotopy theorem is a positive kinematic/topological result. It does not reverse the finite candidate's cryptographic NO-GO or unlock Stage 2.

## 2. Read first

1. [Foundation status and document control](research/FOUNDATION_STATUS_AND_DOCUMENT_CONTROL.md) — controlling summary and exact theorem scope.
2. [Security gate status](research/SECURITY_GATE_STATUS.md) — current cryptographic decision.
3. [Three-stage remaining plan](research/THREE_STAGE_REMAINING_PLAN.md) — sole active forward plan.
4. [Full-hybrid constrained homotopy proof](research/FULL_HYBRID_CONSTRAINED_HOMOTOPY_CLASSIFICATION.md) — pairwise theorem and limitations.
5. [Stage 2 global contact/path model](research/STAGE_2_GLOBAL_CONTACT_PATH_MODEL.md) — admissible prescribed-control path category.
6. [Complete mathematical reference](research/SABNAM_COMPLETE_MATHEMATICAL_REFERENCE.md) — definitions and conventions.
7. [Stage 1 opportunity audit](research/STAGE_1_MATHEMATICAL_OPPORTUNITY_AUDIT.md) — why no cryptographic candidate is promoted.
8. [Stage 5 adversarial cryptanalysis](research/STAGE_5_ADVERSARIAL_CRYPTANALYSIS.md) — attack evidence and untested boundaries.
9. [Documentation map](research/CRYPTOGRAPHIC_DOCUMENTATION_MAP.md).
10. [Branch guide](docs/CRYPTOGRAPHIC_CAPABILITIES_BRANCH_GUIDE.md).

## 3. Mathematical foundation

For pose (T=(R,p)in SE(3)), spatial angular velocity (omega_s=(dot R R^T)^ee), and fixed body contact point (b), ideal point no-slip is
[
dot p=-omega_s	imes Rb.
]
This is a prescribed-path kinematic constraint, not a force law.

The local connection is scoped to its documented smooth chart, support branch and sign conventions. See [independent verification](research/INDEPENDENT_ROLLING_CONNECTION_VERIFICATION_2026-12-07.md).

The hybrid theorem establishes only this pair: the specified strict point-mode loops of fibre winding 1 and 3 share a complete SE(3) endpoint and are homotopic while preserving it throughout. Intermediate paths use isolated transversal point-to-point tie crossings; pose is continuous and one-sided translational derivatives may have corners. Exact translation closure uses strict point-mode rectangle holonomies. No positive-duration segment-flow interval is used.

It does **not** classify arbitrary hybrid paths or paths containing positive-duration segment intervals. Globally C1 twist continuity and force-driven dynamics are outside its scope. See the proof and [foundation status](research/FOUNDATION_STATUS_AND_DOCUMENT_CONTROL.md).

## 4. Cryptographic decision

Known-propagator SU(2) conjugation (Xmapsto UXU^dagger) is reversible. Curvature, geometric path dependence, winding, a spinor sign, noncommutativity, numerical cost and large state spaces do not establish computational hardness. The existing finite endpoint candidate has documented equivalent-preimage attacks on tested families. This is a bounded internal NO-GO, not a universal impossibility theorem for all future SABNAM-derived constructions.

| Stage | Status |
|---|---|
| 1 — Mathematical Opportunity and Independent Review | **Complete — internal NO-GO**; external review open |
| 2 — Cryptographic Feasibility and Go/No-Go | **Blocked**; no justified candidate |
| 3 — Final Research Validation and Publication | **On hold**; no deposit authorized |

No encryption, KEM, signature, secure hash, one-way function, formal reduction or post-quantum capability is established.

## 5. Repository layout

- `research/`: derivations, proof audits, security assessments and reproducibility records
- `src/sabnam/`: mathematical/computational implementation
- `tests/`: regression and numerical checks (not proofs)
- `benchmarks/`, `examples/`, `scripts/`: experiments and reproduction
- `docs/`: branch guide, release checklists and retained vector figures
- `paper/`: manuscript workspace
- `provenance/`: immutable source snapshots and reconciliation

## 6. Reproduction

```bash
python -m pip install -e ".[dev]"
python -m pytest
python scripts/reproduce_examples.py
python -m build
python -m twine check dist/*
```

Bind every reported result to its exact commit/environment. CI success is software evidence, not proof, security, novelty or external review.

## 7. Controls

Preserve the original formula and assumptions. Do not invent replacement equations, arbitrary couplings, hidden keys or unsupported parameters. Preserve negative evidence and distinguish demonstrated from unimplemented attacks. Consolidate navigation, not unique mathematics, tests, attack reports or provenance. Work only on this branch: no PR, merge, new branch, or edits to Alpha / Mathematics Foundation. No Zenodo deposit or primitive release is authorized.

**Author:** Md Safarujjaman · [ORCID 0009-0003-0132-332X](https://orcid.org/0009-0003-0132-332X) · [Rights and reuse](RIGHTS_AND_REUSE.md)
