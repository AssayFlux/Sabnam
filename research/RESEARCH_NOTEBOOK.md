# SABNAM Research Notebook

This notebook records the evolution of the research. Keep entries chronological; do not erase failed approaches. Add new dated entries rather than rewriting historical observations.

## Entry 000 — Project initiation

**Date:** 2026-12-05  
**Researcher:** Md Safarujjaman  
**Status:** Initial concept

### Origin of the idea
The project began with an interest in the oloid and its continuous rolling motion. The intended mathematical direction combines geometry, complex-valued algebra, continuous transformations and reversibility. A possible later interest is whether a resulting mathematical problem could have computational or cryptographic applications.

### Initial research hypothesis
An oloid-inspired geometric state model may provide a useful setting in which to investigate coupled spatial and complex-valued continuous dynamics, reversible evolution and conserved quantities.

This is a hypothesis for investigation, not an established result.

### Initial mathematical reference
The standard complex differential equation

    dz/dt = i * omega * z

has solution

    z(t) = z(0) * exp(i * omega * t).

For real constant omega, it preserves |z| and can be reversed by evolving for negative time. This is established mathematics and is used as a reference example only.

### Initial questions
1. What is the precise geometric construction and configuration space of the oloid?
2. What equations describe its rolling motion under clearly stated constraints?
3. How should orientation and position be represented?
4. What complex-valued state should be coupled to the geometry?
5. Which properties are invariant under the proposed evolution?
6. Under what conditions does a unique inverse evolution exist?
7. Does the resulting construction reduce to known mathematics?

### Assumptions not yet justified
- That the oloid is the best geometric inspiration for the intended mathematics.
- That coupling complex variables to oloid kinematics will produce a nontrivial new result.
- That any resulting structure will be useful for cryptography.

These assumptions must be tested rather than accepted.

### First action
Complete the annotated literature review and formalize the oloid geometry before proposing a new coupled equation.

---

## Entry 001 — Step 1: Candidate state-space definition

**Date:** 2026-12-05  
**Researcher:** Md Safarujjaman  
**Status:** Proposed definition; not independently validated; no novelty claim

### 1. Question
What is the minimum precise mathematical object that can hold both the spatial pose of the reference body and an internal complex-valued state, without prematurely assuming how they interact?

### 2. Reference geometry
Use body coordinates \((x,y,z)\in\mathbb R^3\) and the unit-radius generating circles

    C1: x^2 + (y + 1/2)^2 = 1, z = 0
    C2: x = 0, (y - 1/2)^2 + z^2 = 1.

The reference solid is

    B = conv(C1 union C2).

The circle planes are perpendicular, and the centres are one unit apart. This is the established oloid construction used as a reference, not a new result. Primary-source verification of the coordinate convention remains an open validation task.

### 3. Spatial pose
Represent a rigid pose by T=(R,p), with

    R in SO(3),  p in R^3,
    SO(3) = {R: R^T R = I, det(R)=1}.

A body point b maps to world coordinates by

    x_world = R b + p.

The pose space is SE(3), with standard composition

    (R1,p1)(R2,p2) = (R1 R2, p1 + R1 p2)

and inverse

    (R,p)^(-1) = (R^T, -R^T p).

These are standard rigid-motion definitions.

### 4. Internal state
For a fixed integer m>=1, choose z in C^m. At this stage C^m is only a complex vector space. No new product, norm, multiplication or physical interpretation is assigned.

Its real dimension is 2m.

### 5. Proposed state-space definition P1.1
Define

    M_m = SE(3) x C^m,
    X = (T,z) in M_m.

The real dimension is

    dim_R(M_m) = 6 + 2m.

For m=1, the candidate configuration/internal-state space has real dimension 8.

This is a proposed modelling definition assembled from standard mathematical ingredients. The product space itself is not claimed to be novel.

### 6. What this definition does not say
- It does not define dynamics or a transformation.
- It does not establish a geometry–algebra coupling.
- It does not establish reversibility or an invariant.
- It does not impose rolling or no-slip constraints.
- It does not represent a full second-order mechanical phase state if velocities or momenta are required.
- It does not establish cryptographic hardness or quantum resistance.

