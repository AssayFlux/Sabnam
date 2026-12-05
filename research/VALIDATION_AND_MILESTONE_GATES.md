# SABNAM — Validation Evidence and Milestone Gates

**Branch:** Alpha  
**Date:** 2026-12-05  
**Purpose:** Define what has actually been reproduced, numerically checked, independently validated, and what remains blocked.

## 1. Evidence levels

SABNAM uses four separate evidence levels. A result at one level must not be described as a result at a higher level.

| Level | Meaning | Current status |
|---|---|---|
| E1 — analytic reproduction | Formulae agree with a cited source under the same conventions | Contact-point geometry and contact segment |
| E2 — numerical consistency | Internal equations, constraints and convergence checks agree | Reduced Lagrangians, reconstructed 3D pose, instantaneous reaction balance |
| E3 — independent benchmark | Output agrees quantitatively with independent published numerical data under matched parameters | Not achieved |
| E4 — experiment | Measured physical trajectories, forces and contact/friction parameters agree | Not achieved |

A unit test is E2 evidence unless its expected value is an independently sourced analytic result, in which case it can support E1. Neither test coverage nor CI success establishes E3 or E4.

## 2. Published geometry benchmark

Kuleshov, Hubbard, Peterson and Gede (2011) define the oloid using two equal-radius, equal-mass disks and derive the relation between their two contact parameters, the constant contact-segment length \(AB=\sqrt3R\), the support plane, and the ground-plane contact traces. The journal article gives the contact-point trajectory equations in pp. 830–834. The ENOC 2011 conference paper also describes the qualitative change in generalized-speed waveform with initial speed.

SABNAM reproduces the contact-point parameterization and ground-plane traces in `src/sabnam/rolling.py`. The tests check:
- (AB=sqrt3R) over a sample of the published parameter interval;
- the derivative of contact trace A against the paper's tangent/arc-length relation;
- the exact vector relation from A to B using the paper's (alpha+gamma) formula;
- both contact-point no-slip residuals in the reconstructed 3D pose;
- support-plane gaps at both contacts for both mass models.

These are analytic/numerical reproduction checks, not a proof of priority or a physical experiment.

**Source:** Kuleshov et al., “Motion of the oloid on the horizontal plane,” *Russian Journal of Nonlinear Dynamics* 7(4), 825–835 (2011), DOI 10.20537/nd1104006. Open PDF: https://nd.ics.org.ru/upload/iblock/ce1/ND_2011_v7_n4_06.pdf.

## 3. What the ENOC generalized-speed figure does and does not provide

The ENOC 2011 conference paper's Figure 3 reports normalized generalized-speed waveforms for a range of initial speeds. Its accompanying text describes a qualitative change: lower initial speeds initially decrease, higher initial speeds initially rise, and the waveform changes from two large speed minima to four smaller minima over the plotted cycle.

The source does not provide a machine-readable trajectory dataset, a table of the plotted initial conditions, a fully specified inertia tensor, or a reproducible numerical parameter file. The journal article focuses on contact kinematics and does not supply those missing dynamic data. Therefore:
- the Figure 3 qualitative observation is a valid target for a later qualitative comparison;
- a quantitative pointwise error against a digitized plot would have significant extraction uncertainty;
- the reduced integrator covers the signed two-segment support branch, but cannot reproduce a full physical cycle through distinct point-contact/free-flight transitions;
- no claim that SABNAM reproduces the Figure 3 waveform is currently justified.

The next comparison must first establish the authors' precise generalized coordinate, mass/inertia assumptions, initial conditions, time normalization, and contact continuation. If those cannot be recovered, the report must label any comparison as qualitative and parameter-uncertain.

**Source:** Kuleshov et al., “Motion of the Oloid-toy,” ENOC 2011, Figure 3. Public conference PDF: https://istina.fnkcrr.ru/download/9649068/1uYAqh%3AwJXo4KRDp1SghqmJAA6senpAi1HbTWGC91raWUhBqMo/.

## 4. Mass models and attribution

Two different idealizations are implemented and must remain separate:

