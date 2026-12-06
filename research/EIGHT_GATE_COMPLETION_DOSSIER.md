# SABNAM — Completion Dossier and Eight-Gate Research Programme

> **Historical research specification — superseded for active planning on 2026-12-06.** This document contains former physical/specimen validation gates. They are retired and explicitly out of scope. The active requirements are in [COMPUTATIONAL_ONLY_SCOPE.md](COMPUTATIONAL_ONLY_SCOPE.md) and [ROADMAP.md](../ROADMAP.md). Retain this dossier only as historical record; do not use it to block current completion.

**Author:** Md Safarujjaman  
**Project:** Spatial Algebra and Bidirectional Nonlinear Analytical Mechanics  
**Branch:** Alpha  
**Baseline commit:** e51b48e6906a0f23ea2c2a3912d0aa66c5acd1d9  
**Date:** 2026-12-05  
**Status:** Research specification and proof-obligation register; not a claim that the eight gates are closed

## Abstract

This dossier consolidates the remaining requirements for a mechanically complete, physically grounded and independently defensible SABNAM theory. It distinguishes analytic derivation, software verification, external numerical benchmarking, physical measurement, mathematical novelty review and cryptographic security. The current repository provides an oloid support-geometry model, exact point/segment no-slip kinematics, reduced Lagrangian models, instantaneous reaction diagnostics, standard SU(2) conjugation transport, and conditional contact-energy results. It does not yet provide a general hybrid impact solver, a global well-posedness theorem for a specified multi-contact dry-friction law, measured specimen constitutive data, a uniquely selected physical SU(2) connection, independent experimental validation, an independently reviewed novel theorem, or a cryptographic hardness reduction. These are separate research gates and cannot be inferred from passing CI.

## 1. Scope and evidence rules

SABNAM uses four evidence classes:

- **A — analytic:** derivation with stated hypotheses and a checkable proof.
- **N — numerical:** reproducible software tests, convergence studies and benchmark comparisons.
- **P — physical:** measurements on a documented specimen, with uncertainty and held-out validation.
- **I — independent:** external mathematical, mechanics, novelty or cryptographic review.

A claim may be described as complete only at the evidence level required by that claim. Unit tests do not establish physical validity; a proof for a regularized model does not establish a theorem for set-valued Coulomb friction; and a literature search does not establish universal novelty.

## 2. Eight research gates

### Gate 1 — Fully functioning hybrid contact and impact solver

**Current status: OPEN.** The existing package has reduced two-contact dynamics and instantaneous reaction/friction diagnostics. It does not implement a time-evolving general 3D unilateral contact problem with contact activation/deactivation, stick/slip transitions, simultaneous impacts and post-impact mode selection.

A complete solver must define, without ambiguity:

1. Configuration and velocity variables, body/world frame conventions, inertia about the centre of mass, and gravity.
2. The signed gap functions g_i(q), contact Jacobians J_i(q), and their derivatives for every contact candidate.
3. The normal complementarity law, for example g_i >= 0, lambda_{n,i} >= 0, g_i lambda_{n,i}=0 in persistent rigid contact.
4. The tangential law. For dry Coulomb friction, specify the set-valued graph at zero slip, not only the sliding formula.
5. An impact law and a selection rule for simultaneous impacts. A coefficient of restitution alone does not always select a unique multi-contact impulse.
6. Mode transition handling, event localization, constraint stabilization, solver tolerances, energy accounting and failure reporting.
7. Benchmarks for one contact, two contacts, grazing contact, simultaneous impacts, stick/slip transitions, and step-size convergence.

**Model decision that must remain explicit:** a compliant regularization (normal penalty/damping and smooth friction) is easier to make into a well-posed ODE, but it is not identical to rigid unilateral Coulomb contact with impulsive impacts. A solver for the former must not be advertised as solving the latter. No regularization parameter or specimen coefficient should be invented.

**Exit evidence:** source implementation, unit and property tests, convergence tests, independent reference cases, and a documented comparison between the chosen constitutive model and the specimen.

### Gate 2 — Global existence and uniqueness for the selected multi-contact friction model

**Current status: OPEN.** There is no theorem for a fully specified multi-contact friction model in the repository.

