> **Cryptographic capabilities research snapshot v0.1.1**  
> Independent consolidation of the Alpha research snapshot and the v0.1.0 mathematical publication snapshot. This is not the publication branch and makes no claim of a cryptographic primitive or post-quantum security.  
>  
> **Branch:** `Publication/Cryptographic-Capabilities/v0.1.1` · **Guide:** [branch guide](docs/CRYPTOGRAPHIC_CAPABILITIES_BRANCH_GUIDE.md) · **Research index:** [cryptographic capabilities index](research/CRYPTOGRAPHIC_CAPABILITIES_INDEX.md) · **Reconciliation:** [source branch reconciliation](research/SOURCE_BRANCH_RECONCILIATION.md) · **Security gates:** [current gate status](research/SECURITY_GATE_STATUS.md)  
>  
> **Provenance:** exact source commits and file blob identifiers are recorded in `provenance/SOURCE_SNAPSHOT_MANIFEST.json`. Publication-only files are retained at their original paths. Where same-path content differed, the Alpha version remains active and the exact Publication version is archived under `provenance/source-publication-v0.1.0/`.  
>  
> ---  
>  
<div align="center">

# SABNAM

### Spatial Algebra and Bidirectional Nonlinear Analytical Mechanics

**A mathematical and computational research framework for oloid geometry, rigid-body contact, nonlinear mechanics and matrix transport**

![SABNAM original project identity animation](Assets/Sabnam.gif)

*An animated project identity asset. The mathematical diagrams and equations below define the actual research models.*

