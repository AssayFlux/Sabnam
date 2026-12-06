# SABNAM Masterplan

> **Controlling scope decision (2026-12-06):** SABNAM is a mathematical and computational research project. Physical specimen validation is explicitly out of scope. The former three-stage plan and all specimen/experiment requirements below are historical planning material and are superseded by [ROADMAP.md](ROADMAP.md) and [research/COMPUTATIONAL_ONLY_SCOPE.md](research/COMPUTATIONAL_ONLY_SCOPE.md). Do not treat old physical-validation gates as active requirements.

**Full name:** Spatial Algebra and Bidirectional Nonlinear Analytical Mechanics  
**Project:** AssayFlux/Sabnam  
**Researcher:** Md Safarujjaman  
**Version:** 1.7 — contact-reduced geometric–algebraic theory  
**Status:** Formal reference theory documented; novelty and physical reachability remain open

## 1. Mission

Investigate whether oloid-inspired spatial geometry can be meaningfully coupled to an internal algebraic state, and whether the resulting transformations yield mathematically interesting properties not already covered by existing theory.

Novelty, usefulness and cryptographic relevance are research questions, not assumptions.

## 2. North-star question

Can we define a precise geometric–algebraic system, derive its transformations from justified assumptions, and prove a property that is both useful and genuinely distinguishable from established mathematics?

## 3. Scope and non-goals

**In scope:** oloid geometry and kinematics; rigid-body pose; complex vector spaces and matrix algebras; group actions; continuous dynamics; contact constraints; invariants; reversibility; reproducible computation; mathematical proof and literature comparison.

**Not established and not claimed:** a new branch of mathematics; an original algebra; a new oloid rolling law; a new invariant; cryptographic hardness; quantum resistance; unbreakability.

## 4. Research principles

1. Define domains, variables, units, constraints and assumptions before equations.
2. Compare candidate constructions with known mathematics before novelty claims.
3. Distinguish definitions, conjectures, numerical observations and proofs.
4. Version equations, code, parameters and experiment instructions.
5. Preserve counterexamples and negative results.
6. Do not infer cryptographic hardness from reversibility.
7. Seek independent review before strong claims or deployment.

## 5. Three-step mathematical construction

The three steps below form a complete **reference construction**. They do not, by themselves, establish a new mathematical theory.

### Step 1 — State space

For a fixed reference body \(B\) and integer \(m\geq1\), the initial candidate space is

\[
\mathcal M_m=SE(3)\times\mathbb C^m.
\]

Here \(T=(R,p)\in SE(3)\) is a rigid-body pose and \(z\in\mathbb C^m\) is an internal vector. The real dimension is \(6+2m\). The oloid reference body is the convex hull of two congruent circles in perpendicular planes, as specified in the Step 1 document.

**Status:** proposed modelling definition using established mathematics; no novelty claim.

**Deliverable:** [Step 1 — Mathematical State Space](research/MATHEMATICAL_STEP_1_STATE_SPACE.md).

### Step 2 — Internal algebra and spatial action

Specialize the internal factor to

\[
\mathcal A=M_2(\mathbb C)\cong\mathbb C^4.
\]

The working space becomes

\[
\mathcal M_{\mathrm{alg}}=SE(3)\times M_2(\mathbb C),
\qquad \dim_{\mathbb R}=14.
\]

For \(R\in SO(3)\), choose either lift \(U_R\in SU(2)\) under the standard double cover and define

\[
\alpha_R(X)=U_RXU_R^\dagger.
\]

In Pauli coordinates \(X=aI_2+\sigma(w)\), the action is \((a,w)\mapsto(a,Rw)\). Translation acts trivially in this reference model.

**Status:** standard matrix algebra and representation theory used as a modelling baseline; no new algebra or theorem claimed.

**Deliverable:** [Step 2 — Internal Algebra and Spatial Action](research/MATHEMATICAL_STEP_2_ALGEBRA_AND_ACTION.md).

