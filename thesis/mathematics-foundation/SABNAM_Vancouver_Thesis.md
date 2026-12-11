# SABNAM: A Mathematical and Computational Foundation for Oloid Geometry, Contact Mechanics, and Matrix Transport

**Author:** Md Safarujjaman  
**ORCID:** https://orcid.org/0009-0003-0132-332X  
**Affiliation:** Independent researcher; no institutional affiliation  
**Project/trademark namespace:** AssayFlux (not an institution)  
**Corresponding author:** assayflux@gmail.com  
**Sole author:** Md Safarujjaman
**Project:** SABNAM — Spatial Algebra and Bidirectional Nonlinear Analytical Mechanics  
**Version:** v0.1.0 remediation candidate (unreleased; based on frozen v0.1.0 software baseline)  
**Document type:** Research preprint / mathematical and computational thesis-style paper  
**Review status:** Not peer reviewed; independent mathematical novelty review not completed  
**Archive DOI:** Omitted from this candidate pending independent confirmation of the exact Zenodo record, its publication status, and the deposited file snapshot. Do not cite a DOI until verified.

## Abstract

**Background:** The oloid, defined as the convex hull of two congruent circles in perpendicular planes, provides a useful geometric setting for studying support faces and rolling constraints. This paper consolidates the SABNAM mathematical and computational framework: convex support geometry, spatial-twist kinematics, reduced rolling models, finite-site compliant contact, frictionless impact, complex matrix transport, and a topological contact-axis descriptor.

**Methods:** The minimum support function is derived by minimizing a linear functional on each generating circle. The exposed-face classification and straight-segment no-slip compatibility are proved under explicit hypotheses. Two distinct one-coordinate Lagrangian models are formulated for a thin-lamina assembly and a homogeneous solid convex hull. A separate supplied-wrench Newton–Euler evaluator, a regularized finite-site compliant-contact ODE, and a finite-contact frictionless Newton-restitution LCP are documented without conflating their scopes. The internal state is represented in the Pauli basis and transported by the standard SU(2) adjoint action. A winding number is defined only for closed, continuous, nondegenerate planar contact-axis loops. The software is tested with unit/property tests, fourteen worked programs, and deterministic numerical diagnostics.

**Results:** For every nonzero support direction, the exposed minimizing face of the declared oloid convex hull is a point or a segment. On a nondegenerate segment, ideal no-slip is equivalent to the spatial angular velocity being parallel to the segment and the linear twist satisfying the endpoint condition. The segment length is √3R, a known oloid property reproduced from prior literature. The thin-lamina reduced inertia and the homogeneous-solid reduced inertia are distinct; the latter uses the published homogeneous-oloid inertia tensor. The finite-site compliant-contact ODE has a global existence-and-uniqueness result for its stated regularized vector field. Selected numerical checks report a worst observed SU(2) round-trip Frobenius error of about 1.51 × 10⁻¹⁵, an RK4 refinement diagnostic near order four in one smooth always-active case, and a relative error of about 4.63% for a rotated SPD inertia case at condition number 10⁸.

**Conclusions:** SABNAM provides a traceable mathematical/computational reference and executable examples. It does not claim a generally novel theorem, a general rigid Coulomb hybrid solver, a uniquely geometry-derived physical SU(2) connection, a cryptographic primitive, a hardness reduction, or post-quantum security. Physical-object testing, laboratory measurement, specimen characterization, traction calibration, and experimental validation are explicitly outside the declared scope. All results are mathematical derivations, model-scoped proofs, software tests, and numerical simulations.

**Keywords:** oloid; convex geometry; support function; spatial twist; rigid-body kinematics; rolling contact; Lagrangian mechanics; compliant contact; impact complementarity; Pauli matrices; SU(2); SO(3); winding number; reproducible research.

---

## 1. Introduction

The oloid is the convex hull of two congruent circles in perpendicular planes, each passing through the centre of the other. Its development and rolling geometry have been studied in the mathematical literature [1]. Explicit horizontal-plane rolling kinematics and contact trajectories have also been published [2]. Later work on solid-body trajectoids provides broader context for designed rolling paths [3]. The present work therefore does not claim to discover the oloid, its classical rolling motion, or its constant contact-segment length.

SABNAM is an author-developed research-software and mathematical-reference project. Its objective is to place a declared oloid construction, its support geometry, instantaneous contact constraints, selected mechanics idealizations, standard matrix transport, and numerical evidence in one reproducible repository. The acronym means **Spatial Algebra and Bidirectional Nonlinear Analytical Mechanics**. The name is descriptive rather than a novelty claim: “Spatial” refers to three-dimensional rigid-body geometry and pose; “Algebra” to the complex-matrix and Pauli-basis representation; “Bidirectional” to invertible prescribed unitary-conjugation transport when its propagator is known (not to dissipative contact or impact); “Nonlinear” to the nonlinear geometry and reduced equations; and “Analytical Mechanics” to the Lagrangian and Newton–Euler formulations. These are established mathematical tools assembled for a defined research programme, not a claim to have founded a new discipline.