**Author:** Md Safarujjaman · **ORCID:** [0009-0003-0132-332X](https://orcid.org/0009-0003-0132-332X) · **Research namespace:** AssayFlux · **Cryptographic research branch:** `Publication/Cryptographic-Capabilities/v0.1.1` · **Base development branch:** `Alpha` · **Canonical mathematical publication source:** `Publication/Mathmatics-Foundation/v0.1.0` · **Release tag:** `v0.1.0` (on the canonical publication snapshot; not on Alpha)

[Repository](https://github.com/AssayFlux/Sabnam) · [Roadmap](ROADMAP.md) · [Mathematical reference](research/SABNAM_COMPLETE_MATHEMATICAL_REFERENCE.md) · [Vancouver manuscript (canonical publication branch)](https://github.com/AssayFlux/Sabnam/blob/Publication/Mathmatics-Foundation/v0.1.0/paper/SABNAM_Vancouver_Manuscript.md) · [Publication assessment](research/PUBLICATION_READINESS_ASSESSMENT.md)

</div>

---

## Current cryptographic research status — 2026-12-07

**Status: RESEARCH ONLY — NO-GO for a cryptographic primitive.**

This branch is a mathematical and cryptanalytic research snapshot. It is not an encryption system, KEM, signature scheme or post-quantum cryptographic implementation. The tested fixed finite rolling-path candidates admit equivalent-preimage reconstruction. The local rolling connection reports path-dependent holonomy under its smooth point-contact assumptions; that is not a hardness assumption. SU(2) conjugation is reversible when its propagator is known.

### Start here

1. [Cryptographic research master plan](research/CRYPTOGRAPHIC_RESEARCH_MASTERPLAN.md) — ordered work, dependencies, exit gates and execution log.
2. [Mathematical assumptions and security claims](research/CRYPTOGRAPHIC_ASSUMPTIONS_AND_SECURITY_CLAIMS.md) — definitions, assumptions, known weaknesses, permitted claims and threat-model requirements.
3. [Security gate status](research/SECURITY_GATE_STATUS.md) — current GO/NO-GO decision and evidence.
4. [Cryptographic documentation map](research/CRYPTOGRAPHIC_DOCUMENTATION_MAP.md) — canonical documents, code, tests, figures and preserved history.
5. [Rolling-connection equation audit](research/ROLLING_CONNECTION_EQUATION_AUDIT_2026-12-07.md) — equations and the independent-verification checklist.
6. [Capabilities index](research/CRYPTOGRAPHIC_CAPABILITIES_INDEX.md) — claim-to-evidence navigation.
7. [Branch guide](docs/CRYPTOGRAPHIC_CAPABILITIES_BRANCH_GUIDE.md) — scope and branch boundaries.

### Current situation at a glance

| Area | Current state |
|---|---|
| Oloid geometry / SE(3) / contact mechanics | Mathematical and computational research exists; global hybrid closure remains open |
| Local rolling connection | Local point-contact chart and path-dependent curvature are documented |
| Gauge reduction | A compact local signature is documented and exploited by reconstruction attacks |
| SU(2) transport | Known-propagator conjugation is reversible |
| Fixed finite rolling-path candidates | Equivalent-preimage reconstruction attacks succeed on tested cases |
| Parameterized hard problem | Not yet defined |
| Classical security | Not established |
| Quantum / post-quantum security | Not established |
| Cryptographic primitive | Not ready; NO-GO |
| Research-software publication | May be prepared with accurate negative results and limitations |

### What is already in this branch

- Original mathematical reference and mechanics derivations.
- Finite rolling-path encoding and implementation.
- Attack baselines and the eight-step reconstruction campaign.
- Security gate assessments, proof/claim registers and reproducibility records.
- Cryptography SVG diagrams, manuscript figures and Zenodo metadata/checklists.
- Source snapshots and manifests preserving Alpha and Mathematics Foundation provenance.

### What happens next

The immediate work is documentation and mathematical-model closure, not inventing a replacement formula. First freeze the current equations and assumptions; then complete the point/segment hybrid contact model; characterize what information survives gauge reduction; only then define a parameterized problem and run new classical and candidate-specific quantum attacks. A primitive design remains blocked until a defensible hard problem and independent review exist.

**Integrity note:** old attack reports, mathematical derivations, test logs and source snapshots are retained as evidence. They are not deleted merely because a newer summary exists. Tests and CI validate only the software paths actually exercised; they do not prove cryptographic security.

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
| Active cryptographic research branch | `Publication/Cryptographic-Capabilities/v0.1.1` |
| Base development branch | `Alpha` |
| Canonical publication branch | `Publication/Mathmatics-Foundation/v0.1.0` |
| Development version | 0.1.0 |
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

### 2.1 Cryptographic research visualizations

The figures below are the primary visual guide to the cryptography-oriented research programme. They distinguish the established mathematical model, the finite encoding experiment, observed attack evidence, and the additional proof obligations required before any security claim.

**Figure 1 — Research architecture and security gates**

<img src="https://raw.githubusercontent.com/AssayFlux/Sabnam/Publication/Cryptographic-Capabilities/v0.1.1/docs/figures/cryptography/01_research_architecture.svg" alt="SABNAM cryptographic research architecture" width="100%" />

**Figure 2 — Rolling holonomy and path dependence**

<img src="https://raw.githubusercontent.com/AssayFlux/Sabnam/Publication/Cryptographic-Capabilities/v0.1.1/docs/figures/cryptography/02_rolling_holonomy_path_dependence.svg" alt="Rolling holonomy and path dependence" width="100%" />

**Figure 3 — Finite endpoint collision census**

<img src="https://raw.githubusercontent.com/AssayFlux/Sabnam/Publication/Cryptographic-Capabilities/v0.1.1/docs/figures/cryptography/03_finite_endpoint_collision_census.svg" alt="Finite endpoint collision census" width="100%" />


### 2.2 Oloid 3D visualizations

**Figure 1 — Oloid, isometric 3D rendering**

![Isometric 3D oloid rendering generated from the convex hull mesh, with generating-circle construction and surface rulings](docs/figures/oloid/rendered/oloid_isometric.png)

**Figure 2 — Oloid, alternate 3D camera view**

![Alternate camera view of the same dimensionless oloid geometry, rendered with the same radius convention](docs/figures/oloid/rendered/oloid_alternate_view.png)

**Figure 3 — Slow-motion 3D rolling animation**

![Animated 3D oloid rolling visualization with a gold guilloche surface pattern](docs/figures/oloid/oloid_rolling.gif)

*The GIF is a 6-second looping, 15-frame-per-second visualization generated by the supplied `Assets/oloid_gif_production.py` asset. The two stills are rendered by `Assets/oloid.py`. All renderings use the normalized radius R = 1; image pixels are not physical measurements.*

**Scientific limitation.** The animation generator advances by finite rotations about the current contact segment and applies an iterative `_settle` correction to restore the two support heights. It has not yet been independently validated against the repository's authoritative rolling model. Treat the GIF as a visualization of the supplied numerical construction—not as proof of exact no-slip rolling or experimental motion. A validation report must quantify contact gaps, no-slip residuals, time-step sensitivity and parameter settings before the animation is used as mechanical evidence.

The earlier support-face, segment-twist and compliant-refinement SVGs remain preserved under `paper/figures/generated/` as supplementary mathematical and numerical records. The cryptography-specific figures above now lead the README visual presentation; the oloid renderings below remain geometry-specific supporting visuals.

### 2.2.1 Oloid visualization assets and dimensioned figures


The Alpha visualization tools are retained here with source provenance. The static renderer received one narrowly scoped CLI correction in this branch: when `--turntable` is omitted, the default camera angle is now used instead of attempting to iterate over `None`. Alpha itself was not modified:

- [Static 3D oloid generator](Assets/oloid.py) — vector SVG and PNG output, orthographic or perspective views, generating-circle visibility, rulings, transparency and turntable views.
- [Rolling 3D animation generator](Assets/oloid_gif_production.py) — rolling animation, slow-motion timing, customizable surface patterns, camera and lighting; exports GIF, animated WebP, APNG and PNG frames.

The accompanying figures use a **symbolic radius R** so that the mathematics remains scale-independent. The normalized convention is R = 1. A dimensional rendering uses a declared scale factor s with length unit U, so every coordinate and length becomes s times its normalized value and R_phys = s U. Areas scale as s² and volumes as s³. The imported scripts currently contain a unit-radius implementation constant; do not interpret their output pixels as physical measurements or silently label them in metres. The SVG dimension annotations are symbolic and remain valid for any positive R.

| Asset / figure | What it shows | Format | Scientific status |
|---|---|---|---|
| Isometric oloid rendering | Convex-hull surface, generating-circle construction and surface rulings | PNG (rendered from SVG scene) | Generated by the supplied static renderer; normalized R = 1 |
| Alternate oloid rendering | Same geometry from a second camera orientation | PNG (rendered from SVG scene) | Camera variation only; not a second physical configuration |
| Slow-motion rolling visualization | One six-second, 90-frame loop at 15 fps with a guilloche surface pattern | GIF | Illustrative output of the supplied finite-step animation algorithm; no-slip validation remains open |
| Dimensioned construction schematic | Perpendicular generating circles, radius R, centre separation R, and bounding extents 2R × 3R × 2R | SVG | Analytic coordinate construction; not a measured specimen |
| Segment-contact schematic | Contact segment direction d, angular-velocity alignment, and spatial translational constraint | SVG | Constraint schematic; reference segment length √3 R |
| Visualization-pipeline schematic | Geometry, rendering, rolling-model validation, animation and provenance stages | SVG | Workflow diagram; separates rendering from scientific validation |
| Static rendering tool | Customizable 3D stills and vector diagrams | [Python source](Assets/oloid.py) | Imported from Alpha; default-view CLI bug corrected on this branch only |
| Rolling animation tool | Slow-motion 3D rolling and surface-pattern animation | [Python source](Assets/oloid_gif_production.py) | Imported from Alpha; rolling residual validation is still required |

**Scale convention and measurements.** The generating circles are
\[
C_1(t)=(R\cos t,-R/2+R\sin t,0),\qquad
C_2(t)=(0,R/2+R\cos t,R\sin t).
\]
Their centres are separated by R. The combined convex hull has coordinate extents Δx = 2R, Δy = 3R, Δz = 2R. The segment-contact reference length is √3 R. These are geometric model quantities, not physical specimen measurements.

**Animation validation gate.** A smooth-looking GIF is not proof of no-slip motion. Before using a rendered trajectory as evidence, compare its pose and translation against the repository's authoritative rolling model and report maximum contact-gap and no-slip residuals, time-step sensitivity, and the exact simulation parameters. Until that check is complete, use the animation as an illustrative visualization only.


### 2.3 Geometry-to-state dependency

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
    J --> P["No-slip translational one-form A"]
    P --> Q["Horizontal path integral / holonomy"]
    Q --> R["Finite symbolic coordinate-edge paths (local chart)"]
    R --> S["Bounded 128-bit fixed-point endpoint"]
    S --> V["168-byte encoding; collision and reconstruction attacks"]
    G --> M["Closed contact-axis loop"]
    M --> N["Winding / degree, when defined"]
~~~

### 2.4 Separate mechanical models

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

### 2.5 Evidence and publication path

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

### 2.6 Reversibility and information boundary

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
| Rolling translation one-form | \(\mathcal A_R(\dot R)=-\Pi_n((\dot R R^T)^\vee\times Rb(R^Tn))\) | Mechanics-derived horizontal displacement on a smooth point-contact chart. |
| Local rolling curvature | \(F_{ac}=(-\cos c,-\sin c)^T\) | Nonzero translational curvature; not a hardness result. |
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
- The no-slip equations derive a translational one-form on a local point-contact chart; they do not select a unique su(2)-valued internal connection or coupling.
- The winding formula requires a valid closed loop; it is not defined for every contact path.
- The compliant ODE theorem applies to its declared finite-site regularized vector field only.
- The impact LCP is frictionless and finite-contact; it is not a general rigid Coulomb hybrid solver.


### 3.2 Finite local rolling-path research prototype

Alpha now includes a finite family of mechanically derived coordinate-edge paths on one smooth point-contact chart. Rational half-angle parameters give exact rational sine/cosine values; the integrated a-coordinate edge also contains named arctangent terms, which are retained symbolically.

The endpoint record includes the exact rational orientation quaternion, formal horizontal displacement and exact support-plane height. The symbolic format is deterministic, but it is not yet a proved canonical equality representation for real numbers: distinct arctangent expressions may be equal. Collision counts from this prototype must therefore be treated as syntactic lower bounds.

- Derivation and encoding: [Finite Rolling-Path Encoding](research/FINITE_ROLLING_PATH_ENCODING_ALPHA.md)
- Implementation: [rolling_path_words.py](src/sabnam/rolling_path_words.py)
- Tests: [test_rolling_path_words.py](tests/test_rolling_path_words.py)

This is a local kinematic research testbed. It excludes segment-contact transitions and does not define a cryptographic primitive, key, ciphertext or post-quantum security claim.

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
| Local rolling path experiment | Exact symbolic coordinate-edge integration plus a bounded 128-bit fixed-point endpoint map; local chart only. |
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
| src/sabnam/rolling_holonomy.py | Local point-contact translational one-form, curvature and rectangle holonomy. |
| src/sabnam/rolling_path_words.py | Exact symbolic coordinate-edge integration, fixed-point endpoint encoding/decoding, preimage search and exact same-axis path reduction. |
| src/sabnam/algebra.py | Complex matrix algebra and Pauli coordinates. |
| tests/ | Unit, property, regression and independent test-oracle checks. |
| examples/ | Standalone reproducible mathematical and computational examples. |
| benchmarks/ | Deterministic benchmark harness and benchmark manifest. |
| benchmarks/rolling_path_endpoint_attack.py | Exhaustive mixed-axis finite endpoint collision census for small word lengths. |
| research/ | Mathematical reference, proof audit, novelty audit, numerical assessments and cryptography research gates. |
| research/FINITE_ROLLING_PATH_ENCODING_ALPHA.md | Exact edge integrals, finite fixed-point endpoint definition and approximation bounds. |
| research/FINITE_ENDPOINT_ATTACK_REPORT_ALPHA.md | First exact equivalent-path attack and negative-control result. |
| docs/ | Research architecture, diagrams and project documentation. |
| paper/ | Manuscript draft, bibliography, figure catalog and figure-generation source. |
| paper/figures/generated/ | Committed generated SVG research figures. |
| Assets/Sabnam.gif | Animated project identity asset used above. |

## 6. Verification and numerical evidence

### 6.1 Verified candidate snapshot

The numerical evidence in this section belongs to its recorded benchmark snapshot. Historical CI results are SHA-specific and apply only to the commits named in `research/TEST_EXECUTION_REPORT.md`. The publication branch is undergoing a final cross-branch metadata and manuscript consolidation; its final exact-head CI is still required. Historical run IDs apply only to their named commits.

| Check | Result |
|---|---|
| Active branch | `Publication/Cryptographic-Capabilities/v0.1.1` |
| Maintained source/research branches | `Alpha`, `Publication/Mathmatics-Foundation/v0.1.0`, and `Publication/Cryptographic-Capabilities/v0.1.1` |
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

### 6.3 Alpha finite rolling-path research verification

The separate Alpha research snapshot `66b36f80843bc1bb2cec5a5353cd8fc9a9804dad` passed GitHub Actions run [47738245098](https://github.com/AssayFlux/Sabnam/actions/runs/47738245098) on Python 3.10–3.13; Python 3.12 collected and passed 234 tests. The workflow also ran the finite endpoint collision census.

For the six-control mixed-axis alphabet and lengths 1–3, the census found 6, 22 and 46 distinct endpoints from 6, 36 and 216 words. The exact adjacent-same-axis rewrite reduced the length-two and length-three word sets to 30 and 126 forms, respectively, but residual endpoint collisions remained. These are small negative-control results, not a cryptographic hardness estimate.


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
| Finite mechanics-derived endpoint map | Bounded 128-fractional-bit integer endpoint; canonical 168-byte fixed-width encoding and documented approximation bound. |
| Fixed-point endpoint collision / reconstruction analysis | Six-control census: 216 length-three words reduce to 126 adjacent-axis normal forms but only 46 endpoints; broader attacks remain open. |
| Cryptographic primitive / hardness proof | Not established. |
| Post-quantum security | Not established. |
| Physical specimen validation | Explicitly out of scope. |
| Git release tag | The existing `v0.1.0` tag points to the pre-audit publication snapshot and must be deleted/recreated by the owner only after final publication-head CI passes; it must not tag `Alpha`. |

### Important release note

The current `v0.1.0` tag is a pre-audit tag and is not the final release marker. After all publication-branch changes and exact-head CI pass, the owner must delete the old tag and create one fresh annotated `v0.1.0` tag on the final publication SHA. `Alpha` is not tagged. Zenodo deposit and DOI minting remain separate owner actions.

## 9. Research documents

- [Complete Mathematical Reference](research/SABNAM_COMPLETE_MATHEMATICAL_REFERENCE.md)
- [Research Architecture and Model Diagrams](docs/SABNAM_RESEARCH_ARCHITECTURE.md)
- [Mathematical Proof Audit](research/MATHEMATICAL_PROOF_AUDIT.md)
- [Literature and Novelty Audit](research/LITERATURE_AND_NOVELTY_AUDIT.md)
- [Numerical Assessment Report](research/NUMERICAL_ASSESSMENT_REPORT.md)
- [Publication Readiness Assessment](research/PUBLICATION_READINESS_ASSESSMENT.md)
- [Computational Reproducibility Protocol](research/COMPUTATIONAL_REPRODUCIBILITY.md)
- [Finite Rolling-Path Encoding and Fixed-Point Endpoint](research/FINITE_ROLLING_PATH_ENCODING_ALPHA.md)
- [Finite Endpoint Attack Report](research/FINITE_ENDPOINT_ATTACK_REPORT_ALPHA.md)
- [Step 1 Cryptographic Attack Campaign and Gate Report](research/STEP_1_ATTACK_CAMPAIGN_REPORT.md)
- [Step 2 State-Aware Reconstruction Attack](research/STEP_2_STATE_AWARE_ATTACK.md)
- [Step 3 DP Scaling and Parameter Stress](research/STEP_3_DP_SCALING.md)
- [Step 4 Exact Flat-Direction Path Reduction](research/STEP_4_FLAT_DIRECTION_REDUCTION.md)
- [Step 5 Exact Gauge Reduction](research/STEP_5_GAUGE_REDUCTION.md)
- [Step 6 Gauge-Signature Reconstruction Attack](research/STEP_6_GAUGE_SIGNATURE_RECONSTRUCTION.md)
- [Step 7 Longer-Path Reconstruction Scaling](research/STEP_7_RECONSTRUCTION_SCALING.md)
- [Step 8 Generic Fixed-Alphabet DP Preimage Attack](research/STEP_8_GENERIC_DP_PREIMAGE_ATTACK.md)
- [Cryptography Research Programme](research/CRYPTOGRAPHY_RESEARCH_PROGRAM_ALPHA.md)
- [Cryptography Attack Baselines](research/CRYPTOGRAPHY_ATTACK_BASELINES_ALPHA.md)
- [Figure Catalog and Provenance](paper/FIGURE_CATALOG.md)
- [Research Paper Draft](paper/SABNAM_mathematical_manuscript_draft.md)
- [Dedication](DEDICATION.md)
- [Changelog](CHANGELOG.md)
- [Roadmap](ROADMAP.md)

## 10. Scientific scope and integrity

SABNAM is currently a mathematical and computational research framework. The oloid is a mathematical reference geometry. Physical specimen characterization, traction calibration, material measurements and experimental validation are explicitly outside the project's scope.

The current equations do not establish a new mathematical discipline, a unique physically derived SU(2) connection, a general rigid multi-contact Coulomb solver, a cryptographic primitive, a hardness reduction or post-quantum security. The finite rolling-path prototype includes both a formal symbolic endpoint representation (whose semantic equality is not complete) and a separately defined bounded fixed-point endpoint map with an executable integer equality relation. The latter is an approximate finite map, not exact-real mechanics equality. Its small-instance attacks reveal substantial collisions; neither representation establishes hardness or security. A future primitive would require a canonical finite bit-level problem, formal adversary model, defensible hardness basis, concrete parameters and independent cryptanalysis. Production systems should use established, reviewed cryptographic standards.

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
**Cryptographic research branch:** `Publication/Cryptographic-Capabilities/v0.1.1`


## Copyright and reuse

**Copyright © 2026 Md Safarujjaman. All rights reserved.** SABNAM is proprietary, source-available research material. Public repository visibility permits reading and evaluation only; it does not grant permission to copy, modify, redistribute, publish, or commercially exploit the work. Prior written permission is required, subject to applicable statutory exceptions and third-party licenses. See [LICENSE](LICENSE) and [RIGHTS_AND_REUSE.md](RIGHTS_AND_REUSE.md). SABNAM is not MIT-licensed or OSI-approved open-source software. The Zenodo deposit must use the closed/other license option and include the rights notice. A new DOI should be minted by Zenodo for the exact uploaded snapshot. The previously supplied DOI remains unverified and is not asserted as the identifier for this snapshot.


## Shared research dossiers recovered from deleted branches

The current development branch includes the shared proof/claim register, cryptographic-potential assessment, bibliography verification and v0.1.0 mathematical-foundation dossier. These records are maintained alongside the implementation to keep research claims and security boundaries visible during ongoing development. The Vancouver manuscript and Publication-only release materials are also retained at their original paths in this consolidated branch; their original source remains the canonical Publication branch.

## Branch and rights policy

`Alpha` remains the development source, `Publication/Mathmatics-Foundation/v0.1.0` remains the mathematical publication source, and `Publication/Cryptographic-Capabilities/v0.1.1` is the independent cryptographic-research consolidation. The three branch refs remain separate; this research branch is a file-level consolidation, not a merge commit. The `v0.1.1` text in this branch name is a research-branch identifier, not a package release: `pyproject.toml` remains at package version `0.1.0`. Copyright © 2026 Md Safarujjaman. All rights reserved. See `LICENSE` and `RIGHTS_AND_REUSE.md`.