### 7. Validation and counterexample checklist
- Verify the oloid coordinate construction against primary literature.
- Compare the product state with established configuration spaces, product manifolds and state-space models.
- Check coordinate-frame consistency.
- Determine whether C^m is justified or whether a different internal space is needed.
- If rolling is introduced, formulate the contact and velocity constraints separately.
- If second-order mechanics is introduced, extend the state appropriately, for example to a tangent or phase space.

### 8. Conclusion
Step 1 supplies a candidate domain for later research:

    M_m = SE(3) x C^m.

This is a formal starting definition, not a discovery claim. Step 2 must decide whether an additional algebraic structure or a meaningful coupling can be justified.

---

## Entry template

Copy this template for every new research session.

### Entry NNN — [Short title]

**Date:** YYYY-MM-DD  
**Researcher:**  
**Status:** Idea / Definition / Hypothesis / Conjecture / Numerical observation / Proof / Refuted

#### 1. Question
What exact question is being investigated?

#### 2. Existing knowledge
Which known definitions, theorems or papers are relevant? Include citations.

#### 3. Proposed definition or equation
Write every symbol, domain, parameter, unit and assumption.

#### 4. Derivation
Show the reasoning step by step. Do not skip algebraic transformations.

#### 5. Examples
Record hand-worked examples and edge cases.

#### 6. Computational experiment
Record code version, software versions, parameters, random seed and commands.

#### 7. Results
Separate observed numerical behaviour from proven statements.

#### 8. Counterexamples and failure cases
What did not work? What would falsify the conjecture?

#### 9. Conclusion
What is established, what remains uncertain, and what is the next test?

#### 10. References
List sources and the specific claims they support.


---

## Entry 002 — Step 2: Internal matrix algebra and spatial rotation action

**Date:** 2026-12-05  
**Status:** Formal baseline construction from established mathematics; no novelty claim

### Question
Can the internal complex vector be given explicit algebraic operations and a well-defined relationship with spatial orientation?

### Algebra choice
Choose \(\mathcal A=M_2(\mathbb C)\). It is a four-dimensional complex vector space, isomorphic to \(\mathbb C^4\), so this specializes Step 1 to \(m=4\). Use ordinary matrix addition, scalar multiplication, matrix multiplication, identity \(I_2\), and conjugate transpose \(X^\dagger\). Matrix multiplication is associative and generally noncommutative.

### Pauli coordinates and action
Every matrix has a unique expression \(X=aI_2+\sigma(w)\), with \(w\in\mathbb C^3\). For \(R\in SO(3)\), choose either lift \(U_R\in SU(2)\) and define \(\alpha_R(X)=U_RXU_R^\dagger\). The definition is independent of lift sign and acts in Pauli coordinates as \((a,w)\mapsto(a,Rw)\). It obeys \(\alpha_{R_1R_2}=\alpha_{R_1}\circ\alpha_{R_2}\). Translation acts trivially in this reference model.

### Preserved standard structure
Unitary conjugation preserves matrix multiplication, identity, adjoint, trace, determinant, eigenvalues and unitarily invariant norms. These are standard consequences, not new SABNAM invariants.

### Scientific status
The matrix algebra, Pauli basis, SU(2)-SO(3) double cover and conjugation action are established mathematics. No original algebra or theorem is claimed. See [Step 2 specification](MATHEMATICAL_STEP_2_ALGEBRA_AND_ACTION.md).

### Open questions
- Is this representation the best model for the intended geometric research?
- How should oloid contact geometry and rolling constraints enter?
- Should the internal matrix be body-fixed or world-covariant?
- Does a future time-dependent coupling reduce to known representation theory or geometric mechanics?

### Conclusion
The working internal algebra is \(M_2(\mathbb C)\), and the combined state space is \(SE(3)\times M_2(\mathbb C)\), of real dimension 14. Dynamics and any SABNAM-specific mathematical contribution remain for Step 3 and later novelty review.


---

## Entry 003 — Step 3: Time-dependent transport, reversibility and invariant audit

**Date:** 2026-12-05  
**Status:** Derived reference model using established mathematics; no novelty claim

### 1. Question

How can the Step 2 orientation action be extended along a time-dependent pose path, and what can be proved about reversibility and preserved quantities?