The theorem must name the exact state space, contact law, impact/reset map, admissible initial states and solution concept. It must state whether uniqueness means:
- unique smooth trajectory between events;
- unique contact forces/impulses;
- unique event times and mode sequence; or
- unique complete hybrid trajectory.

These are not equivalent.

For a regularized compliant model, a possible route is to prove that the resulting first-order vector field is locally Lipschitz and has at most linear growth on the admissible state space. Picard–Lindelöf gives local uniqueness; a growth bound and continuation argument can then give global existence on finite time intervals. This route does **not** prove uniqueness for a set-valued Coulomb differential inclusion or for a rigid multi-impact reset law. For a rigid model, a separate existence/uniqueness analysis is required, and uniqueness may fail without additional selection assumptions.

**Exit evidence:** a complete theorem with every hypothesis, proof, counterexample analysis, and tests of the theorem's stated model. No theorem may silently switch between compliant and rigid contact.

### Gate 3 — Physically justified traction law for the actual oloid specimen

**Current status: BLOCKED BY SPECIMEN DATA.** A geometry-only model does not determine a unique contact pressure or tangential traction distribution.

Required measurements include specimen construction (solid, shell, or disk assembly), mass, centre of mass, inertia tensor, generating radius and tolerances, surface material/roughness, elastic compliance, support material/flatness, and independently measured static/dynamic friction data. If distributed traction is claimed, the model must specify how pressure and shear vary over the active contact region and how that distribution is measured or identified.

A point/segment support face in the ideal convex-hull model is a geometric active set, not proof that a manufactured compliant specimen carries a uniform line load. The actual contact patch can depend on deformation, surface finish and load.

**Exit evidence:** a constitutive law selected from measurements or a clearly justified material model, parameter uncertainty, independent parameter estimation, and held-out trajectory/force validation. Until then, the law is a modelling hypothesis, not a specimen fact.

### Gate 4 — Uniquely derived, physically meaningful internal SU(2) connection

**Current status: OPEN; UNDERDETERMINED BY CURRENT DATA.**

The conditional transport framework is
\[
\dot U=-A_q(\dot q)U,\qquad X=UX_0U^\dagger,
\]
where A is an su(2)-valued connection one-form. Its curvature is
\[
F_A=dA+A\wedge A.
\]
This formalism permits path-dependent holonomy, but it does not select A.

A physical derivation must identify:
- the internal degree of freedom represented by SU(2);
- the experimentally observable quantity transported by U;
- the symmetry group and its action on the physical state;
- the coupling energy, action principle, constitutive relation or microscopic mechanism;
- the map from measured contact variables to the connection coefficients;
- gauge covariance and frame covariance;
- boundary/initial conditions and parameter identification;
- a prediction that differs from standard rigid-body and geometric-phase models.

The affine-space fact that connections on a fixed principal bundle differ by adjoint-valued one-forms explains why geometry and bundle choice alone do not select a unique connection. Adding an arbitrary contact-dependent term would be curve fitting, not derivation.

**Exit evidence:** derivation from a stated physical principle, uniqueness under stated assumptions (or a proof that only a gauge-equivalence class is determined), independent measurable predictions, and comparison with standard geometric mechanics and holonomy.

### Gate 5 — Independent physical validation

**Current status: OPEN; NO EXPERIMENTAL DATA IN REPOSITORY.**

The existing experimental validation protocol is a protocol only. It requires a calibrated 3D trajectory, body-fixed markers, specimen metadata, independently measured inertia and friction, support-plane calibration, uncertainty budget, raw data, exact software commit and held-out runs.

Validation must compare measured centre-of-mass position, orientation, angular velocity, contact gaps, slip velocity, forces where available, and energy balance. Numerical parameters must be frozen before held-out testing. Any contact-mode transition outside the model's domain must be reported as model failure, not hidden by extrapolation.

**Exit evidence:** raw and processed datasets, calibration and uncertainty files, reproducible scripts, preregistered/frozen parameters, repeated runs, and held-out quantitative agreement.

### Gate 6 — A genuinely new theorem that survives independent novelty review

**Current status: OPEN; NO NOVELTY-CLEARED THEOREM.**

The current support-face classification and segment no-slip reduction are useful, but oloid rolling and its contact kinematics have prior literature. The SU(2) adjoint action, unitary conjugation invariants, winding number as a degree, and affine structure of the space of connections are established mathematics. They must not be advertised as newly invented.