The research questions are:

1. What minimum support function follows from the declared two-circle convex-hull construction, and what exposed faces can occur?
2. What exact spatial-twist condition is necessary and sufficient for ideal no-slip over a straight contact segment?
3. How do two explicitly different mass distributions affect a one-coordinate rolling model?
4. What mathematical guarantees apply to a finite-site regularized compliant-contact model, and what does a finite-contact frictionless impact LCP actually solve?
5. What does standard SU(2) conjugation preserve, invert, and fail to remember?
6. Under what hypotheses can the contact-axis winding number be defined?

The project deliberately separates definitions, derivations, proofs, implementations, numerical observations, and open claims. A passing test is not a proof; an internal proof audit is not independent review; and a simulation is not a physical measurement.

### 1.1 Scope and exclusions

This is a mathematical and computational study. Physical-object testing, prototype fabrication, laboratory measurements, material characterization, traction calibration, and experimental validation are **explicitly outside the declared scope** and are not prerequisites for this paper. No claim is made that the selected numerical parameters describe a manufactured specimen.

The work also does not claim a general rigid-body Coulomb impact-and-persistent-contact solver, a uniquely selected physical internal connection, or a cryptographic system. The present SU(2) transport is efficiently reversible when its propagator is known. Geometric complexity, nonlinearity, numerical sensitivity, and computational cost do not establish cryptographic hardness.

## Programme name and rationale

**SABNAM** is the programme name formed from **Spatial Algebra and Bidirectional Nonlinear Analytical Mechanics**. The words describe the programme's intended scope; they do not assert the creation of a new branch of mathematics.

- **Spatial** refers to rigid-body pose and motion in three-dimensional space, represented through the standard groups and coordinates of spatial mechanics, including \\(SE(3)\\).
- **Algebra** refers to the internal algebraic representation used in the computational framework, including complex matrices, Pauli coordinates and standard \\(SU(2)\\)/\\(SO(3)\\) actions.
- **Bidirectional** refers narrowly to the invertibility of the prescribed unitary-conjugation transport when its propagator is known. It does **not** imply that dissipative compliant contact, impacts or every mechanical evolution in the repository is reversible.
- **Nonlinear** describes the nonlinear geometric constraints and reduced mechanical equations studied in the programme.
- **Analytical Mechanics** identifies the use of kinematics, Newton–Euler balance and Lagrangian formulations to derive and analyse the mechanical models.

The name is therefore a concise description of the research programme's connected themes. It is not a claim that these standard mathematical ingredients are new, that every component is analytically solvable, or that a novel unified theory has already been established.

## 2. Mathematical conventions and state

Let R > 0 be the generating-circle radius. The rigid-body pose is T = (Q,p) ∈ SE(3), where Q ∈ SO(3) maps body coordinates to world coordinates and p ∈ R³ is the world translation. A fixed support plane is described by a unit normal n and scalar offset d:

P = {x ∈ R³ : n · x = d},  ||n|| = 1.

The body-frame support direction is q = Qᵀn. The spatial-twist convention used throughout is

    Ṫ T⁻¹ = [ ω̂_s  v_s ]
             [  0     0  ],

so that

    Q̇ = ω̂_s Q,       ṗ = ω_s × p + v_s.

A fixed body point b has world position x = Qb + p and velocity

    ẋ = ω_s × x + v_s.

This is a spatial twist, not a body twist. Conversion to body coordinates requires the SE(3) adjoint [4]. All frame and sign conventions are part of the model.

## 3. Oloid convex geometry

### 3.1 Construction

In body coordinates define

    C₁ = {(x,y,0) : x² + (y + R/2)² = R²},
    C₂ = {(0,y,z) : (y - R/2)² + z² = R²},
    B  = conv(C₁ ∪ C₂).

For q = (qₓ,qᵧ,q_z), define

    ρ₁ = √(qₓ² + qᵧ²),       ρ₂ = √(qᵧ² + q_z²).

The minimum of q · b on C₁ and C₂ is respectively

    m₁(q) = -(R/2)qᵧ - Rρ₁,
    m₂(q) = +(R/2)qᵧ - Rρ₂.

A linear functional has the same minimum on a set and its convex hull [5]. Therefore the minimum support function is

    h⁻_B(q) = min{m₁(q), m₂(q)}.                         (1)

For a support plane through the world origin, the signed gap is

    g(Q,p;n) = n · p + h⁻_B(Qᵀn).                       (2)

For a plane n · x = d, subtract d from the right-hand side. The convention is nonpenetration g ≥ 0 and contact g = 0.

### 3.2 Support generators

When ρ₁ and ρ₂ are nonzero, the unique minimizers on the generating circles are

    b₁ = (-Rqₓ/ρ₁, -R/2 - Rqᵧ/ρ₁, 0),
    b₂ = (0, R/2 - Rqᵧ/ρ₂, -Rq_z/ρ₂).                   (3)