### Step 3 — Time-dependent dynamics, reversibility and invariant audit

For a differentiable pose path \(T(t)\), define the spatial twist

\[
\widehat{\xi}_s=\dot T T^{-1}
=\begin{pmatrix}\widehat{\omega_s}&v_s\0&0\end{pmatrix},
\qquad \dot T=\widehat{\xi}_sT.
\]

Lift \(R(t)\) to \(U(t)\in SU(2)\), with

\[
\Omega=\dot U U^\dagger=-\frac{i}{2}\omega_s\cdot\sigma.
\]

Define the co-moving internal matrix \(Y=U^\dagger XU\). Differentiation gives the transport identity

\[
\dot X-[\Omega,X]=U\dot YU^\dagger.
\]

The baseline choice \(\dot Y=0\) yields

\[
\boxed{
\dot T=\widehat{\xi}_sT,\qquad
\dot X=-\frac{i}{2}[\omega_s\cdot\sigma,X].
}
\]

In Pauli coordinates, \(\dot a=0\) and \(\dot w=\omega_s\times w\). For a prescribed path, the solution is unitary conjugation and has an explicit inverse. Trace, determinant, spectrum and Frobenius norm are preserved.

For a fixed plane with normal \(n\), non-penetration and contact define a contact set \(C_t\). Ideal no-slip requires zero instantaneous velocity for each material point in that contact set:

\[
v_s+\omega_s\times(Rb+p)=0,\qquad b\in C_t.
\]

The exact contact geometry must be handled carefully, especially if the contact is a curve or segment. Kuleshov et al. (2011) already analyzed oloid rolling on a horizontal plane and reported integrable no-slip constraints; SABNAM must reproduce and compare with that work.

**Status:** complete reference derivation and standard consequences; no original SABNAM evolution law, invariant or oloid-specific coupling claimed.

**Deliverable:** [Step 3 — Dynamics, Reversibility and Invariant Audit](research/MATHEMATICAL_STEP_3_DYNAMICS_REVERSIBILITY_INVARIANTS.md).

## 6. Current scientific conclusion

The three-step reference construction is documented. Its principal equations follow from standard rigid-body kinematics and unitary conjugation. It is a valid mathematical baseline, but it is not yet the original mathematical contribution the project ultimately seeks.

In particular:
- the chosen matrix action erases the sign distinction between the two \(SU(2)\) lifts;
- transport around a closed orientation loop returns the matrix to its original value;
- the standard spectral invariants are not new SABNAM invariants;
- the pose path is prescribed, not derived from a complete oloid mechanical model;
- no cryptographic hardness result follows.

## 7. Next research phase — novelty investigation

### WP1 — Literature audit
Build an annotated comparison of oloid rolling, geometric mechanics, \(SE(3)\) kinematics, Lie group actions, associated bundles, matrix differential equations, Lax/ispectral flows, connections and holonomy.

**Exit gate:** identify which parts of the reference construction are known and state a precise unresolved question.

### WP2 — Reproduce oloid rolling geometry
Use primary sources to recover the oloid contact set, contact curves, and no-slip constraints. Reproduce a published kinematic result before modifying it.

**Exit gate:** validated equations, conventions, assumptions and reproducible numerical checks.

### WP3 — Search for a justified coupling
Investigate whether contact geometry can induce an internal-state law that is not simply standard co-rotation. A proposed law must be derived from a stated geometric or physical principle, not selected only because it looks complicated.

**Exit gate:** precise definition, examples, counterexample search and comparison with known mathematical constructions.

### WP4 — Theorem and counterexample programme
State each conjecture precisely. Prove it or record a counterexample. Determine whether a claimed invariant is independent of the standard trace, determinant, spectrum and norm invariants.

**Exit gate:** proof or transparent refutation, plus independent mathematical review.

### WP5 — Computational validation
Implement only after the mathematical definitions are stable. Compare analytic and numerical solutions, test reverse-path recovery, quantify integration error and track invariant drift.