1. **Two equal-mass thin laminae:** a disk-assembly model with the parallel-axis inertia tensor derived in `research/SABNAM_OLOID_REDUCED_LAGRANGIAN.md`.
2. **Uniform-density solid convex hull:** the exact principal inertia is reproduced from Huisman (2026), arXiv:2603.15145, using complete elliptic integrals.

The Kuleshov geometry paper's statement that the body consists of two equal-mass disks does not by itself fully specify thickness, density distribution, or the inertia tensor used in the ENOC numerical simulation. Thus the thin-lamina inertia is a declared modelling assumption, not a verified reconstruction of the conference simulation's mass model.

The homogeneous-solid inertia is prior art. SABNAM credits Huisman and makes no claim to have discovered the tensor.

## 5. Current mechanics implementation boundary

The current package contains:
- reduced one-coordinate Lagrangian acceleration for each declared mass model;
- fixed-step RK4 integration on the original open branch and on an extended signed two-contact chart;
- quaternion and centre-of-mass pose reconstruction through the signed chart endpoints;
- recorded two-contact support gaps and no-slip residuals on the extended pose trajectory;
- instantaneous two-contact reaction reconstruction on both the original theta branch and the signed chi branch, with analytic angular acceleration, a one-parameter self-stress split and a minimum Coulomb-friction demand diagnostic;
- a finite positive reduced metric, its analytic derivative, signed support-normal/contact-point continuation, and exact pointwise unilateral normal-load speed intervals across the signed chart.

These are not a general force-driven 3D contact solver. The extended chart continues the same two-segment support face onto its signed sheet; it does not switch to point contact. The code does not yet integrate a complementarity problem with unilateral gaps, contact activation/deactivation, impacts, slip/stick switching, or a distributed segment traction law. The continuation is explicit and tested at the kinematic/reduced-Lagrangian level. A regular instantaneous reaction/friction diagnostic evaluates selected states on the signed branch; tests check analytic metric derivatives, force/moment closure and its scalar friction minimizer against an independent 1001-point grid. The normal reactions are exactly affine in gravity and quadratic in arc speed at fixed chi, so the code now computes the pointwise speed interval for nonnegative endpoint loads. This does not prove continuous contact persistence or establish a measured friction bound over every extended trajectory.

## 6. Current automated validation

The Alpha CI suite is intended to verify:
- published contact-segment length and contact-trajectory identities;
- reduced-inertia derivatives against finite differences;
- energy-drift reduction under RK4 refinement;
- wrench force and moment closure for the instantaneous two-point reaction split;
- positive normal reactions in tested states;
- independent 1001-point grid check of the instantaneous scalar self-stress friction minimizer for both mass models;
- support-plane gap and both contact-point no-slip residuals in the reconstructed pose;
- finite endpoint-chart metric and right-hand side;
- Python 3.10–3.13 compatibility, examples, and package build/distribution metadata.

The CI result and exact test count must be read from the latest workflow run for the exact Alpha head SHA. A passing run is software evidence only.

## 7. Required next milestones and exit gates

### M1 — Reproduce published contact geometry
**Exit gate:** tests cover the source's parameter relation, contact segment, support plane and ground traces; derivation and source page references are documented.

**Status:** implemented; CI must confirm latest head.

### M2 — Verify reconstructed 3D no-slip pose
**Exit gate:** both contacts remain on the plane and have zero material velocity over the trajectory; quaternion norm remains one; errors decrease under time-step refinement.

**Status:** both-contact no-slip/gap checks, quaternion normalization and endpoint pose refinement tests are implemented. This is internal numerical verification on the open branch, not physical validation.

### M3 — Reconcile the reduced Lagrangian with the ENOC dynamics
**Exit gate:** exact mass/inertia and initial-condition assumptions are recovered, or uncertainty is explicitly bounded; a complete-cycle model is compared to Figure 3 and the waveform transition is assessed.

**Status:** blocked by missing source parameter metadata and missing post-boundary contact continuation. Do not call this complete.

### M4 — Close unilateral contact and friction transitions
**Exit gate:** a mathematically specified hybrid/contact-complementarity model handles positive gap, positive normal force, complementarity, Coulomb friction, impacts and transition reset maps; independent convergence tests pass.