If m₁ < m₂, the exposed minimizing face is b₁; if m₂ < m₁, it is b₂; and if m₁ = m₂, it is the segment conv{b₁,b₂}.

### 3.3 Proposition 1 — point-or-segment exposed-face classification

For every nonzero q ∈ R³, the exposed minimizing face of B is either a point or a segment.

**Proof.** A linear functional minimized over a convex hull has a minimizing face equal to the convex hull of the minimizers on its generating sets. If both projected directions are nonzero, each circle has a unique minimizer. A strict inequality selects one point; equality selects the segment joining the two minimizers. It remains to exclude an active full circle when a projection vanishes. If ρ₁ = 0, then qₓ = qᵧ = 0 and q_z ≠ 0, so m₁ = 0 and m₂ = -R|q_z| < 0; C₁ is not active. If ρ₂ = 0, then qᵧ = q_z = 0 and qₓ ≠ 0, so m₂ = 0 and m₁ = -R|qₓ| < 0; C₂ is not active. Thus every nonzero support direction exposes only a point or a segment. ∎

The zero-projection branch in a low-level circle routine is therefore not an active full-circle support face of the convex hull for a nonzero plane normal.

### 3.4 Proposition 2 — constant contact-segment length

Whenever the two nondegenerate circle minima tie, the distance between their support generators is

    ||b₂ - b₁|| = √3 R.                                  (4)

This is a known oloid property; Kuleshov et al. report the same separation [2]. It is reproduced here as a consistency property, not claimed as new.

For unit radius the segment length is √3. Scaling the body by R scales the segment length by R.

## 4. Instantaneous rolling kinematics

### 4.1 Point contact

At a world contact point x₀, ideal no-slip requires

    v_s + ω_s × x₀ = 0,
    v_s = -ω_s × x₀.                                     (5)

At point contact, this fixes the translational component for any supplied angular velocity. It does not determine the angular velocity as a function of time.

### 4.2 Proposition 3 — straight-segment no-slip compatibility

Let a nondegenerate straight segment have endpoints x₀ and x₁, with d = x₁ - x₀ ≠ 0. A single spatial twist enforces ideal no-slip at every point of the segment if and only if

    ω_s × d = 0,       v_s = -ω_s × x₀.                   (6)

Equivalently, ω_s = ν d̂ for a scalar ν and unit axis d̂ = d/||d||.

**Proof.** No-slip at both endpoints gives v_s + ω_s × x₀ = 0 and v_s + ω_s × x₁ = 0. Subtracting yields ω_s × (x₁-x₀) = 0. Conversely, for x(s)=x₀+sd, 0≤s≤1,

    v_s + ω_s × x(s)
      = (v_s + ω_s × x₀) + s(ω_s × d) = 0.

The conditions are therefore necessary and sufficient. ∎

If x₀ and d lie in the support plane, ω_s is tangent to that plane and v_s is normal to it. In segment mode the instantaneous admissible twist is one-dimensional: the scalar rate remains free, while the axis and translation are fixed by the current segment.

### 4.3 Pose derivative

For a body contact generator b₀ and x₀ = Qb₀ + p, substituting (5) into ṗ = ω_s × p + v_s gives

    ṗ = -ω_s × Qb₀.                                     (7)

The kinematic constraint closes the instantaneous no-slip relation. It does not supply a force law or a time evolution for ν.

### 4.4 Published oloid branch and contact trajectories

The one-parameter horizontal-plane branch is reproduced from Kuleshov et al. [2]. On -2π/3 < θ < 2π/3, their contact parameterization can be written

    cos ψ = -cos θ/(1+cos θ),
    sin ψ = √(1+2cos θ)/(1+cos θ).

In the body frame centred at the midpoint of the generating-circle centres, the two contact points are

    r_A = R(sin θ, -(1/2+cos θ), 0),
    r_B = R(0, 1/2 - cos θ/(1+cos θ),
               -√(1+2cos θ)/(1+cos θ)).

They satisfy ||r_B-r_A|| = √3R, and the angular velocity is collinear with the contact segment [2]. The repository also implements the published ground-plane contact trajectories. These are reproduced formulae, not a new rolling law.

## 5. Reduced one-coordinate mechanics

The code contains two distinct mass models on the declared two-contact branch. Their inertia tensors and trajectories must not be conflated.

### 5.1 Thin-lamina assembly

The first idealization is two equal-mass, uniform, zero-thickness circular disks of radius R in perpendicular planes, with total mass M and centres separated by R. The midpoint of their centres is the centre of mass. The parallel-axis theorem gives

    I_b = MR² diag(5/8, 1/4, 5/8).                         (8)

This is the inertia of the two-lamina assembly, not a homogeneous solid oloid.

The published no-slip kinematics give

    κ(θ) = √3/[2√(1+2cos θ)],
    ||ω|| = κ(θ)|θ̇|.