**Exit gate:** reproducible tests and documented limitations.

### WP6 — Publication
Prepare a research paper only when a specific contribution is supported by proof or defensible computational evidence and related work has been fully compared.

### WP7 — Optional cryptographic research
This is conditional and separate from the current mathematical baseline. It requires a precisely defined computational problem, threat model, defensible hardness argument, analysis of classical and quantum algorithms, and independent cryptanalysis. Do not use experimental mathematics to protect real data.

## 8. Milestones

| Milestone | Evidence |
|---|---|
| M0 — Governance | Masterplan, North Star and notebook |
| M1 — State space | Step 1 formal specification |
| M2 — Algebra/action | Step 2 formal specification |
| M3 — Reference dynamics | Step 3 derivation and inverse |
| M4 — Literature map | Annotated sources and gap statement |
| M5 — Oloid kinematics | Reproduced contact and rolling constraints |
| M6 — Candidate coupling | Precisely defined, justified model |
| M7 — Mathematical result | Proof, counterexample or known-result comparison |
| M8 — Manuscript | Audited research paper |
| M9 — Software release | Tested package and release review |
| M10 — Application review | Independent assessment of any proposed application |

Milestones are evidence gates, not calendar promises. A document being written does not mean its scientific claims have passed independent review.

## 9. Repository map

- NORTH_STAR.md — mission and scientific direction.
- MASTERPLAN.md — staged research plan and status.
- research/RESEARCH_NOTEBOOK.md — chronological research record.
- research/MATHEMATICAL_STEP_1_STATE_SPACE.md — state-space definition.
- research/MATHEMATICAL_STEP_2_ALGEBRA_AND_ACTION.md — internal algebra and rotation action.
- research/MATHEMATICAL_STEP_3_DYNAMICS_REVERSIBILITY_INVARIANTS.md — time-dependent reference model.
- paper/SABNAM_preliminary_research_note.md — evolving concept note.
- src/sabnam/ and tests/ — current reference Python implementation and tests.

## 10. Definition of success

SABNAM succeeds scientifically by producing precise definitions, correct proofs, reproducible results and a transparent account of what is established and what is genuinely new. Complicated equations, large codebases and unsupported security claims are not success criteria.


## 11. Documentation and audit records

The public-facing and research documentation has been expanded to make the current scope and novelty boundary explicit:

- research/WORKED_EXAMPLES_AND_PURPOSE.md — worked scalar, matrix-transport and contact-kinematics examples; intended uses and implementation limits.
- research/LITERATURE_AND_NOVELTY_AUDIT.md — targeted public literature review and comparison with established oloid geometry, representation theory, rigid-body kinematics and isospectral flows.
- research/REPOSITORY_AUDIT_2026-12-05.md — repository metadata, software scope, test coverage, CI observation, mathematical consistency and release-readiness findings.
- research/IMPLEMENTATION_TRACEABILITY.md — maps documented equations to the current package API and automated tests, and lists the tests required for future implementations.
- research/RESEARCH_NOTEBOOK.md, Entry 004 — dated record of the audit and resulting research decisions.

The README is intentionally a plain project overview without embedded hyperlinks or code examples. It explains the research question, current three-step reference construction, software scope and non-claims.

These audit records are preliminary. The next scientific milestone remains reproduction of published oloid contact geometry and no-slip kinematics, followed by a precise novelty question.


## 12. Step 4 — Contact-complete kinematic closure (Alpha branch, 2026-12-05)

The working Alpha branch now includes an analytic exposed-face classification for the defined oloid convex hull, a necessary-and-sufficient no-slip condition for segment contact, and reproductions of published contact-point parameterization and ground-plane trajectory formulas.