A candidate theorem must be stated with:
1. exact definitions and hypotheses;
2. a complete proof;
3. a minimal counterexample search and boundary-case analysis;
4. relation to named results in geometric mechanics, convex analysis, Lie theory and nonsmooth dynamics;
5. a clear statement of what is new relative to each closest prior result;
6. an independent review by researchers not involved in the project.

The theorem should be discovered from a physically or geometrically meaningful question, not manufactured by adding arbitrary terms to force novelty.

**Exit evidence:** public prior-art map, independent written novelty assessment, proof review, and a manuscript whose claims survive requested corrections.

### Gate 7 — Cryptographic hardness proof

**Current status: NOT DEFINED.** The current continuous, reversible matrix transport is not a cryptographic primitive. A known path gives an explicit inverse. Complex numbers, geometric complexity, path dependence, chaos, large state spaces, and reversibility do not by themselves imply one-wayness or post-quantum security.

A future cryptographic proposal must define a finite bit-level problem indexed by a security parameter, a precise input distribution, public and secret data, correctness, adversarial success event, and classical/quantum resource bounds. It then needs a reduction to a well-studied hard problem or a defensible new assumption, concrete parameter estimates, cryptanalysis and implementation review. Floating-point physical trajectories cannot be treated as cryptographic keys without a canonical finite encoding and full error/failure analysis.

No encryption, key exchange or signature scheme should be deployed from the current SABNAM equations. Compare any future proposal against standardized post-quantum constructions before considering use.

**Exit evidence:** formal security definition, reduction or explicit assumption, quantum attack analysis, parameter selection, constant-time and side-channel review, independent cryptanalysis, and protocol-level security analysis.

### Gate 8 — Publication and release integrity

**Current status: PARTIAL.** The repository contains a manuscript draft, references, a release checklist and Zenodo metadata. The README must remain a faithful scientific summary, not marketing copy. Version tags and DOI metadata must point to the exact reviewed snapshot. No DOI should be invented and no pre-alpha branch should be described as peer reviewed.

**Exit evidence:** stable source snapshot, reproducible build/tests, complete attribution, accurate abstract and claims, archival DOI, and a publication venue's independent review.

## 3. Current established mathematical baseline

The following are the current reference equations, not claims of new mathematics.

### 3.1 Oloid geometry

\[
C_1=\{(x,y,0):x^2+(y+R/2)^2=R^2\},
\]
\[
C_2=\{(0,y,z):(y-R/2)^2+z^2=R^2\},
\qquad B=\operatorname{conv}(C_1\cup C_2).
\]

For q=(q_x,q_y,q_z), the minimum support function is
\[
h_B^-(q)=\min\left\{-\frac R2q_y-R\sqrt{q_x^2+q_y^2},\;
\frac R2q_y-R\sqrt{q_y^2+q_z^2}\right\}.
\]
For plane normal n and pose (R,p), the signed gap is
\[
g(R,p;n)=n\cdot p+h_B^-(R^Tn).
\]

### 3.2 Segment-contact no-slip condition

For a spatial twist (omega_s,v_s) and segment endpoints x_0,x_1, no slip at every point of the segment is equivalent to
\[
\omega_s\times(x_1-x_0)=0,
\qquad v_s=-\omega_s\times x_0.
\]
This is a kinematic compatibility condition, not a force law.

### 3.3 Baseline matrix transport

\[
\dot X=-\frac{i}{2}[\omega_s\cdot\sigma,X],
\qquad X(t)=U(t)X(0)U(t)^\dagger.
\]
This is the standard SU(2) adjoint/conjugation transport. Its endpoint dependence is the reason it cannot, by itself, encode arbitrary independent contact history.

## 4. Required repository discipline

- Keep all research work on Alpha unless a release branch is deliberately created.
- Every model change must update its equation document, implementation traceability, examples and tests.
- Every theorem must include assumptions and a proof or a clearly marked conjecture.
- Every measured parameter must identify its source, unit, uncertainty and specimen.
- Keep the two-thin-lamina and homogeneous-solid mass models separate.
- Do not call a compliant regularization “rigid Coulomb impact”.
- Do not label a literature reproduction “novel”.
- Do not claim physical validation without data.
- Do not claim post-quantum security without a formal reduction and independent cryptanalysis.
- Keep README, manuscript, research status and release checklist synchronized.