With d̂=(r_B-r_A)/(√3R), the centre-of-mass velocity is v_G = -ω × r_A. The kinetic energy is

    T = 1/2 M||v_G||² + 1/2 ωᵀI_bω
      = 1/2 A_L(θ) θ̇²,

where c = cos θ and

    A_L(θ) = MR² (2+2c-c²)(5c²+12c+12)
             / [32(1+c)²(1+2c)].                         (9)

At θ=0, A_L(0)=29MR²/128. The analytic derivative implemented in the code is

    A'_L(θ) = MR² sin θ
      (5c⁵+20c⁴+37c³+77c²+74c+24)
      / [16(1+c)³(1+2c)²].                               (10)

The normalized support-plane height of the centre of mass is

    h_G(θ) = R(2+cos θ)/[4cos(θ/2)],

so the gravitational potential is

    V(θ) = MgR(2+cos θ)/[4cos(θ/2)],
    V'(θ) = -MgR cos θ sin(θ/2)/[4(1+cos θ)].             (11)

For L=T-V, the Euler–Lagrange equation is

    A_L θ̈ + (1/2)A'_L θ̇² + V' = 0.                      (12)

The conserved ideal-branch energy is E = 1/2 A_L θ̇² + V. These formulae apply only to the declared two-lamina mass model and persistent ideal two-point contact assumptions.

### 5.2 Homogeneous solid convex-hull model

A separate model treats the body as a uniform-density solid convex hull. Its inertia tensor is attributed to Huisman [6], not claimed as a SABNAM discovery. For unit radius and unit density, the volume and principal moments are expressed using complete elliptic integrals K and E with parameter 3/4:

    V₁ = (2/3)K(3/4) + (4/3)E(3/4),
    I_parallel,1 = (32/45)E(3/4) - (2/45)K(3/4),
    I_perp,1 = (71/45)E(3/4) - (19/90)K(3/4).             (13)

After normalization to total mass M,

    I_b = MR² diag(j_perp, j_parallel, j_perp),
    j_parallel = 0.2507356921766397...,
    j_perp     = 0.4768392304415990....                   (14)

The implementation evaluates the elliptic integrals by the arithmetic-geometric mean. For a diagonal principal tensor with j_p=I₁₁/(MR²)=I₃₃/(MR²) and j_parallel=I₂₂/(MR²), the reduced inertia is

    A(θ) = MR²[-P(c)]/[16(1+c)²(1+2c)],                  (15)

where

    P(c) = (4j_p-4j_parallel+1)c⁴
         + (8j_p-8j_parallel-2)c³
         - (12j_parallel+8)c²
         - (16j_p+8j_parallel+12)c
         - 8j_p-4j_parallel-6.

Substitution of the thin-lamina coefficients recovers (9); substitution of the homogeneous-solid coefficients yields the distinct solid model. Both use the same declared kinematic branch and gravitational potential, but their kinetic energies differ.

### 5.3 Endpoint chart and signed continuation

In the θ coordinate, 1+2cos θ approaches zero at θ=±2π/3, and κ and A diverge. This coordinate singularity does not by itself imply infinite physical angular speed. A finite chart is introduced by

    a = √3/2,      sin(θ/2) = a sin χ,
    D(χ) = 1-a²sin²χ,
    θ_χ = √3 cos χ/√D(χ).                                (16)

Define s by ds/dθ=√A(θ) and g(χ)=ds/dχ=√A(θ(χ))|θ_χ|. Its endpoint value is finite:

    g((2k+1)π/2) = (√M R/4)√[3(4j_p+12j_parallel+9)].    (17)

With u=ṡ, the regular reduced equations are

    χ̇ = u/g(χ),
    u̇ = -V_θ(θ(χ)) θ_χ/g(χ).                            (18)

A signed continuation uses q₃(χ)=√3cosχ rather than the nonnegative square root √(1+2cos θ). The signed support normal and contact generator coordinates remain continuous across chart boundaries, and the segment length remains √3R. This is a continuation of the declared two-contact kinematic sheet; it is not a general contact-mode or impact solver.

### 5.4 Two-contact reaction and friction-demand diagnostic

For a state on the reduced branch, the implementation reconstructs the body angular velocity and acceleration, then evaluates the required centre-of-mass force and body torque:

    F_c = M(a_G - g_b),
    τ_c = I_b α_b + ω_b × (I_bω_b).                       (19)

The two endpoint forces satisfy

    f_A + f_B = F_c,
    r_A × f_A + r_B × f_B = τ_c.                         (20)

The split has a one-dimensional self-stress: adding λd̂ to f_A and subtracting λd̂ from f_B leaves the resultant wrench unchanged. The code minimizes the maximum endpoint Coulomb ratio over this scalar λ:

    μ_min = min_λ max(
      ||f_A,t||/(f_A·n_b), ||f_B,t||/(f_B·n_b)
    ).                                                     (21)