For a nonzero support direction, the active exposed face is a point or segment. A full generating circle cannot be the active minimum for this body: when one circle's projected direction vanishes, the other circle has a strictly lower support value. For a segment with endpoints x0 and x1, no-slip across the entire segment is equivalent to
\[
\omega_s\times(x_1-x_0)=0,
\qquad v_s=-\omega_s\times x_0.
\]
The point-contact case fixes v_s from its single contact point. The resulting instantaneous pose derivative can drive the standard SU(2) matrix transport along a caller-prescribed admissible angular-velocity path.

**Status:** Implemented and tested as ideal rigid-body kinematics. Reduced one-coordinate gravity-driven Lagrangians now exist for both a two-thin-lamina assembly and a uniform-density solid convex-hull oloid. The solid inertia is reproduced from Huisman (2026). The code reconstructs a 3D pose trajectory and computes instantaneous two-contact reactions/minimum friction demand along the reduced branch. It still lacks hybrid contact transitions, impacts and independent experimental validation; no novelty claim is made.

**New software:** `src/sabnam/rolling.py` (support-face constraints, contact parameterization and published contact trajectories).  
**Tests:** `tests/test_rolling_constraints.py`.

### Remaining scientific gates

1. Reproduce Kuleshov et al. (2011) and Dirnböck–Stachel (1997) rolling/contact results equation by equation, with matching conventions and a benchmark.
2. Decide and document a physically justified mass/inertia, force, gravity and contact-reaction model before deriving force-driven dynamics.
3. Derive and validate a constrained dynamics solver only after the mechanical assumptions are fixed.
4. Investigate whether a nontrivial internal-state coupling follows from the exact contact path beyond standard co-rotation.
5. Prove a genuinely new result or document a counterexample; obtain independent review.

The kinematic closure, Newton–Euler baseline and two reduced mass-model equations advance the mechanics baseline, but do not satisfy the full 3D contact-dynamics, novelty or cryptographic milestones.


## 13. Step 5 — Contact-reduced geometric–algebraic theory

The Alpha branch now consolidates the model in research/SABNAM_CONTACT_REDUCED_THEORY.md.

### Proved for the stated model
1. Segment-contact no-slip is equivalent to angular velocity parallel to the contact segment and the translation component fixed by one endpoint.
2. Since the segment lies in the support plane, angular velocity is tangent to that plane and the spatial linear twist component is normal to it.
3. Standard SU(2) conjugation depends only on endpoint orientation; it cannot retain the detailed contact history.
4. A closed, nondegenerate planar contact-axis loop has an integer winding number invariant under homotopies through such loops.
5. Every closed contact-axis path within the published Kuleshov horizontal-plane branch has winding zero, proved from the strict bound (D_y\ge7R\sqrt3/9).

### Implemented
- contact-axis winding estimator with validation of closure, planarity and ambiguous sampling;
- tests for positive, negative, multiple and zero winding;
- examples for an instantaneous segment-contact twist, a synthetic winding loop and the published oloid zero-winding cycle;
- Mermaid diagrams of the geometry-to-state dependency and state-memory boundary.

### Scientific boundary
The segment-twist result is a direct consequence of standard rigid-body kinematics and known oloid segment contact. The winding number is the standard degree of a circle map. The zero-winding classification is a derived corollary of Kuleshov's published trajectory equations, not a new contact trajectory law. The synthetic winding example is not a physically realized oloid trajectory.

### Next research gate
Determine the physically reachable contact-axis loops under the complete oloid rolling equations, including contact-mode transitions. Compare the resulting winding/reachability classification with Kuleshov et al. (2011), Dirnböck–Stachel (1997), and the broader theory of geometric mechanics. Only a theorem not reducible to those results can support a mathematical novelty claim.


## 14. Alpha validation and milestone status — 2026-12-05

The published-kinematics reproduction work package now has explicit tests for the Kuleshov contact parameterization, the constant \(AB=\sqrt3R\) segment, the ground-plane contact trace A derivative, the exact A-to-B vector relation, and both-contact no-slip/support-plane constraints in the reconstructed 3D pose. A step-refinement test checks 3D pose convergence and quaternion normalization. The runnable validation example is examples/published_kinematics_validation.py.