### 2. Pose evolution

For \(T(t)\in SE(3)\), define the spatial twist by

    Tdot T^{-1} = [ omega_hat  v ; 0  0 ] = xi_hat_s.

Thus \(Tdot=xi_hat_s T\), with \(\dot R=\widehat\omega_sR\) and \(\dot p=\omega_s\times p+v_s\). This is the spatial-twist convention.

### 3. Lift and internal transport

Lift \(R(t)\) to \(U(t)\in SU(2)\), choosing the Pauli convention

    Udot = Omega U,
    Omega = Udot U† = -(i/2) omega_s · sigma.

Define the co-moving matrix \(Y=U† X U\). Differentiating \(X=UYU†\) gives

    Xdot = [Omega, X] + U Ydot U†.

For the reference choice \(Ydot=0\),

    Xdot = [Omega, X] = -(i/2)[omega_s · sigma, X].

In Pauli coordinates \(X=aI+sigma(w)\), this is

    adot = 0,    wdot = omega_s × w.

### 4. Reversibility

For \(Q(t1,t0)=U(t1)U(t0)†\),

    X(t1) = Q X(t0) Q†,
    X(t0) = Q† X(t1) Q.

Thus the internal transport is bijective for a prescribed pose path. This is the standard inverse of unitary conjugation, not a new reversibility theorem for oloid motion.

### 5. Invariant audit

The baseline transport preserves trace, determinant, eigenvalues, characteristic polynomial, singular values and Frobenius norm. These follow from unitary similarity and are not new SABNAM invariants. A nonzero co-moving evolution would require a separate proof of any conservation claim.

### 6. Rolling constraint boundary

For a fixed plane with unit normal \(n\), non-penetration requires \(n·(Rb+p)\geq0\) for all body points and contact requires a nonempty set \(C_t\) where equality holds. A material contact point has velocity \(\omega_s×(Rb+p)+v_s\). Ideal no-slip requires this velocity to vanish for each point in the contact set. The oloid's actual contact set and reduced equations must be checked against Kuleshov et al. (2011), who already studied its horizontal-plane motion and integrable no-slip constraints.

### 7. Scientific conclusion

The three-step reference construction is now specified. Its dynamics and invariants are standard mathematics. No original SABNAM theorem, new invariant, or cryptographic hardness result has been established. The next research phase is to reproduce known oloid rolling kinematics and investigate whether a rigorously motivated contact-dependent coupling yields a genuinely new result.

See [Step 3 specification](MATHEMATICAL_STEP_3_DYNAMICS_REVERSIBILITY_INVARIANTS.md) for the full derivation, proof, assumptions, limitations, verification plan and references.


---

## Entry 004 — Repository, documentation and literature audit

**Date:** 2026-12-05  
**Branch:** main  
**Author:** Md Safarujjaman  
**Status:** Targeted audit completed; broader literature review remains open

### 1. Purpose

Audit the public repository for mathematical consistency, documentation accuracy, software/documentation alignment, reproducibility and novelty boundaries. Improve the front page so a new reader can understand what SABNAM studies, how the reference model works, what the current software implements and what remains research.

### 2. Repository findings

- The early repository audit recorded the provisional package metadata as MIT-licensed at that historical point. This finding is superseded by the 2026-12-06 All Rights Reserved policy in the current root LICENSE and RIGHTS_AND_REUSE.md; current pyproject.toml uses License :: Other/Proprietary License. The package/import name and version remain sabnam / 0.1.0.
- The current public API exports the scalar complex-rotation function and its inverse.
- The observed test module contains five tests for the closed form, magnitude preservation, inverse recovery, negative-time evolution and non-finite parameters.
- The GitHub Actions workflow is configured for Python 3.10–3.13 and distribution building on Python 3.12.
- The workflow run associated with the audited main-branch commit completed successfully.
- Matrix transport, oloid geometry and physical rolling are documented mathematically but are not implemented in the Python package.

### 3. Literature findings