This is a theoretical instantaneous sticking-demand diagnostic for the declared branch and mass model. It is not a measured material coefficient and does not solve arbitrary segment traction, unilateral transitions, or general 3-D contact.

## 6. Newton–Euler supplied-wrench baseline

For centre-of-mass state (c,v,Q,ω), mass m, body inertia I_b, and world inertia I_w=QI_bQᵀ, the world-frame balances are

    m v̇ = F_a + mg,
    H_w = I_wω,       Ḣ_w = τ_a,
    ω̇ = I_w⁻¹[τ_a - ω × (I_wω)],
    Q̇ = ω̂Q.                                              (22)

The routine computes acceleration for a supplied external wrench. It does not infer contact reactions or solve friction/complementarity. For point forces f_j at x_j, the resultant wrench about c is

    F_c = Σ f_j,       τ_c = Σ (x_j-c) × f_j.             (23)

A continuum segment traction would require an integral model; a finite endpoint-force approximation is a modelling choice.

## 7. Regularized finite-site compliant contact

### 7.1 State and constitutive law

The compliant model uses centre position p, centre velocity v, scalar-first unit quaternion q, and body angular velocity ω. For a finite set of body sample points b_j and fixed planes (n_l,d_l), with ||n_l||=1, define

    g_jl = n_l · (p + Q(q)b_j) - d_l,
    δ_jl = (-g_jl)_+,
    u_jl = v + Q(q)(ω × b_j),
    u_n = n_l·u_jl,       u_t = u_jl-u_n n_l.             (24)

Choose k>0, c≥0, μ≥0, ℓ>0, v_s>0 and set

    a(δ)=δ/(δ+ℓ),
    N = kδ + c a(δ)(-u_n)_+,
    T = -μN u_t/√(||u_t||²+v_s²),
    F = Nn + T.                                           (25)

The finite set of sample-plane forces is summed to obtain the total force and body torque. The equations are

    ṗ=v,                  m v̇=mg+ΣF,
    Iω̇ + ω×(Iω)=τ_body,
    q̇=(1/2)q⊗(0,ω).                                      (26)

This is a regularized penalty/damping model. It has no exact set-valued static-friction branch and cannot enforce exact sticking under arbitrary tangential demand. It is not an exact rigid unilateral Coulomb model.

### 7.2 Dissipation identity

For each pair let V_jl=(1/2)kδ². The spring work cancels the derivative of V_jl. The damping power is c a(δ)(-u_n)_+u_n ≤ 0, and the tangential power is

    T·u_t = -μN ||u_t||²/√(||u_t||²+v_s²) ≤ 0.            (27)

With constant gravity and no other applied loads, total translational, rotational, gravitational, and penalty energy is nonincreasing for the continuous ODE. A finite-step numerical integrator can still exhibit discretization error.

### 7.3 Theorem 4 — global existence and uniqueness for the declared ODE

Fix finite sample and plane sets, m>0, symmetric positive-definite I, constant gravity, and finite parameters k>0, c≥0, μ≥0, ℓ>0, v_s>0. For every initial state with q(0)∈S³, the regularized equations (24)–(26) have a unique solution for all t≥0, and q(t) remains on S³.

**Proof outline.** The quaternion rotation map is smooth on S³. The gap is smooth; the positive-part penetration is locally Lipschitz; δ/(δ+ℓ) is globally Lipschitz for ℓ>0; the positive-part damping term is Lipschitz; and the regularized tangential map u_t/√(||u_t||²+v_s²) is smooth with bounded derivative. Finite sums preserve local Lipschitz continuity, giving a unique local solution. The quaternion norm is preserved because q̇ is tangent to S³. For finite sample and plane sets, the contact force and torque have at most linear growth in the state variables. Positive definiteness of I and the rotational energy identity bound angular velocity on finite intervals. Combining translational and rotational estimates gives D⁺Y≤C(1+Y) for Y=1+||p||+||v||+||ω||. Gronwall's inequality rules out finite-time blow-up, so the local solution extends globally. ∎

**Scope:** This theorem is for the stated finite-site regularized vector field. It does not establish uniqueness of rigid Coulomb contact forces, simultaneous impact impulses, stick/slip mode sequences, or continuum segment traction. Its ingredients are standard locally Lipschitz ODE and continuation arguments; no novelty claim is made.

## 8. Finite-contact frictionless impact

The instantaneous Newton-restitution model uses a finite candidate contact set. With pre-impact normal velocity u⁻, restitution coefficient e, and Delassus matrix W, the impulse vector λ solves

    0 ≤ λ ⟂ Wλ + (1+e)u⁻ ≥ 0.                            (28)

This is a finite-dimensional linear complementarity problem [7]. The implementation uses a declared finite contact limit and deterministic active-set selection. It is frictionless and instantaneous. Related time-stepping formulations treat broader rigid-body dynamics with friction under their own assumptions [8]; the present LCP does not implement those formulations.