**Status:** partially advanced. The square-root endpoint has been resolved as a signed continuation of the same two-contact segment branch. The extended reduced Lagrangian and reconstructed pose pass tests for support-face equality, contact gaps, both no-slip residuals, energy and refinement. A regular instantaneous reaction/friction diagnostic now evaluates selected states on the signed branch; tests check analytic metric derivatives, force/moment closure and its scalar friction minimizer against an independent 1001-point grid. This is not a point-contact mode switch. A zero-gravity nonzero-speed test also yields a negative normal reaction, demonstrating that not every kinematic continuation is physically feasible with unilateral contact. There is still no time-dependent complementarity, impact or stick-slip solver, and positive sampled reactions do not prove contact persistence between samples or for all initial conditions.

### M5 — Independent numerical/experimental validation
**Exit gate:** a reproducible independent simulation or measured trajectory with known mass properties, contact/friction parameters and uncertainty; report position, orientation, speed, force and energy errors.

**Status:** not achieved. No source dataset or physical measurements are currently included in the repository.

### M6 — Novel mathematical contribution
**Exit gate:** a precise theorem/model not reducible to established rigid-body mechanics, representation theory, matrix conjugation, standard connections or known oloid results; complete literature search, proof/counterexample analysis and independent review.

**Status:** open. Current mathematical building blocks are standard or explicitly attributed.

### M7 — Cryptographic application
**Exit gate:** a defined finite problem, security parameter, threat model, reduction or defensible hardness argument, constant-time implementation and independent cryptanalysis.

**Status:** not started. The current project must not be used for real cryptographic protection.

## 8. Stop conditions and integrity rules

- Never invent missing experimental data, initial conditions or source inertia.
- Never infer physical contact feasibility solely from a positive normal reaction at a few sampled states.
- Never equate finite coordinate equations with a valid contact-mode transition.
- Never call a reduced kinematic reconstruction a full Newton–Euler simulation.
- Never call numerical reversibility or an invariant a cryptographic hardness result.
- If an exit gate cannot be met from available evidence, report the exact blocker and preserve the result as an open milestone.

## 9. Additional contemporary context

Flapper et al., “Settling dynamics of an oloid,” *Journal of Fluid Mechanics* (published online 30 November 2026), studies an oloid settling in a fluid with fluid–body coupling and numerical immersed-boundary methods. It is useful contemporary context for fluid-coupled oloid dynamics, but it is not a dry rigid-body oloid rolling-on-a-plane benchmark and must not be used as if it validated this model.

Reference: https://doi.org/10.1017/jfm.2026.10.103


### Latest software validation record

On 2026-12-05, commit d0e3e3a02ad19429232b4431ec9b374a4fd6a520 passed 109 tests across Python 3.10, 3.11, 3.12 and 3.13. All worked examples passed, and Python 3.12 built source/wheel distributions and passed Twine validation. The subsequent Alpha commits through this document update are documentation-only. The exact current Alpha head must still be checked in its own workflow before a release.


## 10. Signed-cycle winding result and novelty boundary

The full signed two-contact chart has a derived world contact-axis turning density
\[
\rho(\chi)=2-\frac{4}{4-3\sin^2\chi},
\]
whose integral over \([0,2\pi]\) is zero. The resulting contact-axis loop is closed and has winding zero for any smooth no-slip pose lift of this geometric branch. The implementation is checked against finite-difference derivatives and full-cycle quadrature.

This adds E2 evidence for the signed-branch calculation and an analytic branch-specific proposition. It does not establish a new general topological invariant, physical reachability for all initial states, or priority over existing rolling/geometric-phase literature. The unilateral negative-normal counterexample remains an explicit limit on physical interpretation.


## 11. Hybrid-contact and connection-selection result — 2026-12-05