The targeted source review identified prior work on:
- oloid geometry and explicit rolling development (Dirnböck and Stachel, 1997);
- horizontal-plane oloid motion and integrable no-slip constraints (Kuleshov, Hubbard, Peterson and Gede, 2011);
- designed rolling bodies and prescribed pathways (Sobolev et al., 2023);
- the SU(2)-SO(3) adjoint representation;
- SE(3) spatial twists and rigid-body point velocities;
- commutator/Lax equations and isospectral matrix flows.

The Step 3 commutator evolution is a standard unitary-conjugation/isospectral flow. Its inverse and spectral invariants are established consequences, not original SABNAM discoveries.

This search is preliminary, not exhaustive. No claim of comprehensive prior-art clearance is made.

### 4. Documentation decisions

The README was rewritten to:
- explain the research question and three-step construction;
- distinguish author-led research framing from established mathematics;
- explain the current software scope;
- state non-goals and novelty boundaries;
- provide a repository map without embedded hyperlinks or code examples.

New documents:
- WORKED_EXAMPLES_AND_PURPOSE.md
- LITERATURE_AND_NOVELTY_AUDIT.md
- REPOSITORY_AUDIT_2026-12-05.md
- IMPLEMENTATION_TRACEABILITY.md

The research plan and preliminary note were reconciled with the current three-step reference construction.

### 5. Worked examples

A scalar example uses \(z_0=3+4i\), \(\omega=2\) rad/s and \(t=0.25\) s, giving \(z(t)\approx0.7150+4.9486i\), with magnitude 5 and inverse recovery.

A matrix example rotates \(X_0=\sigma_1\) by a prescribed 0.5-radian rotation, giving \(X_1=\cos(0.5)\sigma_1+\sin(0.5)\sigma_2\). This is a standard analytic transport example, not a physical oloid trajectory or package execution.

A contact example records the standard no-slip velocity condition for material points in the actual contact set. It does not determine the mechanical path.

### 6. Current conclusion

The repository now explains the three-step reference model and its limits more clearly. The current work is a coherent research formulation using established mathematics. An original oloid-dependent coupling or theorem has not yet been established.

### 7. Next research action

Reproduce the published oloid contact geometry and no-slip kinematics, with consistent frame conventions and numerical checks. Only then formulate a candidate contact-dependent internal transport law and compare it with known mechanics, connection/holonomy theory and matrix flows.


---

## Entry 004 — Contact-reduced theory and path topology

**Date:** 2026-12-05  
**Researcher:** Md Safarujjaman  
**Status:** Proved model-level propositions; physical reachability and novelty open

### Question
What does the exact segment-contact constraint imply for the spatial twist, and can the present internal matrix state record contact history?

### Segment-contact reduction
Let (x_0,x_1) be the endpoints of a nonzero contact segment in a plane with unit normal (n), and let (d=x_1-x_0). The no-slip equations at both endpoints are

    v + omega x x0 = 0
    v + omega x x1 = 0

Subtracting yields

    omega x d = 0

so (omega=nu*d_hat), and (v=-nu*d_hat x x0). Since (x_0,d) lie in the support plane, (omega) is tangent to that plane and (v) is parallel to its normal. The residual is affine along the segment, so endpoint satisfaction is sufficient for the whole segment.

This is a direct consequence of rigid-body kinematics and the known two-point contact mode; no novelty claim is made.

### Internal-state limitation
The matrix state obeys the standard SU(2) conjugation law. It is determined by the endpoint orientation. If the orientation closes, the matrix returns to its initial value. Thus this state does not store contact-path history.

### Candidate path descriptor
For a closed nondegenerate contact-axis loop in the support plane, define

    W = (1 / 2pi) integral n dot (d_hat x d_hat_dot) dt.

This is the degree/winding number of a circle map, an established topological invariant applied to the contact axis. The sampled estimator is implemented in rolling.py and tested. The example is synthetic and is not evidence that the physical oloid can realize nonzero winding.

### Evidence added
- research/SABNAM_CONTACT_REDUCED_THEORY.md
- docs/SABNAM_MATHEMATICAL_ARCHITECTURE.md
- examples/segment_contact_twist.py
- examples/contact_axis_winding.py
- examples/published_contact_axis.py
- tests/test_contact_topology.py

