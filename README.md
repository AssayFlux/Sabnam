# SABNAM — Cryptographic Capabilities Research

**Branch:** `Publication/Cryptographic-Capabilities/v0.1.1` · **Status:** mathematical foundation preserved; **NO-GO** for a cryptographic primitive or post-quantum claim · **Updated:** 2026-12-07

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

1. [Foundation status and document control](research/FOUNDATION_STATUS_AND_DOCUMENT_CONTROL.md)
2. [Security gate status](research/SECURITY_GATE_STATUS.md)
3. [Three-stage remaining plan](research/THREE_STAGE_REMAINING_PLAN.md)
4. [Publication manuscript — v0.1.1](paper/SABNAM_v0.1.1_Manuscript.md)
5. [Full-hybrid constrained homotopy proof](research/FULL_HYBRID_CONSTRAINED_HOMOTOPY_CLASSIFICATION.md)
6. [Stage 2 global contact/path model](research/STAGE_2_GLOBAL_CONTACT_PATH_MODEL.md)
7. [Complete mathematical reference](research/SABNAM_COMPLETE_MATHEMATICAL_REFERENCE.md)
8. [Stage 1 opportunity audit](research/STAGE_1_MATHEMATICAL_OPPORTUNITY_AUDIT.md)
9. [Stage 5 adversarial cryptanalysis](research/STAGE_5_ADVERSARIAL_CRYPTANALYSIS.md)
10. [Publication checklist](paper/PUBLICATION_READINESS_CHECKLIST.md)

## 3. Mathematical foundation

For pose T=(R,p) in SE(3), spatial angular velocity omega_s=(Rdot R-transpose) vee, and fixed body contact point b, ideal point no-slip is:

`p_dot = -omega_s cross (R b)`.

This is a prescribed-path kinematic constraint, not a force law.

The local connection is scoped to its documented smooth chart, support branch and sign conventions. The hybrid theorem establishes only that the specified strict point-mode loops with fibre winding 1 and 3 share a complete SE(3) endpoint and are homotopic while preserving it throughout. Intermediate paths use isolated transversal point-to-point tie crossings; pose is continuous and one-sided translational derivatives may have corners. Exact translation closure uses strict point-mode rectangle holonomies. No positive-duration segment-flow interval is used.

It does **not** classify arbitrary hybrid paths or paths containing positive-duration segment intervals. Globally C1 twist continuity and force-driven dynamics are outside its scope.

## 4. Cryptographic decision

Known-propagator SU(2) conjugation (X -> U X U-dagger) is reversible. Curvature, geometric path dependence, winding, a spinor sign, noncommutativity, numerical cost and large state spaces do not establish computational hardness. The existing finite endpoint candidate has documented equivalent-preimage attacks on tested families.

| Stage | Status |
|---|---|
| 1 — Mathematical Opportunity and Independent Review | **Complete — internal NO-GO**; external review open |
| 2 — Cryptographic Feasibility and Go/No-Go | **Blocked**; no justified candidate |
| 3 — Final Research Validation and Publication | **Prepared as a research preprint; external review and author deposit checks remain open** |

No encryption, KEM, signature, secure hash, one-way function, formal reduction or post-quantum capability is established.

## 5. Reproduction

```bash
python -m pip install -e ".[dev]"
python -m pytest
python scripts/reproduce_examples.py
python -m build
python -m twine check dist/*
```

Bind every reported result to its exact commit/environment. CI success is software evidence, not proof, security, novelty or external review.

## 6. Controls

Preserve the original formula and assumptions. Do not invent replacement equations, arbitrary couplings, hidden keys or unsupported parameters. Preserve negative evidence and provenance. Work only on this branch: no PR, merge, new branch, or edits to Alpha / Mathematics Foundation. No Zenodo deposit, DOI registration or primitive release is authorized by this documentation update.

**Author:** Md Safarujjaman · [ORCID 0009-0003-0132-332X](https://orcid.org/0009-0003-0132-332X) · [Rights and reuse](RIGHTS_AND_REUSE.md)