The ENOC 2011 Figure 3 qualitative generalized-speed observation is now recorded as a comparison target. Its public PDF does not provide a machine-readable data set or complete inertia/initial-condition metadata. The reduced integrator now crosses the former square-root boundary on the signed continuation of the same two-contact segment branch, but it does not solve a different contact mode or establish reaction feasibility on the extended path. Therefore no quantitative full-cycle waveform reproduction or independent dynamic validation is claimed.

The formal evidence ladder and exit gates are in research/VALIDATION_AND_MILESTONE_GATES.md. The physical measurement procedure and raw-data schema are in research/EXPERIMENTAL_VALIDATION_PROTOCOL.md.

### Current gate table

| Gate | Status | Evidence / blocker |
|---|---|---|
| Published contact geometry | Implemented | Source equations and regression tests |
| Reduced thin-lamina / solid models | Implemented | Declared assumptions, derivations, RK4 tests |
| 3D pose on original and signed two-contact branches | Implemented | Both-contact no-slip/gap checks and refinement |
| Instantaneous reaction/friction diagnostic | Implemented | Wrench closure and minimum-friction calculation |
| Reaction feasibility across signed branch / unilateral hybrid solver | Open | Extended normal-load and friction feasibility plus complementarity/impact model still required |
| Quantitative ENOC Figure 3 comparison | Open | Missing parameter table/data and complete-cycle contact continuation |
| Independent physical experiment | Open | No specimen metadata or measured trajectory data supplied |
| New mathematical theorem | Open | No novelty claim established; independent review absent |
| Cryptographic security | Not started | No finite hard problem or security reduction |

A source-code/CI milestone is complete only for the exact commit whose workflow has passed. Experimental, independent benchmark, novelty and cryptographic gates cannot be marked complete by software tests.


## 15. Mathematical manuscript draft — 2026-12-05

A full manuscript draft is now available at `paper/SABNAM_mathematical_manuscript_draft.md`. It consolidates the support-face classification, exact segment no-slip proposition, endpoint-factorization limitation of standard matrix conjugation, contact-axis winding definition, reduced Lagrangian scope, computational evidence levels and prior-work references.

**Status:** draft completed as an auditable mathematical/computational exposition. It is not yet a novelty-cleared original research article. The propositions are presented with proofs and explicit attribution, but their relationship to the established oloid rolling literature must be checked by an independent specialist. The manuscript deliberately does not claim a new mathematical discipline, a new physical rolling law, experimental validation or cryptographic security.

**Publication gate:** before journal submission, complete the equation-by-equation comparison with primary sources, check every derivation and reference independently, decide whether a genuinely new theorem can be established, and obtain external review. If no distinct new result survives that process, describe the manuscript as an expository/computational or software note rather than an original mathematical research article.


The manuscript-specific gate list is maintained in `paper/PUBLICATION_READINESS_CHECKLIST.md`. It distinguishes completed draft-level work from tasks requiring independent mathematical review, source-level novelty comparison, validated hybrid mechanics, and external experimental or benchmark data.


## 16. Step 6 — Signed continuation of the two-contact support branch

The endpoint-regularized coordinate is now extended to all real \(\chi\) using the signed support component
\[
q_3(\chi)=\sqrt3\cos\chi
\]
rather than the nonnegative square root \(\sqrt{1+2\cos\theta}\). With
\[
\sin(\theta/2)=\frac{\sqrt3}{2}\sin\chi,
\]
the physical parameter \(\theta\) reverses at \(\chi=(2k+1)\pi/2\), while the support normal, both contact endpoints and the contact axis continue continuously onto the other signed sheet.

### Derived and implemented
- Explicit signed support normal and both contact endpoints for all real \(\chi\).
- Exact contact-segment length \(\sqrt3R\) and equal support value at both endpoints.
- Finite angular velocity in the \(\chi\)-coordinate.
- Positive metric \(g(\chi)=\sqrt{A(\theta)}|\theta_\chi|\) and reduced equations
  \[
  \dot\chi=u/g,\qquad \dot u=-V_\theta\theta_\chi/g.
  \]
