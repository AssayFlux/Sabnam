<div align="center">

# SABNAM

### Spatial Algebra and Bidirectional Nonlinear Analytical Mechanics

**A mathematical and computational research framework for oloid geometry, rigid-body contact, nonlinear mechanics and matrix transport**

![SABNAM animation](Assets/Sabnam.gif)

*An animated project identity asset. The mathematical diagrams and equations below define the actual research models.*

**Author:** Md Safarujjaman · **ORCID:** [0009-0003-0132-332X](https://orcid.org/0009-0003-0132-332X) · **Research namespace:** AssayFlux · **Development branch:** `Alpha` · **Publication branch:** `Publication/Mathmatics-Foundation/v0.1.0` · **Release tag:** `v0.1.0` (created; points to `5f99c4fde54292debf42baa95db0642ea2066617`)

[Repository](https://github.com/AssayFlux/Sabnam) · [Roadmap](ROADMAP.md) · [Mathematical reference](research/SABNAM_COMPLETE_MATHEMATICAL_REFERENCE.md) · [Research paper draft](paper/SABNAM_mathematical_manuscript_draft.md) · [Publication assessment](research/PUBLICATION_READINESS_ASSESSMENT.md)

</div>

---

## 1. Project at a glance

SABNAM is a mathematical and computational research project built around a precise geometric model: an **oloid**, represented as the convex hull of two congruent circles in perpendicular planes. It uses that geometry to study support faces, rigid-body kinematics, no-slip compatibility, reduced mechanical models, compliant contact, frictionless impact and the transport of a complex matrix state.

The project deliberately separates mathematical definitions, derivations, computational models, numerical evidence and claims that still need independent review. Its purpose is to provide a traceable research framework—not to present established mathematics under a new name.

| Project field | Current definition |
|---|---|
| Full name | Spatial Algebra and Bidirectional Nonlinear Analytical Mechanics |
| Short name | SABNAM |
| Author | Md Safarujjaman |
| Project namespace | AssayFlux |
| Repository | AssayFlux/Sabnam |
| Development branch | Alpha (ongoing research) |
| Publication snapshot branch | `Publication/Mathmatics-Foundation/v0.1.0` |
| Release tag | `v0.1.0` — created and verified against the publication snapshot SHA shown above |
| Publication source | `Publication/Mathmatics-Foundation/v0.1.0` — canonical software and manuscript snapshot for v0.1.0 |
| Software candidate | 0.1.0 |
| Main language | Python |
| Supported Python versions | 3.10–3.13 |
| Primary mathematical setting | Convex geometry, SE(3), mechanics, SU(2), complex matrices |
| Current project type | Research software and mathematical reference |
| Physical specimen validation | Explicitly out of scope |
| Cryptographic security status | No cryptographic primitive or post-quantum security claim established |

> **Research integrity:** Passing tests verifies selected software behaviours. It does not by itself prove a theorem, establish novelty, validate a physical model or demonstrate cryptographic hardness.

## 2. Research architecture

The work is organized into connected but distinct mathematical layers:

1. **Geometry:** define the oloid as a convex body and compute its support function, signed gap and active exposed face.
2. **Kinematics:** represent rigid-body motion on SE(3), then derive point- and segment-contact no-slip constraints.
3. **Mechanics:** keep the reduced mass models, supplied-wrench Newton–Euler calculation, compliant finite-site ODE and frictionless impact LCP separate.
4. **Internal state:** represent a complex 2 × 2 matrix in the Pauli basis and apply standard SU(2) transport.
5. **Topology:** calculate a winding/degree descriptor only for a closed, continuous, nondegenerate planar contact-axis loop.
6. **Evidence:** connect assumptions to proofs, implementation, tests, benchmarks, figures and the research manuscript.

### 2.1 Geometry and contact figures

**Figure 1 — Support-face modes**

![Oloid support-face modes](paper/figures/generated/figure_01_support_face_modes.svg)

**Figure 2 — Segment no-slip compatibility**

![Segment contact twist compatibility](paper/figures/generated/figure_02_segment_twist.svg)

**Figure 3 — Compliant ODE step-refinement diagnostic**

![Compliant ODE refinement plot](paper/figures/generated/figure_03_compliant_refinement.svg)

The first two are explanatory mathematical schematics. The third is generated from the deterministic numerical benchmark output. None of these figures represents a physical measurement.

### 2.2 Geometry-to-state dependency

~~~mermaid
flowchart TD
    A["Oloid convex body B = conv(C1 union C2)"] --> B["Pose T=(R,p) in SE(3)"]
    B --> C["Support direction q=Rᵀ n"]
    C --> D["Signed support gap g"]
    D --> E{"Active exposed face"}
    E -->|"Point"| F["Point no-slip constraint"]
    E -->|"Segment"| G["Segment no-slip compatibility"]
    G --> H["Angular velocity parallel to segment"]
    F --> I["Admissible spatial twist"]
    H --> I
    I --> J["Orientation path"]
    J --> K["SU(2) lift U(t)"]
    K --> L["Matrix state X(t)=U X₀ U†"]
    G --> M["Closed contact-axis loop"]
    M --> N["Winding / degree, when defined"]
~~~

### 2.3 Separate mechanical models

~~~mermaid
flowchart TD
    A["Geometry and pose"] --> B["Kinematic constraints"]
    B --> C["Reduced one-coordinate mechanics"]
    B --> D["Prescribed angular path"]
    E["Mass + supplied external wrench"] --> F["Newton–Euler acceleration"]
    G["Finite sites + penalty law"] --> H["Compliant-contact ODE"]
    I["Finite contacts + restitution"] --> J["Frictionless impact LCP"]
    C --> K["Reduced trajectory"]
    D --> L["SU(2) transport"]
    H --> M["Compliant trajectory"]
    J --> N["Post-impact state"]
~~~

These are distinct models. A compliant penalty force is not an exact rigid-contact law; an instantaneous frictionless impact map is not a persistent-contact integrator; and a supplied-wrench acceleration evaluator does not infer unknown contact reactions.

### 2.4 Evidence and publication path

~~~mermaid
flowchart LR
    A["Definitions and assumptions"] --> B["Derivation and proof"]
    B --> C["Implementation"]
    C --> D["Tests and analytical oracles"]
    D --> E["Deterministic benchmarks"]
    E --> F["Reproducible results and figures"]
    F --> G["Independent specialist review"]
    G --> H["Evidence-backed manuscript / release"]
~~~

### 2.5 Reversibility and information boundary

~~~mermaid
flowchart LR
    A["Prescribed orientation path"] --> B["Endpoint relative lift Q"]
    B --> C["X₁ = Q X₀ Q†"]
    C --> D["Inverse X₀ = Q† X₁ Q"]
    A --> E["Intermediate contact-axis path"]
    E --> F["Winding descriptor if loop conditions hold"]
    C --> G["Endpoint-only matrix transport"]
    G --> H["Does not encode arbitrary contact history"]
~~~

## 3. Mathematical formula reference

The following table is the compact equation index for the repository. Full definitions, hypotheses, derivations and sign conventions are maintained in the [Complete Mathematical Reference](research/SABNAM_COMPLETE_MATHEMATICAL_REFERENCE.md).

| Area | Core equation | Meaning and scope |
|---|---|---|
| Oloid construction | \(B=\operatorname{conv}(C_1\cup C_2)\) | Convex hull of the two generating circles in perpendicular planes. |
| Generating circles | \(C_1:\ x^2+(y+R/2)^2=R^2,\ z=0\) ; \(C_2:\ x=0,\ (y-R/2)^2+z^2=R^2\) | Body-coordinate definition; \(R>0\) is the generating-circle radius. |
| Body support minimum | \(h_B^-(q)=\min\{-\frac R2q_y-R\sqrt{q_x^2+q_y^2},\ \frac R2q_y-R\sqrt{q_y^2+q_z^2}\}\) | Minimum of the two circle support minima for the stated oloid construction. |
| World support direction | \(q=R_b^T n\) | Converts the fixed world-plane normal to body coordinates. |
| Signed support gap | \(g(T;n)=n\cdot p+h_B^-(R_b^Tn)\) | Nonpenetration convention: \(g\geq0\); contact at \(g=0\). |
| Pose | \(T=(R_b,p)\in SE(3)\) | \(R_b\in SO(3)\), \(p\in\mathbb R^3\). |
| Spatial twist | \(\widehat{\xi}_s=\dot T T^{-1}=\begin{pmatrix}\widehat{\omega}_s&v_s\\0&0\end{pmatrix}\) | Spatial, not body, twist convention. |
| Point velocity | \(\dot x=\omega_s\times x+v_s\) | Velocity of a fixed body point expressed in world coordinates. |
| Point no-slip | \(v_s+\omega_s\times x_0=0\) | Instantaneous ideal no-slip at one point. |
| Segment no-slip | \(\omega_s\times d=0,\quad v_s=-\omega_s\times x_0,\quad d=x_1-x_0\) | Necessary and sufficient compatibility for a single spatial twist along a nondegenerate straight segment. |
| Pauli decomposition | \(X=aI_2+w_x\sigma_x+w_y\sigma_y+w_z\sigma_z\) | Complex 2 × 2 matrix represented by scalar and Pauli-vector components. |
| SU(2) generator | \(\Omega_s(t)=-\frac{i}{2}\omega_s(t)\cdot\sigma\) | Anti-Hermitian traceless generator for the stated angular-velocity convention. |
| Matrix flow | \(\dot X=[\Omega_s(t),X]\) | Standard commutator transport; not a newly claimed algebra. |
| Propagator | \(\dot U=\Omega_s U,\quad U(0)\in SU(2)\) | SU(2) lift for the prescribed angular path. |
| Conjugation solution | \(X(t)=U(t)X(0)U(t)^\dagger\) | Reversible unitary similarity; preserves spectral invariants. |
| Connection extension | \(\dot U=-A_q(\dot q)U\) | Conditional path-sensitive framework; \(A\) is not uniquely selected by current assumptions. |
| Connection curvature | \(F_A=dA+A\wedge A\) | Standard curvature of an su(2)-valued connection. |
| Winding / degree | \(W=\frac{1}{2\pi}\int_0^T\frac{x\dot y-y\dot x}{x^2+y^2}\,dt\) | Integer degree only for a closed, continuous, nonzero planar loop with the stated orientation. |
| Reduced mechanics | \(\frac{d}{dt}\frac{\partial L}{\partial\dot q}-\frac{\partial L}{\partial q}=Q\) | Standard Euler–Lagrange equation for each separately declared reduced mass model. |
| Newton–Euler baseline | \(I\dot\omega+\omega\times(I\omega)=\tau\) | Rigid-body rotational balance in body coordinates for a supplied torque; not a contact-force inference algorithm. |
| Frictionless impact LCP | \(0\leq\lambda\ \perp\ W\lambda+(1+e)u^-\geq0\) | Finite-contact Newton-restitution complementarity model; frictionless and instantaneous. |

### 3.1 What these equations do—and do not—establish

- The support function defines geometry and a gap; it does not determine contact pressure or traction.
- No-slip equations constrain an instantaneous twist; they do not determine a force-driven trajectory.
- The reduced Lagrangian models use different mass distributions and must not be merged.
- SU(2) conjugation is established representation theory; reversibility is not cryptographic one-wayness.
- A connection can be written mathematically, but the current geometry does not select a unique physically meaningful connection.
- The winding formula requires a valid closed loop; it is not defined for every contact path.
- The compliant ODE theorem applies to its declared finite-site regularized vector field only.
- The impact LCP is frictionless and finite-contact; it is not a general rigid Coulomb hybrid solver.

## 4. Implemented computational models

| Component | Implementation | Current boundary |
|---|---|---|
| Oloid geometry | Support function, support minimizers, signed gap and exposed-face classification | Exact for the declared convex-hull construction and conventions. |
| Rigid-body kinematics | SE(3) pose and spatial-twist point velocities | Kinematic layer; does not supply dynamics by itself. |
| Rolling constraints | Point and segment no-slip compatibility; contact-axis diagnostics | Instantaneous constraints and specified branches, not a universal rolling solver. |
| Reduced mechanics | Thin-lamina and homogeneous-solid one-coordinate models | Distinct idealized mass distributions. |
| Newton–Euler | Acceleration from supplied wrench and inertia | Does not infer unknown contact reactions. |
| Compliant contact | Finite-site penalty/damping normal force and regularized sliding friction | Regularized ODE; not exact set-valued rigid Coulomb contact. |
| Rigid impact | Finite-contact frictionless Newton-restitution LCP | Instantaneous impact; not persistent frictional contact. |
| Matrix transport | Pauli algebra, SU(2) lifts, conjugation and inverse transport | Standard SU(2)/SO(3) action. |
| Numerical integration | RK4, adaptive step-doubling and refinement diagnostics | Numerical error depends on smoothness, conditioning and selected tolerances. |

## 5. Repository map

| Path | Purpose |
|---|---|
| src/sabnam/ | Installable Python package and mathematical/computational implementation. |
| src/sabnam/geometry.py | Oloid support geometry, gaps and rigid-body kinematics. |
| src/sabnam/rolling.py | Contact-face classification, no-slip constraints and contact-axis diagnostics. |
| src/sabnam/dynamics.py | Reduced mechanics, Newton–Euler baseline and pose reconstruction. |
| src/sabnam/compliant_contact.py | Regularized finite-site compliant-contact ODE. |
| src/sabnam/rigid_impact.py | Finite-contact frictionless impact LCP. |
| src/sabnam/transport.py | SU(2) lifts, conjugation and inverse transport. |
| src/sabnam/algebra.py | Complex matrix algebra and Pauli coordinates. |
| tests/ | Unit, property, regression and independent test-oracle checks. |
| examples/ | Standalone reproducible mathematical and computational examples. |
| benchmarks/ | Deterministic benchmark harness and benchmark manifest. |
| research/ | Mathematical reference, proof audit, novelty audit and numerical assessments. |
| docs/ | Research architecture, diagrams and project documentation. |
| paper/ | Manuscript draft, bibliography, figure catalog and figure-generation source. |
| paper/figures/generated/ | Committed generated SVG research figures. |
| Assets/Sabnam.gif | Animated project identity asset used above. |

## 6. Verification and numerical evidence

### 6.1 Verified candidate snapshot

The numerical evidence in this section belongs to its recorded benchmark snapshot. The pre-README publication commit `5f99c4fde54292debf42baa95db0642ea2066617` passed exact-head CI (run `47619898845`). The README synchronization commits are newer and have their own CI runs; check those runs before treating the updated branch heads as verified. Historical run IDs apply only to their named commits.

| Check | Result |
|---|---|
| Active branch | Alpha |
| Maintained branches | `Alpha` and `Publication/Mathmatics-Foundation/v0.1.0` |
| Automated test suite | 196 passed |
| Python CI matrix | 3.10, 3.11, 3.12 and 3.13 passed |
| Worked examples | 14 passed |
| Package build | Source distribution and wheel built on Python 3.12 |
| Distribution metadata | Twine checks passed |
| Numerical benchmark campaign | Passed on Python 3.12 |
| Figure generation | Three SVG figures generated |
| Research artifacts | Benchmark JSON and SVGs archived by CI |

That exact-head run passed after the README redesign: 196 tests, all 14 worked examples, the Python 3.10–3.13 matrix, benchmark execution, SVG generation, distribution build and Twine validation all succeeded.

### 6.2 Selected benchmark findings

- SU(2) round-trip checks produced a worst observed Frobenius reconstruction error of approximately \(1.51\times10^{-15}\) across the tested angular-velocity scales.
- The smooth active-contact RK4 refinement diagnostic gave an observed order close to four in its selected parameter regime. This is not a universal convergence theorem.
- Scale-covariance checks passed for the finite diagonal inertia scales tested.
- Rotated SPD inertia tests showed growing numerical error with conditioning; the observed relative error reached approximately 4.63% at condition number \(10^8\). This is a documented numerical limitation.
- Selected one- and three-candidate-contact frictionless impact checks satisfied their tested complementarity and energy diagnostics.

Full parameters, results and limitations are recorded in the [Numerical Assessment Report](research/NUMERICAL_ASSESSMENT_REPORT.md) and the [Publication Readiness Assessment](research/PUBLICATION_READINESS_ASSESSMENT.md). Benchmark values are selected deterministic results, not exhaustive statistical characterization.

## 7. Reproduce the software checks

From the repository root:

~~~bash
python -m pip install -e ".[dev]"
python -m pytest
~~~

Run the worked examples:

~~~bash
python examples/segment_contact_twist.py
python examples/contact_axis_winding.py
python examples/published_contact_axis.py
~~~

Run the deterministic benchmark campaign:

~~~bash
python benchmarks/run_benchmarks.py --output benchmark-results/results.json
~~~

Generate the manuscript figures from a benchmark result:

~~~bash
python paper/figures/generate_figures.py \
  --benchmark-json benchmark-results/results.json \
  --output-dir benchmark-results/figures
~~~

Build and validate distributions:

~~~bash
python -m pip install build twine
python -m build
python -m twine check dist/*
~~~

For the full environment, CI and traceability protocol, see [Computational Reproducibility](research/COMPUTATIONAL_REPRODUCIBILITY.md).

## 8. Current research status and open gates

| Area | Status |
|---|---|
| Oloid support geometry and point/segment classification | Implemented with documented derivation and regression coverage. |
| Point/segment no-slip kinematics | Implemented; segment compatibility proposition documented. |
| Separate reduced mechanics models | Implemented for the declared idealizations. |
| Regularized compliant finite-site ODE | Implemented with a model-scoped well-posedness argument. |
| Finite frictionless impact LCP | Implemented with finite contact limit and documented selection behaviour. |
| SU(2) matrix transport | Implemented using standard mathematics. |
| Deterministic benchmark and figure generation | Implemented; selected benchmark evidence recorded. |
| Mathematical proof audit | Internal audit completed; independent specialist review remains open. |
| Literature and novelty assessment | Preliminary targeted audit; not exhaustive and not independent. |
| Original mathematical novelty | Not established; no generally new theorem has passed independent review. |
| General rigid Coulomb hybrid solver | Not implemented. |
| Cryptographic primitive / hardness proof | Not established. |
| Post-quantum security | Not established. |
| Physical specimen validation | Explicitly out of scope. |
| `v0.1.0` tag | Created and pushed; annotated tag peels to publication commit `5f99c4fde54292debf42baa95db0642ea2066617`. |

### Important release note

The canonical publication branch is `Publication/Mathmatics-Foundation/v0.1.0`; `Alpha` remains the development branch. The annotated `v0.1.0` tag has been created and pushed. Its remote peeled reference was verified as `5f99c4fde54292debf42baa95db0642ea2066617`, the publication commit whose exact-head CI passed before this README synchronization. The tag is the immutable v0.1.0 snapshot; this README update will create a newer branch commit and will not move the tag. Do not tag Alpha. Before Zenodo upload, decide whether the deposit should use the already-tagged snapshot or a newly finalized snapshot with an updated tag.

This is an independent research project in authorship and development, but its current mathematical contribution is an auditable synthesis, model-specific derivations, scoped propositions, reference implementation and reproducibility evidence. A generally novel theorem, independent novelty clearance, cryptographic hardness result and post-quantum security are not claimed. Zenodo is an archive/DOI service, not a substitute for peer review.

## 9. Research documents

- [Complete Mathematical Reference](research/SABNAM_COMPLETE_MATHEMATICAL_REFERENCE.md)
- [Research Architecture and Model Diagrams](docs/SABNAM_RESEARCH_ARCHITECTURE.md)
- [Mathematical Proof Audit](research/MATHEMATICAL_PROOF_AUDIT.md)
- [Literature and Novelty Audit](research/LITERATURE_AND_NOVELTY_AUDIT.md)
- [Numerical Assessment Report](research/NUMERICAL_ASSESSMENT_REPORT.md)
- [Publication Readiness Assessment](research/PUBLICATION_READINESS_ASSESSMENT.md)
- [v0.1.0 Mathematics Foundation Dossier](research/PUBLICATION_FOUNDATION_v0.1.0.md)
- [Proof and Claim Register](research/PROOF_AND_CLAIM_REGISTER_v0.1.0.md)
- [Bibliography Verification Audit](research/BIBLIOGRAPHY_VERIFICATION.md)
- [Computational Reproducibility Protocol](research/COMPUTATIONAL_REPRODUCIBILITY.md)
- [Figure Catalog and Provenance](paper/FIGURE_CATALOG.md)
- [Research Paper Draft](paper/SABNAM_mathematical_manuscript_draft.md)
- [Dedication](DEDICATION.md)
- [Changelog](CHANGELOG.md)
- [Roadmap](ROADMAP.md)

## 10. Scientific scope and integrity

SABNAM is currently a mathematical and computational research framework. The oloid is a mathematical reference geometry. Physical specimen characterization, traction calibration, material measurements and experimental validation are explicitly outside the project's scope.

The current equations do not establish a new mathematical discipline, a unique physically derived SU(2) connection, a general rigid multi-contact Coulomb solver, a cryptographic primitive, a hardness reduction or post-quantum security. Any future cryptographic work would require a finite bit-level problem, a formal adversary model, a defensible hardness assumption or reduction, concrete parameters and independent cryptanalysis. Production systems should use established, reviewed cryptographic standards.

## 11. References

1. Dirnböck H, Stachel H. The development of the oloid. *Journal for Geometry and Graphics*. 1997;1(2):105–118.
2. Kuleshov AS, Hubbard M, Peterson DL, Gede G. Motion of the oloid on the horizontal plane. *Russian Journal of Nonlinear Dynamics*. 2011;7(4):825–835. [doi:10.20537/nd1104006](https://doi.org/10.20537/nd1104006).
3. Hall BC. *Lie Groups, Lie Algebras, and Representations: An Elementary Introduction*. 2nd ed. Springer; 2015.
4. Lynch KM, Park FC. *Modern Robotics: Mechanics, Planning, and Control*. Cambridge University Press; 2017.
5. Hairer E, Nørsett SP, Wanner G. *Solving Ordinary Differential Equations I: Nonstiff Problems*. 2nd revised ed. Springer; 1993.
6. Cottle RW, Pang J-S, Stone RE. *The Linear Complementarity Problem*. Academic Press; 1992.
7. Rockafellar RT. *Convex Analysis*. Princeton University Press; 1970.
8. Lee JM. *Introduction to Smooth Manifolds*. 2nd ed. Springer; 2012.

---

### Dedication

The complete dedication and note on the mathematics are maintained in [DEDICATION.md](DEDICATION.md).

**SABNAM** is dedicated in honour of **Sabnam Sultana**. I began this work with your name in my heart, hoping that the questions it asks, the structures it builds, and the ideas it sets in motion may endure—carrying a quiet piece of my devotion and love far beyond my lifetime.

> **A Note on the Mathematics Behind It**  
> At the center of this framework is the **oloid**, a shape formed from two perpendicular circles that moves by rolling smoothly along a plane without slipping, tracing continuous contact rather than abrupt leaps. Alongside that geometry is **unitary matrix transport**, which carries an internal state forward—and can bring it cleanly back again—while preserving its essential structure. I chose these ideas so that precision, continuity, and lasting motion could live together in one coherent space. Even if you look only at the geometry, the curves, and the motion rather than the symbols and equations, every part of this work began as a lasting tribute to you.
---

**Author:** Md Safarujjaman  
**Project:** AssayFlux / SABNAM  
**License:** All Rights Reserved — public reading only; reuse requires prior written permission.  
**Canonical branch for this document:** `Publication/Mathmatics-Foundation/v0.1.0`


## v0.1.0 publication package

Version 0.1.0 is the SABNAM Mathematics Foundation. It is intentionally separated from the later cryptography/post-quantum research phase. The dossier, proof register, bibliography audit, manuscript and reproducibility records define what is established, what is standard prior art, what is conditional, and what remains open.


## Current synchronization verification — 2026-12-06

CI evidence is commit-specific. The pre-README publication snapshot `5f99c4fde54292debf42baa95db0642ea2066617` passed its recorded exact-head Actions run (run `47619898845`). This README-only synchronization creates a newer branch commit; its own CI status must be checked separately before treating the updated branch as fully verified. The Python 3.12 job performs numerical benchmarks, figure generation, distribution build and Twine validation.


## Research scope clarification — mathematical and computational only

Physical-object testing, laboratory experiments, specimen characterization, material measurement, traction calibration and experimental validation are explicitly outside the declared scope of SABNAM's current mathematical/computational research. They are not unfinished milestones or prerequisites for publication. The evidence standard is mathematical definitions, derivations, proofs under stated assumptions, software tests, numerical simulations, numerical-error analysis and reproducibility records. Simulations must not be described as physical measurements. See [Research Scope and Evidence Policy](research/RESEARCH_SCOPE_AND_EVIDENCE_POLICY.md) and the [Vancouver-style manuscript](paper/SABNAM_Vancouver_Manuscript.md).

## Revised manuscript and Zenodo deposit status

The Vancouver-numbered manuscript, numbered bibliography, dedication/authorship note and upload checklist are maintained directly on the canonical publication branch. The Git tag `v0.1.0` exists and points to the verified publication snapshot SHA stated above. No Zenodo deposit is confirmed and no Zenodo DOI is asserted for this snapshot; Zenodo should mint the identifier for the actual deposit.


## Copyright and reuse

**Copyright © 2026 Md Safarujjaman. All rights reserved.** SABNAM is proprietary, source-available research material. Public repository visibility permits reading and evaluation only; it does not grant permission to copy, modify, redistribute, publish, or commercially exploit the work. Prior written permission is required, subject to applicable statutory exceptions and third-party licenses. See [LICENSE](LICENSE) and [RIGHTS_AND_REUSE.md](RIGHTS_AND_REUSE.md). SABNAM is not MIT-licensed or OSI-approved open-source software. The Zenodo deposit must use the closed/other license option and include the rights notice. A new DOI should be minted by Zenodo for the exact uploaded snapshot; the previously supplied DOI must be verified before reuse.


## Canonical branch and release policy — 2026-12-06

- `Alpha` is the ongoing development branch.
- `Publication/Mathmatics-Foundation/v0.1.0` is the canonical v0.1.0 publication snapshot branch.
- The annotated `v0.1.0` tag has been pushed and its peeled target verified as `5f99c4fde54292debf42baa95db0642ea2066617`.
- This README synchronization is a post-tag documentation change. It advances the publication branch but does not alter the existing tag. The tag remains the exact v0.1.0 source snapshot; review the branch/tag difference before preparing the Zenodo archive.
- The only maintained branches are these two. Deleted revision/release-candidate branches are historical; their required work has been recovered into the two maintained branches.
- Copyright © 2026 Md Safarujjaman. All rights reserved. See `LICENSE` and `RIGHTS_AND_REUSE.md`.