### New result derived from the published trajectory
Let D=B-A be the ground-plane contact segment. Subtracting the published coordinates gives D_y=(R*sqrt(3)/9)*(7+2*sec^2(theta/2)-8*sin^2(theta/2)). With u=sin^2(theta/2) in [0,3/4], this scalar factor has minimum 7 at u=1/2. Therefore D_y>=7R*sqrt(3)/9>0. The contact-axis loop over the full published parameter interval stays in an open semicircle and has winding zero. This is a derived consequence of Kuleshov et al.'s published formulas, not a new contact trajectory law.

### Open falsifiable question
Classify the winding numbers reachable by other actual ideal no-slip oloid trajectories, including different initial conditions and point/segment transitions. If only a trivial class is reachable, document the no-go theorem. Compare with Kuleshov et al. (2011), who already analyze oloid rolling and report integrable no-slip constraints.


## Entry 005 — Signed contact-sheet continuation and unilateral feasibility (2026-12-05)

### Question

Does the finite endpoint coordinate merely hide a singularity, or can the same exposed two-contact support segment be continued through the former square-root boundary with a smooth signed geometry?

### Derivation

Use
\[
\sin(\theta/2)=\frac{\sqrt3}{2}\sin\chi,\qquad q_3=\sqrt3\cos\chi.
\]
The signed support normal and second contact point depend on \(q_3\), not \(|q_3|\). Direct substitution gives equal support values for both contact endpoints and the invariant segment length \(\sqrt3R\) for all real \(\chi\). The physical parameter \(\theta\) reverses at \(\chi=(2k+1)\pi/2\), while the signed contact geometry is continuous.

The body angular velocity becomes
\[
\omega_b=\frac{\sqrt3}{2\sqrt{1-\frac34\sin^2\chi}}\dot\chi\,\hat d,
\]
which is finite at the former endpoint. The positive metric is
\[
g(\chi)=\sqrt{A(\theta)}|\theta_\chi|
=\frac{\sqrt M R\sqrt{-P(c)}}{8D^{3/2}},
\quad c=1-\frac32\sin^2\chi,\quad D=1-\frac34\sin^2\chi.
\]
The \(\sqrt M\) scaling was explicitly checked against the underlying kinetic energy \(A\propto MR^2\). An earlier draft of the endpoint limit used \(M R\); that was corrected to \(\sqrt M R\) and regression-tested at multiple masses.

### Computational result

The Alpha implementation now reconstructs reduced dynamics and 3D pose through the signed sheets, records both contact gaps/no-slip residuals, and evaluates pointwise two-contact normal reactions and Coulomb demand. The code uses an analytic derivative of \(g\) and a body-frame angular-acceleration expression.