## 9. Pauli algebra and SU(2) matrix transport

Every X∈M₂(C) has a unique decomposition

    X = aI₂ + w₁σ₁ + w₂σ₂ + w₃σ₃,
    a∈C, w∈C³.                                           (29)

The Pauli matrices satisfy the standard multiplication rules. The double cover SU(2)→SO(3) induces the adjoint action X↦UXU† [9]. For a prescribed spatial angular velocity define

    Ω_s = -(i/2)ω_s·σ,       U̇=Ω_sU,
    Ẋ=[Ω_s,X].                                            (30)

The solution is

    X(t₁)=QX(t₀)Q†,       Q=U(t₁)U(t₀)†.                   (31)

It preserves trace, determinant, characteristic polynomial, eigenvalues, singular values, and Frobenius norm. Since Q†Q=I, the inverse is

    X(t₀)=Q†X(t₁)Q.                                       (32)

### Proposition 5 — endpoint factorization

The present matrix state depends on the endpoint relative orientation, not on the detailed intermediate contact history. If the body returns to its initial orientation, the conjugation action returns X to its initial value.

**Proof.** The solution is unitary conjugation by the endpoint relative propagator Q. The two SU(2) lifts of the same SO(3) rotation differ by sign, which cancels under conjugation. If the endpoint relative rotation is identity, Q=±I and QXQ†=X. ∎

This is standard representation theory, not a new algebra. The map is efficiently invertible when Q is known and is not a one-way cryptographic function under that condition.

A possible path-sensitive extension is U̇=-A_q(q̇)U with curvature F_A=dA+A∧A. These are standard connection formulas. The current geometry and no-slip constraints do not uniquely select a physically meaningful su(2)-valued connection A. A physical selection principle remains open.

## 10. Contact-axis winding

On a closed interval of persistent, nondegenerate segment contact, the unit contact axis d̂(t) lies in the fixed support plane and defines a loop S¹→S¹. In an oriented plane basis,

    d̂(t) = cos φ(t)e₁ + sin φ(t)e₂.

Its degree is

    W = (1/2π)∫₀ᵀ (x ẏ-y ẋ)/(x²+y²) dt
      = [φ(T)-φ(0)]/(2π) ∈ Z.                              (33)

This is the standard degree of a circle map [10]. Geometric phases in locomotion provide related context but do not establish novelty for this descriptor [11]. It is homotopy invariant while closure, planarity, and nondegeneracy are maintained. It is undefined for an open curve, a zero axis, or an unqualified discontinuous mode transition. The published one-cycle branch in the repository has a branch-specific zero-winding proof; this must not be generalized to arbitrary initial conditions or other rolling bodies.

The winding number is stored as a separate path descriptor. It does not modify the matrix state X and is not a key, cryptographic invariant, or hardness measure.

## 11. Worked computational examples

The repository contains fourteen standalone examples. They are intended as executable demonstrations of declared models, not as fourteen independent physical validations.

| Example program | Purpose and interpretation |
|---|---|
| examples/oloid_3d_pose.py | Reconstructs a 3-D pose on the declared ideal reduced branch; contact constraints are checked for that branch. |
| examples/segment_contact_twist.py | Constructs an admissible segment-contact spatial twist and verifies zero material velocity along the segment. |
| examples/contact_axis_winding.py | Synthetic counterclockwise/clockwise/contractible planar loops demonstrate W=+1, -1, 0. |
| examples/published_contact_axis.py | Evaluates the published oloid one-cycle contact-axis descriptor; branch-specific zero winding. |
| examples/extended_contact_axis_winding.py | Exercises the extended contact-axis estimator and its sampling/closure restrictions. |
| examples/extended_contact_branch.py | Demonstrates the signed two-contact continuation in the regularized χ chart. |
| examples/oloid_reduced_dynamics.py | Integrates the thin-lamina one-coordinate Lagrangian and reports energy drift. |
| examples/oloid_solid_dynamics.py | Integrates the distinct homogeneous-solid reduced model using the attributed inertia tensor. |
| examples/oloid_contact_reactions.py | Reconstructs two-contact reaction splits and theoretical minimum friction demand for the two mass models. |
| examples/rigid_body_dynamics.py | Evaluates generic Newton–Euler acceleration from a supplied wrench; not an oloid contact solver. |
| examples/compliant_contact_3d.py | Runs the finite-site regularized compliant-contact ODE. |
| examples/adaptive_compliant_contact.py | Demonstrates adaptive RK4 step-doubling and numerical diagnostics for compliant contact. |
| examples/rigid_simultaneous_impact.py | Solves a finite-contact frictionless Newton-restitution impact LCP. |
| examples/published_kinematics_validation.py | Checks selected published oloid kinematic identities and scaling relations. |

### 11.1 Worked scalar complex rotation

For ż=iωz, the solution is z(t)=z(0)e^{iωt}. With z(0)=3+4i, ω=2 rad/s and t=0.25 s, the angle is 0.5 rad and

    z(t) = (3+4i)(cos 0.5+i sin 0.5)
         ≈ 0.7150 + 4.9486i.