The formal model and conditional propositions are now specified in
\`research/HYBRID_CONTACT_AND_COUPLING_COMPLETION.md\`.

New mathematical results:
- A distributed normal/tangential contact-traction measure is defined for point or segment contact; its resultant force and moment are integrated over the exposed face.
- Under persistent contact and the maximum-dissipation Coulomb law, the contact power is non-positive. This is a conditional energy proposition, not an existence theorem for the contact reaction.
- For a single frictionless impact with Newton restitution \(e\in[0,1]\), the normal impact kinetic-energy change is \(-\tfrac12m_{\rm eff}(1-e^2)(v_n^-)^2\leq0\).
- The set of connections on a fixed principal SU(2) bundle is affine. Geometry and contact constraints without a connection-selection principle do not determine a unique connection. This is an underdetermination theorem, not a proof that all possible additional couplings are impossible.

Updated status:
- **Hybrid model specification:** formulated.
- **Persistent-contact friction power inequality:** proved under stated assumptions.
- **Single frictionless Newton-impact energy identity:** proved under stated assumptions.
- **General multi-contact existence/uniqueness, impact selection, non-Zeno behaviour, and numerical solver:** open.
- **Unique physically derived SU(2) connection:** open; current geometric data are insufficient to select one.
- **Independent benchmark and experiment:** open.
- **Cryptographic hardness/security:** not started.

The document is a mathematical specification and theorem note. No implementation, physical experiment, or cryptographic primitive is implied by its existence.


## 12. Step 1 numerical engine and rigid normal-impact implementation — 2026-12-05

The Alpha branch now contains:
- adaptive RK4 step-doubling integration for the regularized compliant finite-site ODE;
- an N/2N/4N refinement diagnostic and analytic free-fall regression;
- a finite-contact frictionless simultaneous Newton-restitution impact LCP solver, with an energy inequality and deterministic active-set tie-break for redundant contacts;
- tests and worked examples for the new numerical components.

The exact scope and equations are recorded in research/STEP_1_MECHANICS_COMPLETION.md. The new rigid impact map is instantaneous and normal-only. It does not close the full hybrid-contact gate: frictional impact, persistent rigid contact, exact static friction, stick/slip transitions, event localization and scalable contact selection remain open. Independent solver benchmarking and actual specimen validation are also open.



## 13. Stage 1 gate adjudication — 2026-12-05

Stage 1 is adjudicated against the frozen scope in `ROADMAP.md`: a reproducible mathematical/computational reference foundation. It is not adjudicated as completion of a general rigid Coulomb hybrid solver.

The compliant finite-site ODE supplies the continuous-time regularized-contact reference. The finite-contact frictionless Newton LCP supplies an instantaneous impact reference map. Their equations, energy statements, assumptions and non-transferability are documented separately.

New verification adds:
- randomized single-contact analytic-oracle tests using the effective-mass impulse formula;
- mass/inertia covariance tests over factors from \(10^{-9}\) to \(10^9\);
- quaternion-antipode error regression;
- explicit documentation that adaptive maximum scaled error includes accepted and rejected trial steps.

**Gate status:** internal implementation and documentation scope may be closed when CI passes on the exact commit. External independent solver validation, external proof review and specimen experiment are not satisfied by these tests and remain separate evidence obligations. Persistent rigid Coulomb contact, exact stick/slip and event-driven rigid hybrid simulation are excluded from this Stage 1 baseline and remain future mechanics work; they are not represented as implemented.


## 14. Stage 2 evidence adjudication — 2026-12-05

The Stage 2 research assessment is recorded in `research/STAGE_2_COMPLETION_DOSSIER.md`.

- The current matrix transport is standard unitary-conjugation transport and does not independently encode detailed contact-path history.
- The affine-space property of connections establishes underdetermination: geometry alone does not select a unique extra SU(2) connection.
- The targeted novelty audit is preliminary; no genuinely new theorem has passed independent review.
- No measured specimen, material/contact calibration, raw 3-D trajectory, held-out run or independent review report is present.
- Empty experiment intake templates are provided under `experiments/stage2/`.

**Stage 2 gate:** not passed. A physical traction law, physical internal coupling and experimental validation cannot be inferred from the existing software or generated in the absence of real measurements. The next evidence must come from a characterized specimen and independently reviewable experiment. No Stage 2 completion or novelty claim is authorized.