The CI run for code/test commit \`53543fb22bbed54f4af3e2c01e6263754936b7ee\` passed 151 tests across Python 3.10–3.13, all worked examples, and source/wheel build plus Twine validation. The low-speed gravity-driven example retained positive sampled normal loads in both mass models. A zero-gravity, nonzero-speed test trajectory produced a negative normal reaction at one contact.

### Scientific interpretation

The signed extension is a continuation of the same segment-contact support face, not a point-contact mode switch. The negative-normal example is important: a kinematically admissible no-slip curve is not automatically a physically admissible unilateral-contact motion. The pointwise reaction solver reports this loss of feasibility rather than clipping tensile normal forces.

### Remaining questions

1. Determine the boundary in initial-state space separating trajectories with positive normal loads from those that lose unilateral contact.
2. Quantify friction demand along full signed trajectories and compare it with measured static friction.
3. Derive a complementarity/impact law only if the body actually leaves or re-establishes contact; do not impose a reset map without deriving the active geometry and impulse constraints.
4. Keep the novelty claim open: this signed chart is a model-specific reparameterization and continuation, not yet a theorem independent of established geometric mechanics.


## Entry 006 — Full signed contact-axis winding (2026-12-05)

For a no-slip pose lift \(R(\chi)\), the world contact axis is \(\hat d_w=R\hat d_b\). Because the body angular velocity per unit \(\chi\) is parallel to \(\hat d_b\), the term \((K\hat d_b)\times\hat d_b\) vanishes in the derivative:
\[
\hat d_{w,\chi}=R\hat d_{b,\chi}.
\]
The world support normal is \(e_z=Rn_b\), hence the planar turning density reduces to
\[
e_z\cdot(\hat d_w\times\hat d_{w,\chi})
=n_b\cdot(\hat d_b\times\hat d_{b,\chi})
=2-\frac{4}{4-3\sin^2\chi}.
\]
Over \([0,2\pi]\), the integral is \(4\pi-4\pi=0\), using
\[
\int_0^{2\pi}\frac{d\chi}{4-3\sin^2\chi}=\pi.
\]
Therefore the full signed contact-axis loop closes with zero winding.

The code exposes the turning density, and tests compare it with finite-difference frame derivatives and numerical full-cycle quadrature. This is a branch-specific kinematic corollary, not a general new invariant. It must be compared with established geometric phase/rolling results before any novelty claim. It also does not imply physical reachability: the previous entry's negative-normal counterexample remains in force.


## Entry 007 — Pointwise unilateral speed interval (2026-12-05)

At fixed signed coordinate \(\chi\), the reduced equations separate the endpoint normal loads into a gravitational part and a speed-squared part:
\[
N_i(\chi,u,G)=G A_i(\chi)+u^2B_i(\chi),\qquad i=A,B.
\]
The coefficients are evaluated from the reaction model at \((u=0,G=1)\) and \((u=1,G=0)\), respectively. The inequalities \(N_A,N_B\ge0\) therefore define an interval in \(|u|\), possibly empty or unbounded.

The package exposes this through the function oloid_extended_unilateral_speed_interval. Tests reconstruct the normal reactions from the coefficients for both mass models and verify a below/above-threshold speed at the endpoint. This is a pointwise unilateral-normal condition only; it does not enforce friction bounds or continuous-time contact persistence.

This provides a practical next-step diagnostic: along a trajectory, compare the actual \(|u(\chi)|\) with the pointwise interval and separately compare the required friction coefficient with measured material friction. If the interval is exited, the two-segment sticking branch cannot continue under unilateral contact and a different contact/free-flight mode must be derived rather than silently continued.


---

## Entry 005 — M1–M5 mathematical resolution: endpoint no-go and conditional connection

**Date:** 2026-12-05  
**Branch:** Alpha  
**Author:** Md Safarujjaman  
**Status:** Conditional mathematical result completed; physical oloid coupling remains open

### Question

Can the existing matrix transport remember the detailed oloid contact path, and if not, what mathematical structure would be required to represent path-dependent internal transport?

### Findings

1. The baseline equation \(\dot X=[\Omega(t),X]\), with \(\Omega=-(i/2)\omega_s\cdot\sigma\), integrates to unitary conjugation by the SU(2) lift of the endpoint orientation.
2. A closed SO(3) orientation path lifts to a path ending at either the same SU(2) element or its negative. The adjoint conjugation action is insensitive to this sign, so the current matrix state returns unchanged. The endpoint-only model therefore cannot record detailed contact history.
3. A general su(2)-valued connection one-form A on a regular admissible configuration space gives the conditional transport \(\dot U=-A_q(\dot q)U\), \(X=UX_0U^\dagger\). Its curvature \(F_A=dA+A\wedge A\) controls local loop holonomy.
4. An explicit coordinate example \(A=\kappa x(-i\sigma_3/2)dy\) has nonzero curvature and nontrivial rectangular-loop holonomy. This demonstrates mathematical possibility only; it is not a physical oloid coupling.
5. The current model does not identify an internal physical degree of freedom or a variational, constitutive, symmetry, or measurement principle that selects a unique connection. Therefore no arbitrary A or free coupling constant is inserted into the implementation.
6. For a specified regular connection, the linear ODE has a unique solution on a finite prescribed path; su(2)-valuedness preserves unitarity and determinant one. Continuous dependence and inverse transport follow from standard ODE estimates.
7. Unitary adjoint transport preserves the ordinary spectral invariants. Curvature-induced path dependence does not create a new spectral invariant. Winding and holonomy are established topological/geometric constructions.

### Conjectures rejected or left open

- **Rejected for the current model:** endpoint-only SU(2) adjoint transport can encode detailed contact history.
- **Not established:** the oloid's contact geometry alone uniquely determines a nonlinear internal coupling.
- **Not established:** a new independent SABNAM invariant exists.
- **Not established:** nonzero contact-axis winding is physically reachable on the published horizontal-plane branch; the documented branch has zero winding for closed loops.
- **Not established:** any of the above yields cryptographic hardness or quantum resistance.

### Result and interpretation

The strongest justified result is a no-go statement for path memory in the current endpoint-factorized model plus a conditional connection/curvature framework for future path-sensitive transport. The framework is standard differential geometry. Its use as a SABNAM model becomes physically meaningful only after a derivation of the connection from additional assumptions or evidence.

The full statements, proofs, assumptions, worked connection example, stability estimate, reversibility distinctions, completion table and remaining gates are in research/SABNAM_M1_M5_MATHEMATICAL_RESOLUTION.md.

### Reproducibility

No source-code dynamics were changed in this milestone. The repository's existing test suite was run by GitHub Actions on Python 3.10, 3.11, 3.12 and 3.13; each environment collected 163 tests and passed. The Python 3.12 job also built the source distribution and wheel and passed Twine metadata validation. These results validate the existing software baseline, not the mathematical novelty of the conditional connection theory.


---

## Entry 008 — Stage 2 connection identifiability and physical evidence audit

**Date:** 2026-12-05  
**Status:** Theoretical assessment consolidated; physical gate blocked

### Result

The existing SU(2) adjoint transport is endpoint-factorized. A path-sensitive extension requires a connection A, but on a fixed principal bundle the set of connections is affine: A+a is again a connection for every ad(P)-valued one-form a. The oloid geometry and ideal contact constraints currently specify no principle that chooses a particular a. Therefore a unique additional physical connection is not identifiable from the present model.

This is a standard mathematical underdetermination result, not a new theorem claim. The literature audit also does not establish novelty for the current oloid rolling, contact-axis winding or matrix transport results.

### Physical evidence

No specimen properties, friction/contact measurements, raw calibrated trajectories or held-out experiments are available in the repository. A specimen-specific traction law and physical validation cannot be completed without these observations. Empty intake templates are in experiments/stage2/.

### Decision

Stage 2 is not passed. The next decisive input is a traceable specimen/data bundle, followed by independent review. Do not replace missing measurements with synthetic values or claim a physical coupling based on an arbitrary connection.

---

## Entry 009 — Finite symbolic coordinate-edge rolling paths

**Date:** 2026-12-07  
**Status:** Exact local derivation implemented and CI-tested; cryptographic suitability not established

### 1. Question

Can the mechanics-derived point-contact translational one-form be integrated over a finite family of paths, rather than only one closed rectangle, while keeping the endpoint calculation exact?

### 2. Definition and encoding

Use the local chart R=R_z(c)R_y(b)R_x(a), with rational half-angle parameters t=tan(theta/2). Then sin(theta)=2t/(1+t^2) and cos(theta)=(1-t^2)/(1+t^2) are rational, while theta=2 arctan(t) is retained as a named exact term.

A control changes exactly one of a,b,c to a new rational half-angle token. The path endpoint records the rational SU(2) quaternion for the final orientation, exact symbolic horizontal displacement, and exact rational support-plane height.

### 3. Derivation

The a-edge integral is
\[
\begin{aligned}
\Delta x_a&=\sin c(\Delta a+\tfrac12\Delta\cos a)
-\tfrac12\sin b\cos c\,\Delta\sin a,\\
\Delta y_a&=-\cos c(\Delta a+\tfrac12\Delta\cos a)
-\tfrac12\sin b\sin c\,\Delta\sin a.
\end{aligned}
\]
The b- and c-edge integrals are rational for rational half-angle endpoints. The a-edge includes named arctangent terms. The exact derivation and equality caveat are in research/FINITE_ROLLING_PATH_ENCODING_ALPHA.md.

### 4. Implementation and tests

- Implementation: src/sabnam/rolling_path_words.py
- Tests: tests/test_rolling_path_words.py
- The tests compare all three exact coordinate-edge integrals against independent midpoint quadrature, verify the closed (a,c) rectangle against the curvature holonomy, check edge reversal, exact quaternion norm, deterministic serialization and bounded formal-preimage enumeration.
- GitHub Actions run 47734672871 passed on Python 3.10, 3.11, 3.12 and 3.13.

### 5. Limitation discovered

The endpoint expression is deterministic syntax but is not a proved canonical representation of real numbers. Distinct arctangent expressions can denote the same real value. The formal-key attack can miss semantic collisions, so its collision counts are only lower bounds. This must be resolved or replaced by a fully specified fixed-point model before a cryptographic problem is claimed.

### 6. Conclusion

A finite local mechanics-derived path family is now implemented. It is a mathematical and attack testbed only. No one-wayness, hardness reduction, cryptographic primitive or post-quantum security is established.

---

## Entry 010 — Canonical finite fixed-point endpoint map

**Date:** 2026-12-07  
**Status:** Implemented; bounded finite equality specified; attack study remains open

### 1. Question

Can the local mechanics-derived rolling path map be made into a finite deterministic function without pretending that formal arctangent expressions are a canonical equality representation of real numbers?

### 2. Defined finite domain

- Start and control half-angle parameters are reduced rational numbers with numerator and denominator of at most 16 bits.
- Every half-angle parameter satisfies |t|<1/100.
- A path contains at most 64 coordinate-edge controls.
- The output grid has 128 fractional bits, with scale S=2^128.
- Each arctangent is evaluated using the fixed 12-term rational polynomial P_12(t)=sum_{k=0}^{11} (-1)^k t^(2k+1)/(2k+1).
- All rational operations are exact until the final nearest/ties-to-even integer rounding.

### 3. Error bound

For |t|<1/100, the alternating-series remainder is bounded by |t|^25/25. The implementation sums the coefficient-weighted rational bounds for each translation coordinate and refuses to encode if either bound is at least 1/(2S). The translation approximation error is therefore less than half a grid unit, and final rounding contributes at most another half unit. Orientation and contact height are exact rationals rounded componentwise to the same grid.

The finite endpoint is seven signed integers: four orientation coordinates, two horizontal translation coordinates, and contact height. Equality is ordinary tuple equality. Canonical serialization is exactly 168 bytes, using seven signed 192-bit two's-complement big-endian integers; overflow is rejected. This is a finite approximate endpoint map, not exact-real mechanics equality.

### 4. Attack surface and tests

- Implementation: src/sabnam/rolling_path_words.py
- Tests: tests/test_rolling_path_words.py
- New tests cover fixed-size integer fields, deterministic serialization, bounded input rejection and preimage search under integer-tuple equality.
- Quantization collisions are expected possibilities and must be measured, not ignored.
- The current preimage search is exhaustive for small declared alphabets; no efficient general attack or hardness claim is established.

### 5. First structural attack

For the one-axis alphabet `((a,+1/5000),(a,-1/5000))` at word length two, the four possible words produce two distinct finite endpoints, each with multiplicity two. The words `((a,+t),(a,+t))` and `((a,-t),(a,+t))` have exactly the same symbolic endpoint because the path stays on one coordinate and the one-form restricted to that coordinate is an exact one-dimensional differential. The finite endpoint collision is therefore structural, not a quantization artifact. See `research/FINITE_ENDPOINT_ATTACK_REPORT_ALPHA.md`.

### 6. Mixed-axis census

A six-control alphabet using ±1/5000 half-angle steps on each Euler axis was exhaustively enumerated. At lengths 1, 2 and 3, the total word counts were 6, 36 and 216, while distinct finite endpoints numbered 6, 22 and 46. Maximum endpoint multiplicities were 1, 2 and 12. The formal symbolic-key counts matched the finite endpoint counts at each length, so no extra fixed-point quantization merges were observed. This is a tiny negative-control experiment; the formal key remains syntactic and the result is not a hardness estimate. Reproduction: `python benchmarks/rolling_path_endpoint_attack.py`.

### 7. Conclusion

The finite endpoint equality model and fixed-width encoding are implemented and tested. The one-axis negative control is broken, and the selected six-control mixed-axis family is also highly many-to-one at small lengths. The next gate is to identify and test structural path reductions and larger mixed-axis attacks. No cryptographic primitive or post-quantum security is established.