- RK4 reduced trajectory across the former endpoint.
- Quaternion/COM pose reconstruction through the signed continuation, recording both support gaps and both material no-slip residuals.

### Validation
The new test module checks the signed support face, segment length, two-sided endpoint continuity, finite metric and RHS, reduced energy and refinement, 3D support gaps, both no-slip residuals, quaternion normalization and pose refinement. The new runnable example covers both thin-lamina and homogeneous-solid models.

### Scientific interpretation
This is a continuation of the **same segment-contact support face** across two signed sheets. It is not a point-contact transition. The reduced Lagrangian and kinematic reconstruction are now continuous through this chart edge under the stated ideal constraints. This does not establish unilateral reaction feasibility across every extended trajectory and does not provide impact, complementarity or stick-slip laws.

### Updated gate status
| Gate | Status |
|---|---|
| Published contact geometry | Implemented/reproduced |
| Reduced models on original branch | Implemented |
| Signed two-contact endpoint continuation | Implemented; latest-head CI passed 163 tests across Python 3.10–3.13 (run 47535608074) |
| Extended 3D pose, no-slip and sampled reaction diagnostics | Implemented for both mass models; latest-head 163-test CI passed (run 47535608074) |
| Pointwise reaction/friction diagnostic on extended sheets | Implemented and tested, including negative-normal counterexample |
| Exact pointwise unilateral speed interval | Implemented for both mass models; affine-in-gravity/quadratic-in-speed tests pass |
| Global unilateral feasibility/contact persistence across extended sheets | Open |
| Point-contact or other hybrid mode transitions | Open |
| Full unilateral complementarity and impact solver | Open |
| Quantitative independent benchmark | Open |
| Physical experiment | Open |
| Novel theorem and independent review | Open |

The next mechanics task is to track the exact pointwise unilateral speed interval along complete extended trajectories and compare the required Coulomb coefficient with measured material friction. The present solver checks selected states and wrench closure; it does not yet enforce continuous unilateral contact or integrate impacts/stick-slip. Only after that should we introduce other contact modes or impacts.


## 17. Step 7 — Full signed contact-axis turning result

The signed contact frame admits an exact ground-plane angular turning density
\[
\rho(\chi)=
n_b\cdot(\hat d_b\times\hat d_{b,\chi})
=\frac{2(3\sin^2\chi-2)}{3\sin^2\chi-4}
=2-\frac{4}{4-3\sin^2\chi}.
\]
For any no-slip pose lift, the world contact axis has the same turning density because the body angular velocity is parallel to the contact axis. Over a full \(2\pi\) signed chart cycle,
\[
\int_0^{2\pi}\rho(\chi)\,d\chi
=4\pi-4\pi=0,
\]
so the world contact-axis loop is closed and has winding zero. Because the support normal is fixed and the body contact frame returns, the body orientation also returns in SO(3); the SU(2) lift sign is a separate π_1(SO(3)) question.

**Status:** derived proposition with analytic proof; implementation in oloid_extended_contact_axis_turning_density; tests compare against finite differences and full-cycle quadrature. The code/test commit `6b89b91b56d77a660c5582bf37ae1d07fe0b4bca` passed 153 tests across Python 3.10–3.13, all examples, and distribution/Twine validation (CI run 47534383925).

**Interpretation:** this is a branch-specific kinematic result, not a new general topological invariant. It does not establish physical reachability for all initial states; the signed-branch reaction solver includes a negative-normal counterexample. Compare this result with the earlier zero-winding proof for the published Kuleshov one-cycle branch and with the literature on rolling constraints and geometric phase before any novelty claim.


## 18. Step 8 — Hybrid contact formulation and connection-selection theorem

