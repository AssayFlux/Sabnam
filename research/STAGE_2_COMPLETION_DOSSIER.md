# SABNAM — Stage 2 Research Completion Dossier

**Project:** AssayFlux/Sabnam  
**Branch:** Alpha  
**Researcher:** Md Safarujjaman  
**Assessment date:** 2026-12-05  
**Stage:** 2 — Original Theory and Physical Validation  
**Status:** Theoretical analysis and research design consolidated; physical-validation and independent-review gates remain open

## 1. Executive decision

Stage 2 has produced a defensible theoretical assessment, but it cannot honestly be declared fully complete from the evidence currently available in the repository.

The strongest supported conclusion is a **negative identifiability result**: oloid support geometry, rolling constraints and the existing endpoint SU(2) adjoint transport do not determine a unique additional physical SU(2) connection. A connection can be introduced mathematically, but a particular connection requires extra physical structure, a constitutive principle, a variational derivation or independent measurements. Choosing an arbitrary connection or fitting it to the same trajectory used for validation would not establish a physical law.

The existing literature audit also finds that the current oloid contact geometry, two-contact no-slip reduction, SU(2) adjoint action, geometric phase and connection/holonomy machinery have substantial prior art. The current work is a documented research framework built from established mathematics. No theorem is currently cleared as a genuinely new result.

No specimen measurements, raw trajectory data, calibration files, measured material properties or independent review reports are present in the repository. Those are empirical facts that cannot be supplied by mathematical derivation or generated software. Stage 2 therefore remains **blocked at its physical-evidence gate**, not completed.

## 2. Results consolidated in Stage 2

### 2.1 Contact and mechanics model separation

The repository distinguishes:
- the regularized finite-site compliant contact ODE;
- the finite-contact frictionless Newton-restitution impact map;
- the reduced ideal two-contact oloid branch;
- a general rigid unilateral/frictional contact formulation written at the level of contact measures and complementarity concepts.

These are different mathematical models. No existence, uniqueness or convergence result is transferred between them without a proof. In particular, the regularized ODE theorem does not establish well-posedness for general set-valued rigid Coulomb contact or simultaneous frictional impacts.

### 2.2 Conditional energy statements

The hybrid-contact note records:
- non-positive tangential contact power for the stated maximum-dissipation Coulomb law;
- the single-contact Newton-restitution kinetic-energy identity for restitution e in [0,1].

These are conditional statements for their specified models. They do not solve the general multi-contact impact selection problem and do not validate a physical specimen.

### 2.3 Internal-state transport and connection selection

The current baseline
\[
\dot X=[\Omega(t),X],\qquad X(t)=U(t)X(0)U(t)^\dagger
\]
is standard unitary-conjugation transport. Its state depends on the endpoint lift through conjugation, and the central sign of an SU(2) lift acts trivially. It does not provide independent memory of the detailed contact path.

A candidate path-sensitive model may be written conditionally as
\[
\dot U=-A_q(\dot q)U,\qquad X=UX_0U^\dagger,
\]
with an su(2)-valued connection A and curvature
\[
F_A=dA+A\wedge A.
\]
This is standard connection theory. It is not a specimen-derived SABNAM law.

### 2.4 Connection underdetermination proposition

Let P to Q be a fixed principal SU(2) bundle. If A is a connection and a is an ad(P)-valued one-form, then A+a is also a connection. Thus the space of connections on the fixed bundle is affine, not a singleton.

The oloid support geometry and ideal contact constraints do not, by themselves, specify an additional ad(P)-valued one-form. Therefore they cannot select a unique connection, curvature or holonomy prediction.

**Interpretation:** this is a standard differential-geometric underdetermination result applied to the SABNAM modelling question. It is useful as a no-arbitrary-coupling rule, but it is not claimed as a new theorem in differential geometry.

### 2.5 Novelty assessment

The targeted audit identifies direct prior work on:
- the analytic development and rolling of the oloid;
- the oloid's horizontal-plane no-slip kinematics and contact trajectories;
- SU(2) to SO(3), Pauli matrices and adjoint actions;
- geometric phases and reconstruction connections in mechanics;
- rigid-body contact and Coulomb friction formulations.

The branch-specific contact-axis zero-winding calculation is mathematically explicit but is a result about a published oloid branch and standard winding-number theory. Its novelty is not established. The current matrix transport and its conditional connection extension are standard constructions.

**Decision:** no genuinely new theorem has passed independent novelty review. The manuscript must not claim one.

## 3. Physical specimen and data status

No actual specimen has been characterized in this repository. The following inputs are missing:

| Required evidence | Current state | Why it matters |
|---|---|---|
| Generating radius and manufacturing tolerance | Missing | Fixes the specimen geometry |
| Body type and mass distribution | Missing | Chooses the correct inertia model |
| Mass and centre of mass | Missing | Sets Newton–Euler parameters |
| Inertia tensor with uncertainty | Missing | Determines rotational response |
| Material and surface properties | Missing | Needed for constitutive contact model |
| Static/kinetic friction measurements | Missing | Constrains admissible traction |
| Contact patch/segment observations | Missing | Determines whether finite-site or distributed traction is appropriate |
| Calibrated 3-D trajectories | Missing | Needed for motion comparison |
| Raw marker tracks and calibration files | Missing | Needed to audit reconstruction uncertainty |
| Held-out validation runs | Missing | Needed to prevent calibration/validation leakage |