## 5. Current decision

The current SABNAM foundation is a documented mathematical and computational reference model. The eight gates above remain open to the extent specified. The next defensible engineering action is to select one contact constitutive model explicitly and implement it with a complete verification suite; the next defensible experimental action is to characterize the actual specimen. The SU(2) connection and cryptographic problem must follow from those foundations, not be inserted by assumption.


## 6. Step 10 — Implemented compliant finite-site contact model

**Implementation:** `src/sabnam/compliant_contact.py`  
**Tests:** `tests/test_compliant_contact.py`  
**Example:** `examples/compliant_contact_3d.py`  
**Mathematical note:** `research/REGULARIZED_CONTACT_MODEL_AND_WELLPOSEDNESS.md`

A 3-D rigid-body ODE with multiple body-fixed contact samples and multiple fixed support planes is now implemented. The selected law uses a unilateral penetration penalty, normal damping activated continuously by penetration, and a regularized Coulomb-like sliding traction. Quaternion orientation, translational motion, body angular velocity, contact forces, contact torques, kinetic energy and penalty energy are integrated/reported.

A global existence-and-uniqueness theorem is proved for this specific regularized finite-site ODE. Its proof uses local Lipschitz continuity, quaternion norm preservation, a linear-growth estimate and Gronwall continuation. A contact-power calculation establishes non-increase of the continuous model's total mechanical-plus-penalty energy in the absence of other applied loads.

**Important scope restriction:** this is not a rigid unilateral complementarity solver. It has no impulsive reset law and no exact set-valued static-friction branch. Its regularized friction is an approximate sliding law. It is not calibrated to the actual oloid specimen. The model-specific theorem does not establish uniqueness for rigid Coulomb multi-impact dynamics.

Updated gate status:

| Gate | Updated status |
|---|---|
| General hybrid contact/impact solver | Partial: compliant ODE implemented; rigid impact/event solver remains open |
| Global existence and uniqueness | Proved for the selected regularized finite-site ODE; rigid set-valued model remains open |
| Actual specimen traction law | Blocked by specimen characterization and measurements |
| Unique physically derived SU(2) connection | Open; no physical selection principle supplied |
| Independent physical validation | Open; no specimen dataset supplied |
| Novel theorem independently reviewed | Open; the ODE theorem uses standard existence/continuation methods and is not claimed novel |
| Cryptographic hardness proof | Not defined; no cryptographic primitive |
| Reviewed archival/publication release | Partial |

The example parameters are illustrative numerical inputs only. They are not measured material constants or a proposed calibration for the manufactured specimen.


## 7. Step 1 extension — adaptive integration and rigid normal impact

**Adaptive implementation:** src/sabnam/integration.py  
**Rigid impact implementation:** src/sabnam/rigid_impact.py  
**Tests:** tests/test_integration.py; tests/test_rigid_impact.py  
**Examples:** examples/adaptive_compliant_contact.py; examples/rigid_simultaneous_impact.py  
**Completion note:** research/STEP_1_MECHANICS_COMPLETION.md

The compliant ODE now has an RK4 step-doubling adaptive integrator and a fixed-step N/2N/4N refinement diagnostic. The tests include analytic free fall and smooth-case observed order. This does not provide event localization for rigid impacts.

A separate finite-contact frictionless simultaneous Newton-impact resolver forms the Delassus matrix and solves the normal-impulse LCP by exhaustive active-set enumeration, limited to 16 contacts. Its kinetic-energy inequality is proved in the completion note. Full-row-rank contact Jacobians give a unique impulse vector; redundant contacts can admit multiple impulse vectors, and the implementation uses a documented lexicographic tie-break.

**Updated mechanics gate:** partial, with compliant continuous contact, adaptive error control and frictionless instantaneous normal impacts implemented. Frictional impulses, exact set-valued static friction, persistent rigid contact, stick/slip transitions, event localization, non-Zeno analysis and scalable general impact selection remain open. Independent solver benchmarking and physical validation remain open.

The software milestone must not be described as a complete rigid Coulomb hybrid solver or as specimen-validated mechanics.