A formal model note has been added at
\`research/HYBRID_CONTACT_AND_COUPLING_COMPLETION.md\` and incorporated into
the mathematical manuscript.

### Derived results
- Unilateral support gap and active contact set are stated for the rigid body.
- Segment contact is represented by a distributed traction measure; resultant
  force and moment are obtained by integration over the support face.
- Maximum-dissipation Coulomb friction is formulated, including its
  set-valued sticking branch.
- **Proposition:** during persistent contact, if normal contact velocity is
  zero and the tangential traction follows maximum dissipation, contact power
  is non-positive.
- **Proposition:** a single frictionless Newton impact with restitution
  \(e\in[0,1]\) loses or preserves normal impact kinetic energy according to
  \(-\tfrac12m_{\rm eff}(1-e^2)(v_n^-)^2\).
- **Theorem:** geometry and contact constraints alone do not select a unique
  SU(2) connection on a fixed bundle; the space of connections is affine and
  an additional selection principle is necessary.

### Explicitly not completed
- A general time-dependent complementarity solver.
- A physically justified segment traction constitutive law for the actual
  specimen.
- Multi-contact impact selection and frictional impact reset maps.
- Global existence/uniqueness or non-Zeno theorem for the hybrid oloid.
- A unique connection derived from a physical or variational principle.
- Independent numerical benchmark or physical experiment.

### Gate decision
This step completes the **formal specification and the stated conditional
proofs**, not the full physical hybrid mechanics. The next valid research
step is to select and justify a concrete contact constitutive model, then
prove/characterize its solution properties and implement event-driven
numerics. The internal SU(2) connection remains underdetermined until a
selection principle is supplied. No cryptographic claim is permitted.


## 19. Step 9 — Eight-gate completion dossier and Vancouver README

The research status has been consolidated in
research/EIGHT_GATE_COMPLETION_DOSSIER.md. The repository README has been
rewritten as a scientific paper-style summary with a structured abstract,
methods, results, limitations, conclusion and numbered Vancouver references.

This is a documentation and research-governance milestone. It does **not**
close the eight scientific gates. The current status remains:

| Gate | Status |
|---|---|
| General hybrid contact/impact solver | Open |
| Global existence and uniqueness for a fully specified multi-contact friction model | Open |
| Measured traction law for the actual specimen | Blocked by specimen characterization |
| Unique physically derived SU(2) connection | Open; current data underdetermine it |
| Independent physical validation | Open; no specimen dataset in repository |
| Novel theorem cleared by independent review | Open |
| Cryptographic hardness proof | Not defined; no cryptographic primitive |
| Reviewed archival/publication release | Partial |

The dossier defines the model distinctions and evidence required for each
gate. A compliant regularization must not be confused with rigid Coulomb
impact; a theorem for one model must not be generalized to another. No
cryptographic or post-quantum claim is permitted without a finite problem
definition, a defensible hardness argument and independent cryptanalysis.

The next mechanics implementation must begin only after the contact law,
impact selection rule, state variables and solution concept are fixed. The
actual specimen's construction and measured parameters must be recorded
before calling any traction law specimen-specific.


## 20. Step 10 — Compliant 3-D multi-contact ODE and well-posedness

Added the finite-site compliant model, tests, demonstration and proof note:

- `src/sabnam/compliant_contact.py`
- `tests/test_compliant_contact.py`
- `examples/compliant_contact_3d.py`
- `research/REGULARIZED_CONTACT_MODEL_AND_WELLPOSEDNESS.md`

The selected constitutive law is explicit: normal penalty plus penetration-activated damping and regularized sliding friction. A global existence-and-uniqueness theorem is established for this exact ODE, with a dissipation identity. The proof does not transfer to rigid set-valued Coulomb contact or simultaneous impulsive impacts.

This closes the global well-posedness gate **only for the regularized compliant model**. The general hybrid impact solver remains partial. The specimen traction law, unique physical SU(2) connection, independent experiment, independently reviewed novelty claim and cryptographic hardness proof remain open for the evidence and physical inputs specified in the eight-gate dossier.


## 21. Step 1 — Adaptive numerical engine and rigid normal-impact reference solver

Implemented on Alpha:

- `src/sabnam/integration.py`: RK4 step-doubling adaptive integration with absolute/relative tolerances, accepted/rejected-step statistics and a bounded controller.
- `compliant_contact_refinement_study`: N/2N/4N final-state refinement diagnostic with observed-order estimate.
- `src/sabnam/rigid_impact.py`: finite-contact frictionless Newton-restitution simultaneous impact LCP using the Delassus matrix and deterministic active-set enumeration (maximum 16 contacts).
- Tests for analytic free fall, adaptive contact, quaternion normalization, impact restitution, simultaneous orthogonal contacts, redundant contacts and off-centre angular impulse.
- Worked examples and CI execution for the new solvers.
- Mathematical completion note and manuscript/README updates.

The impact energy identity is proved for the implemented normal-only law. Full-row-rank contact Jacobians give a positive-definite Delassus matrix and a unique impulse solution. Redundant contact rows may produce non-unique impulses; the implementation documents its lexicographic tie-break.

**Step 1 status:** software-defined compliant contact and a limited rigid frictionless impact map are implemented. Full rigid hybrid mechanics remains open: frictional impacts, persistent rigid contact, exact static friction, stick/slip transitions, event localization and a scalable general solver are not implemented. Independent solver benchmarking and specimen experiments remain open and are not claimed complete.

See [research/STEP_1_MECHANICS_COMPLETION.md](research/STEP_1_MECHANICS_COMPLETION.md) for equations, proof, verification matrix and limitations.


---

## 11. Three-stage execution plan (canonical)

The programme is now governed by [ROADMAP.md](ROADMAP.md), which is the single canonical execution plan.

1. **Stage 1 — Mathematical and Computational Foundation:** complete and verify the mechanics models, numerical reliability, independent solver checks, proofs scoped to exact models, and synchronized documentation. This is the active stage.
2. **Stage 2 — Original Theory and Physical Validation:** characterize the actual specimen, calibrate a justified traction law, derive any physical internal connection from an explicit principle, validate against independent measurements, and submit any proposed theorem to independent novelty/proof review.
3. **Stage 3 — Security Research and Release:** only if a finite SABNAM-derived computational problem has a defensible hardness basis, define a cryptographic construction, formal classical/quantum threat model, security argument, attack analysis and independent cryptanalysis.

The stages are evidence-gated. A software implementation does not by itself establish a theorem; a theorem does not establish physical validity; and geometry, complex numbers, SU(2) transport or reversibility do not establish cryptographic hardness. The detailed tasks, exit criteria, documentation rules and current status are maintained in ROADMAP.md.


### Stage 1 close-out update — 2026-12-05

The internal software/documentation reference-foundation scope has been closed with the additional analytic impact oracle, scale-covariance and quaternion-invariance tests. Stage 2 is the next active programme. The close-out does not claim a general rigid frictional hybrid solver, external multi-contact solver review, specimen calibration, independent physical validation, novelty clearance or cryptographic security. The current adjudication and exact evidence are maintained in ROADMAP.md and research/STEP_1_MECHANICS_COMPLETION.md.


### Stage 2 evidence decision — 2026-12-05

The Stage 2 theoretical assessment is consolidated in `research/STAGE_2_COMPLETION_DOSSIER.md`. The connection-selection question has a negative identifiability answer under the current inputs: geometry/contact constraints do not select a unique additional SU(2) connection. The existing matrix transport is standard endpoint-factorized adjoint transport. No theorem has passed independent novelty review.

Physical characterization, traction calibration and held-out validation are blocked because no specimen measurements or experimental dataset are present. The project must not claim a physically justified unique coupling or experimental validation. Stage 2 remains active but blocked at its physical-evidence gate; see `experiments/stage2/` for empty intake templates.