The magnitude remains 5. Applying the inverse angle returns the initial value. This is ordinary complex rotation.

### 11.2 Worked SU(2) z-axis rotation

For a rotation by θ about z,

    U = diag(e^(-iθ/2), e^(iθ/2)),
    X₀ = σₓ,
    X₁ = UX₀U† = cos θ σₓ + sin θ σᵧ.

At θ=0.5, the off-diagonal entries are e^(∓i0.5), and the eigenvalues remain +1 and -1. The inverse conjugation exactly recovers X₀ up to floating-point error.

### 11.3 Worked segment twist

Given a horizontal support plane and segment endpoints x₀,x₁, set d̂=(x₁-x₀)/||x₁-x₀||, choose ω_s=d̂, and set v_s=-ω_s×x₀. Equation (6) then guarantees zero velocity at every point of the segment. This is instantaneous kinematics, not a force-driven trajectory.

### 11.4 Worked winding loops

A counterclockwise unit circle has W=+1; reversing its orientation gives W=-1; a contractible loop has W=0. These synthetic examples validate the estimator's sign convention only. They are not simulated oloid trajectories.

### 11.5 Worked compliant-contact diagnostics

The continuous compliant model has a nonincreasing energy under its stated assumptions. The numerical integrator uses finite steps, so observed energy error depends on step size and stiffness. The refinement study with N=32,64,128 reports a diagnostic order near 4.005 only for one smooth always-active case; it is not a global convergence theorem.

### 11.6 Worked impact example

A selected three-candidate frictionless impact case with e=0.2 reports complementarity residual about 6.66×10⁻¹⁷ and kinetic energy 0.5→0.02. Only one candidate impulse is active in that example. This does not establish simultaneous activation of every candidate contact or a general contact solver.

## 12. Numerical evidence and reproducibility

The recorded release campaign reports 196 passing tests, fourteen standalone examples, Python 3.10–3.13 CI, deterministic benchmark execution, three generated SVG figures, source/wheel builds, and Twine metadata checks. These counts apply to the exact tested source snapshot and must not be transferred to later commits without exact-head CI.

Selected numerical observations:

| Diagnostic | Observation | Correct interpretation |
|---|---:|---|
| SU(2) round-trip | Worst Frobenius error ≈1.5101×10⁻¹⁵ | Numerical inverse consistency in tested cases; not security. |
| Smooth compliant RK4 refinement | Observed order ≈4.005 for N=32,64,128 | One smooth always-active case only. |
| Rotated SPD inertia, condition number 10⁸ | Relative error ≈4.6313×10⁻² | Adverse conditioning result retained as a limitation. |
| Three-candidate frictionless impact | Complementarity residual ≈6.66×10⁻¹⁷; energy 0.5→0.02 | One active impulse in the selected case. |
| Corrected ideal 3-D pose example | Maximum absolute energy drift ≈3.96×10⁻¹³ in the recorded configuration | One idealized numerical trajectory, not an experiment. |