No parameter is to be labelled measured until its method, value, unit, uncertainty, date and provenance are recorded.

### Required input bundle

Use the templates in experiments/stage2/:
- specimen_metadata_template.yaml
- trajectory_template.csv
- README.md

Keep raw observations immutable. Store processed trajectories separately and record every filtering/reconstruction parameter. At least one complete run must be held out from model fitting.

## 4. Traction-law decision

The existing finite-site regularized law is a numerical reference law. It is not a calibrated constitutive law for an actual oloid.

A specimen-specific traction law cannot be selected from shape geometry alone. The next physical work must determine:
1. whether contact is point-like, segment-like or distributed at the measurement scale;
2. the material and surface pair;
3. normal compliance and damping;
4. static and kinetic friction and their uncertainty;
5. whether rate, pressure, temperature or wear dependence is material.

Only then can a candidate constitutive model be calibrated on training runs and evaluated on held-out trajectories. If the available measurements cannot identify the law, report an equivalence class or non-identifiability rather than overfit.

## 5. Experimental validation protocol

The existing research/EXPERIMENTAL_VALIDATION_PROTOCOL.md remains the protocol authority. The minimum experiment must include:
- a documented specimen and support surface;
- calibrated synchronized 3-D tracking with at least four non-coplanar body-fixed markers;
- surveyed plane frame and scale reference;
- measured initial conditions;
- measured mass, centre of mass and inertia;
- independently measured friction/contact properties;
- repeated runs at multiple initial conditions;
- held-out runs not used for parameter fitting;
- uncertainty propagation and residual reporting;
- raw data, calibration artefacts, analysis scripts and exact software commit.

Compare centre-of-mass position, orientation geodesic error, angular velocity, support gap, contact slip, force/torque balance where measurable, and energy balance. Report uncertainty intervals and failed runs.

No experimental claim is authorized until these data are supplied and analysed.

## 6. Independent review requirements

Before Stage 2 can pass its final gate:
- an independent mechanics reviewer must inspect the model assumptions and contact law;
- an independent mathematician must inspect every proposed theorem and proof;
- a novelty reviewer must compare the exact theorem statement with the relevant rolling, geometric mechanics, contact and connection literature;
- the experimental analysis must be reproducible from raw data and must include held-out validation.

A self-audit, generated proof text, internal test suite or passing CI does not substitute for independent review.

## 7. Stage 2 gate matrix

| Gate | Required evidence | Status |
|---|---|---|
| S2-A — Literature and prior-art map | Targeted sources and explicit novelty boundaries | Preliminary audit documented; systematic review still required |
| S2-B — Specimen characterization | Measured geometry, mass, COM, inertia, material and uncertainty | **Blocked: no specimen dataset** |
| S2-C — Traction law | Identifiable and calibrated constitutive law | **Blocked: no contact measurements** |
| S2-D — Physical internal coupling | Derived connection tied to an observable physical principle | **Not established; geometry alone underdetermines it** |
| S2-E — Theorem and novelty | Complete proof and independent novelty review | **No new theorem cleared** |
| S2-F — Physical validation | Held-out experiment and uncertainty analysis | **Blocked: no experimental data** |
| S2-G — Publication package | Claims, code, data and independent review aligned | Draft exists; not submission-ready as a novel validated theory |

**Stage decision:** Stage 2 theoretical assessment is consolidated. The full Stage 2 gate is not passed. Do not activate Stage 3 as an implementation/release stage until the user supplies specimen data and independent review is obtained, or explicitly records a decision to pursue a purely mathematical project without physical validation.

## 8. What would change this decision

The next required action is to provide:
1. specimen photographs and construction description;
2. generating radius, mass and body type;
3. measured centre of mass and inertia or sufficient geometry/density data to compute them;
4. material and support-surface information;
5. friction/contact measurements;
6. calibrated trajectory data and calibration metadata.

If no physical specimen or experiment is available, SABNAM can continue as a mathematical/computational study, but its Stage 2 title and claims must be narrowed accordingly. A purely mathematical track can investigate a precisely stated new theorem; it cannot be called experimental or physically validated.

## 9. Publication-integrity statement

SABNAM currently provides:
- an oloid geometric and reduced-kinematic reference model;
- established SU(2)/SO(3) matrix transport;
- a model-specific compliant-contact well-posedness result;
- a scoped frictionless impact reference solver;
- conditional energy and connection-underdetermination results;
- reproducible code and internal tests.

It does not currently provide:
- a specimen-calibrated physical traction law;
- a validated general rigid frictional hybrid solver;
- a physically derived unique SU(2) connection;
- an independently reviewed novel theorem;
- independent experimental validation;
- a cryptographic construction or hardness proof.

This distinction is mandatory for any Zenodo archive, preprint, journal submission or public description.