Reproduce from a clean checkout:

    python -m pip install -e ".[dev]"
    python -m pytest
    python scripts/reproduce_examples.py
    python benchmarks/run_benchmarks.py --output benchmark-results/results.json
    python paper/figures/generate_figures.py \
      --benchmark-json benchmark-results/results.json \
      --output-dir benchmark-results/figures
    python -m build
    python -m twine check dist/*

For every numerical result, record the source commit, Python/platform versions, model identifier, parameters and units, initial conditions, integration interval, solver/tolerances, contact samples/planes, random seed if any, output path, and workflow artifact identifiers. Do not compare results from different mass models or contact laws as if they were the same model.

## 13. Prior-art and novelty boundary

The oloid construction and its rolling development are established [1]. Horizontal-plane rolling, contact parameterization, and related trajectories have been studied [2]. The homogeneous-solid inertia tensor used by one model is attributed to Huisman [6]. Spatial twists and rigid-body kinematics are standard [4]; Pauli matrices and SU(2) representation theory are standard [9]; the degree of a circle map is standard topology [10]; Euler–Lagrange and Newton–Euler mechanics are standard; complementarity theory is established [7]; and numerical integration is standard [12].

The project-specific contribution is the consolidated, explicit reference implementation and its declared model boundaries, proofs, tests, examples, and reproducibility artefacts. No generally new theorem has passed independent novelty review. The segment compatibility proposition and the finite-site ODE well-posedness theorem are proved for their stated assumptions, but no priority claim is made.

## 14. Computational-security limitations

The current SU(2) conjugation has the explicit inverse X₀=Q†X₁Q when Q is known. Therefore it is not a one-way map in that setting. The repository does not define a finite bit-string primitive, key generation, ciphertext format, adversarial security game, hardness assumption, reduction, parameter set, classical attack analysis, or quantum attack analysis. No cryptographic or post-quantum security claim is made. A possible future research direction would first need a precise finite computational problem and independent cryptographic review; the current work is not suitable for protecting real data.

## 15. Limitations and open mathematical questions

The current foundation does not supply:
- a general rigid Coulomb impact-and-persistent-contact hybrid solver;
- a uniquely derived physically meaningful internal SU(2) connection;
- a continuum segment traction law;
- general contact-mode transitions for arbitrary initial conditions;
- exhaustive numerical stability or convergence evidence;
- independent mathematical novelty review;
- a cryptographic primitive or hardness proof.

These are explicit research boundaries, not hidden claims of completion. Physical specimen testing and laboratory validation are outside the declared scope rather than pending milestones.

## 16. Conclusion

This SABNAM Mathematics Foundation candidate is a mathematical and computational reference for a declared oloid convex body, support geometry, ideal point/segment contact kinematics, two distinct reduced mass models, a supplied-wrench Newton–Euler evaluator, a finite-site regularized compliant-contact ODE, a finite-contact frictionless impact LCP, standard SU(2) matrix transport, and a restricted contact-axis winding descriptor. Its value lies in explicit assumptions, derivations, model-scoped proofs, executable examples, tests, numerical limitations, and reproducibility. It does not claim a new mathematical discipline, a generally novel theorem, a complete rigid contact solver, or a cryptographic construction.

## Dedication

This work is dedicated to **Sabnam Sultana**, whose kindness, care, artistic talent, simplicity and intelligence have been a personal source of inspiration. The dedication expresses the author's gratitude and affection; it does not imply authorship, research contribution, endorsement, affiliation or responsibility for the research.

## Author declarations

**Authorship:** Md Safarujjaman is the sole author and takes responsibility for the work.  
**Affiliation:** Independent researcher; no institutional affiliation.  
**Project/trademark namespace:** AssayFlux. This is a project identity and trademark namespace, not an academic institution, employer or institutional affiliation.  
**Corresponding author:** assayflux@gmail.com.  
**Funding:** No external funding was received. The research was funded entirely by the author from personal funds.  
**Conflicts of interest:** The author declares no conflicts of interest.  
**Ethics:** Not applicable. This mathematical and computational study did not involve human participants, identifiable personal data or live vertebrate animals.  
**Data and code availability:** Source code, tests, examples and computational records are maintained at https://github.com/AssayFlux/Sabnam. The exact commit corresponding to any submitted version must be stated in the submission package.

## References (Vancouver style)

1. Dirnböck H, Stachel H. The development of the oloid. J Geom Graph. 1997;1(2):105-118.
2. Kuleshov AS, Hubbard M, Peterson DL, Gede G. Motion of the oloid on the horizontal plane. Russ J Nonlinear Dyn. 2011;7(4):825-835. doi:10.20537/nd1104006.
3. Sobolev YI, Dong R, Tlusty T, Eckmann JP, Granick S, Grzybowski BA. Solid-body trajectoids shaped to roll along desired pathways. Nature. 2023;620(7973):310-315. doi:10.1038/s41586-023-06306-y.
4. Lynch KM, Park FC. Modern robotics: mechanics, planning, and control. Cambridge: Cambridge University Press; 2017. ISBN:9781107156302.
5. Rockafellar RT. Convex analysis. Princeton: Princeton University Press; 1970.
6. Huisman SG. The moment of inertia tensor of an oloid. arXiv [Preprint]. 2026 Mar 16. arXiv:2603.15145.
7. Cottle RW, Pang JS, Stone RE. The linear complementarity problem. Boston: Academic Press; 1992. ISBN:9780121923501.
8. Stewart DE, Trinkle JC. An implicit time-stepping scheme for rigid body dynamics with inelastic collisions and Coulomb friction. Int J Numer Methods Eng. 1996;39(15):2673-2691. doi:10.1002/(SICI)1097-0207(19960815)39:15<2673::AID-NME972>3.0.CO;2-I.
9. Hall BC. Lie groups, Lie algebras, and representations: an elementary introduction. 2nd ed. Cham: Springer; 2015. doi:10.1007/978-3-319-13467-3.
10. Lee JM. Introduction to smooth manifolds. 2nd ed. New York: Springer; 2012. doi:10.1007/978-1-4419-9982-5.
11. Kelly SD, Murray RM. Geometric phases and robotic locomotion. J Robot Syst. 1995;12(6):417-431. doi:10.1002/rob.4620120607.
12. Hairer E, Wanner G, Nørsett SP. Solving ordinary differential equations I: nonstiff problems. 2nd rev ed. Berlin: Springer; 1993. doi:10.1007/978-3-540-78862-1.

---

**Copyright:** Copyright © 2026 Md Safarujjaman. All rights reserved. Public availability is for reading and scholarly evaluation only; no general reproduction, adaptation, redistribution, or commercial-use license is granted. Statutory exceptions and third-party rights remain unaffected.
