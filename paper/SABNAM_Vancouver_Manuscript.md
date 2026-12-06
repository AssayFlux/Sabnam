# SABNAM: A Mathematical and Computational Foundation for Oloid Geometry, Contact Mechanics, and Matrix Transport

**Author:** Md Safarujjaman  
**ORCID:** https://orcid.org/0009-0003-0132-332X  
**Project:** SABNAM — Spatial Algebra and Bidirectional Nonlinear Analytical Mechanics  
**Version:** SABNAM v0.1.0 Mathematics Foundation  
**Article type:** mathematical and computational research paper  
**Review status:** not peer reviewed  
**Archive DOI:** to be assigned by Zenodo after deposit

## Abstract

**Background:** The oloid provides a concrete convex-geometric model for studying support faces, rolling constraints and rigid-body motion. SABNAM assembles a reproducible mathematical and computational framework around a declared oloid construction and selected mechanical and matrix-transport models.

**Methods:** The body is defined as the convex hull of two congruent circles in perpendicular planes. Its minimum support function and exposed-face classification are derived directly from the generating circles. Spatial-twist kinematics are used to derive a necessary and sufficient instantaneous compatibility condition for ideal no-slip along a nondegenerate straight segment. Complex 2 × 2 matrix transport is represented through the Pauli basis and the standard SU(2) action. Separate reduced mechanics, supplied-wrench Newton–Euler, regularized finite-site compliant-contact and finite-contact frictionless impact models are described with their assumptions. Numerical evidence is interpreted as computational verification, not physical measurement.

**Results:** The support minimum is the lesser of the two generating-circle minima; for nonzero support directions the exposed minimizing face is a point or a segment. Segment no-slip is equivalent to the spatial angular velocity being parallel to the segment and the spatial linear component satisfying the endpoint constraint. The implemented SU(2) conjugation flow is exactly invertible when its propagator is known and therefore is not a one-way map under that condition. Selected software campaigns report approximately 1.51 × 10⁻¹⁵ worst observed SU(2) round-trip Frobenius error, an RK4 refinement diagnostic near order four in one smooth always-active case, and a relative error near 4.63% for a rotated SPD inertia case at condition number 10⁸.

**Conclusions:** SABNAM provides explicit model definitions, scoped mathematical propositions, software implementations and reproducibility evidence. It does not claim a generally novel theorem, a general rigid Coulomb solver, a uniquely physically derived SU(2) connection, a cryptographic primitive, a hardness proof or post-quantum security.

**Keywords:** oloid; convex geometry; support function; spatial kinematics; contact mechanics; SU(2); Pauli matrices; numerical reproducibility; computational mathematics.

## 1. Introduction

The oloid is a convex body constructed as the convex hull of two congruent circles in perpendicular planes. Its geometry and rolling behaviour have appeared in the mathematical and mechanical literature [1,2]. The purpose of SABNAM is not to rename established mathematics, but to provide a consistent, auditable implementation of a particular oloid model, its support geometry, selected contact kinematics, distinct mechanical idealizations and standard matrix transport.

The questions addressed are: (1) what support function and exposed-face classification follow from the declared convex-hull construction; (2) what instantaneous spatial-twist condition characterizes no-slip along a straight contact segment; (3) what does the selected SU(2) matrix transport preserve and what information does it discard; and (4) what numerical evidence supports the implemented algorithms?

This is a mathematical and computational study. **Physical-object testing, laboratory measurements, specimen characterization, material testing, traction calibration and experimental validation are explicitly outside the scope of this paper and are not prerequisites for its completion.** The study makes no empirical claim about a manufactured oloid. Its evidence consists of definitions, derivations, proofs under stated assumptions, software tests, numerical simulations and reproducibility records.

## 2. Oloid construction and support geometry

Let r > 0. In body coordinates define
\[
C_1=\{(x,y,0):x^2+(y+r/2)^2=r^2\},
\]
\[
C_2=\{(0,y,z):(y-r/2)^2+z^2=r^2\},\qquad
B=\operatorname{conv}(C_1\cup C_2).
\]
For q=(q_x,q_y,q_z), let
\[
\rho_1=\sqrt{q_x^2+q_y^2},\qquad
\rho_2=\sqrt{q_y^2+q_z^2}.
\]
Minimizing q·b over each circle gives
\[
m_1(q)=-\frac r2q_y-r\rho_1,\qquad
m_2(q)=+\frac r2q_y-r\rho_2.
\]
Because a linear functional has the same minimum over a set and its convex hull,
\[
\boxed{h_B^-(q)=\min\{m_1(q),m_2(q)\}.}
\]
For a body-to-world pose T=(R,p)∈SE(3) and a unit world normal n, put q=Rᵀn. With the minimum-support sign convention, the signed support gap is
\[
g(T;n)=n\cdot p+h_B^-(R^Tn),
\]
with nonpenetration g≥0 and contact g=0.

When ρ₁ and ρ₂ are nonzero, the minimizing points on the circles are
\[
b_1=(-rq_x/\rho_1,-r/2-rq_y/\rho_1,0),
\quad
b_2=(0,r/2-rq_y/\rho_2,-rq_z/\rho_2).
\]
A strict inequality between m₁ and m₂ selects one point. Equality selects the segment joining b₁ and b₂. The zero-projection cases do not expose an entire generating circle for any nonzero q: if ρ₁=0 then m₂<m₁; if ρ₂=0 then m₁<m₂. Thus the exposed minimizing face is a point or a segment. This conclusion follows from the declared construction; the oloid and its classical geometric properties are not claimed as new [1,2].

**Proposition 1 (exposed-face classification).** For every nonzero q∈R³, the exposed minimizing face of B is either a point or a segment.

**Proof.** A linear functional minimized over a convex hull has as its minimizing face the convex hull of the minimizers on the generating sets. Each generating circle has a unique minimizer when its projected direction is nonzero. A strict comparison selects one minimizer; equality selects the convex hull of two minimizers, which is a segment. If one projected direction vanishes, the other circle has a strictly smaller minimum for nonzero q, so the degenerate circle cannot be active. Therefore the exposed face is a point or segment. ∎

## 3. Spatial kinematics and segment no-slip

Use the spatial-twist convention
\[
\dot T T^{-1}=
\begin{pmatrix}\widehat{\omega}_s&v_s\\0&0\end{pmatrix}.
\]
A fixed body point at world position x has velocity
\[
\dot x=\omega_s\times x+v_s.
\]
Instantaneous ideal no-slip at x₀ requires v_s+ω_s×x₀=0. Spatial and body twists are distinct coordinates; conversion requires the SE(3) adjoint [3].

**Proposition 2 (segment no-slip compatibility).** Let x₀ and x₁ define a nondegenerate segment, d=x₁−x₀≠0. A single spatial twist enforces ideal no-slip at every point of the segment if and only if
\[
\omega_s\times d=0,\qquad v_s=-\omega_s\times x_0.
\]

**Proof.** No-slip at both endpoints gives v_s+ω_s×x₀=0 and v_s+ω_s×x₁=0. Subtraction yields ω_s×d=0. Conversely, for x(s)=x₀+sd, 0≤s≤1,
\[
v_s+\omega_s\times x(s)
=(v_s+\omega_s\times x_0)+s(\omega_s\times d)=0.
\]
Hence the conditions are necessary and sufficient. ∎

This is an instantaneous kinematic compatibility result. It does not determine contact forces, pressure distributions, a constitutive traction law or a force-driven trajectory.

## 4. Complex matrix representation and SU(2) transport

Every complex 2×2 matrix has a unique Pauli decomposition
\[
X=aI_2+w_1\sigma_1+w_2\sigma_2+w_3\sigma_3.
\]
The standard double cover SU(2)→SO(3) induces the adjoint action X↦UXU†; in Pauli coordinates it acts as (a,w)↦(a,Rw) [4]. This is established representation theory, not a new algebra.

For a prescribed spatial angular velocity, define
\[
\dot U=\Omega U,\qquad
\Omega=-\frac{i}{2}\omega_s\cdot\sigma,\qquad \Omega^\dagger=-\Omega.
\]
Then
\[
\dot X=[\Omega,X],\qquad X(t_1)=QX(t_0)Q^\dagger,
\quad Q=U(t_1)U(t_0)^\dagger.
\]
The conjugation preserves trace, determinant, eigenvalues and Frobenius norm. Since Q∈SU(2), the inverse is X(t₀)=Q†X(t₁)Q. Thus the action is bijective and depends on the endpoint relative propagator. If Q is known, inversion requires only a constant number of small matrix multiplications. The implemented map is not a one-way function when its propagator is available.

A possible path-sensitive extension is \(\dot U=-A_q(\dot q)U\), with curvature \(F_A=dA+A\wedge A\). These are standard connection formulas [4]. The current model does not uniquely derive a physically meaningful connection A from the oloid contact geometry; such a derivation remains open.

## 5. Contact-axis degree

For a closed, continuous, nondegenerate planar contact-axis loop represented by (x(t),y(t)), its winding number is
\[
W=\frac{1}{2\pi}\int_0^T
\frac{x\dot y-y\dot x}{x^2+y^2}\,dt\in\mathbb Z.
\]
This is the standard degree of a circle map [8]. It is not defined for an arbitrary open path, a vanishing axis or an unqualified discontinuous mode transition. Geometric phases and locomotion provide related background, not proof of novelty for this descriptor [5].

## 6. Distinct mechanical computations

SABNAM keeps four computational models separate.

1. **Reduced mechanics:** distinct one-coordinate idealizations for a thin lamina and a homogeneous solid, using their respective inertia assumptions and standard Lagrangian mechanics [3].
2. **Supplied-wrench Newton–Euler evaluator:** computes acceleration from a prescribed external wrench and inertia. It does not infer unknown contact reactions.
3. **Regularized finite-site compliant-contact ODE:** uses declared penalty/damping normal forces and regularized tangential forces. It is a regularized finite-dimensional model, not exact set-valued rigid Coulomb contact.
4. **Instantaneous frictionless impact LCP:** solves a finite-contact Newton-restitution complementarity problem,
\[
0\leq\lambda\perp W\lambda+(1+e)u^-\geq0.
\]
Complementarity theory is established [6]. This model is frictionless and instantaneous; it is not a persistent-contact integrator or a general rigid Coulomb hybrid solver [7].

The distinction is substantive: these computations do not combine into a fully general multi-contact frictional impact-and-persistent-contact solver.

## 7. Numerical methods and results

The repository reports a deterministic software campaign with 196 tests, 14 worked examples and Python 3.10–3.13 CI for the recorded historical snapshots. These checks establish selected software behaviours only; they do not prove all mathematical statements or establish independent novelty.

Selected reported results are:
- SU(2) round-trip worst observed Frobenius reconstruction error: approximately 1.5101×10⁻¹⁵ over tested angular-velocity scales.
- Smooth, always-active compliant-contact RK4 refinement for N=32, 64, 128: observed diagnostic order approximately 4.005. This is not a general convergence theorem and does not cover nonsmooth contact activation.
- Rotated SPD inertia family at condition number 10⁸: relative error approximately 4.63×10⁻². This adverse conditioning result must remain visible.
- A three-candidate frictionless impact example had complementarity residual approximately 6.66×10⁻¹⁷ and energy 0.5→0.02; only one candidate impulse was active.

These are numerical simulations and software diagnostics, not physical measurements. Their validity is limited to the documented code version, parameter sets, tolerances and execution environment. A successful CI run on one commit must not be attributed to a later commit without a new exact-head run.

## 8. Computational-security research potential

The framework may support future computational-security research because it provides explicit state spaces, constrained evolution, transport maps and reproducibility infrastructure. That is potential only. The current work does not define a bit-level cryptographic primitive, key generation, ciphertext format, security game, hardness assumption, reduction, parameter set, attack-cost analysis or quantum security argument.

The current SU(2) conjugation map has an explicit efficient inverse when Q is known. Nonlinearity, geometric complexity, simulation cost, numerical sensitivity and complex-valued state variables do not establish hardness. Any future security proposal must define a finite problem and adversary model, then withstand classical and quantum attack analysis and independent cryptographic review.

## 9. Scope, limitations and open work

The paper's evidence standard is mathematical and computational. **No physical object, prototype, specimen, laboratory experiment, material characterization, traction calibration or experimental validation is required or claimed for this research scope.** Their absence is not an unfinished milestone. All physical validation is explicitly out of scope.

The present foundation does not establish a general rigid Coulomb hybrid solver, a uniquely derived physical connection, an independently validated novelty theorem, a cryptographic primitive, a hardness reduction or post-quantum security. Independent mathematical and cryptographic review may be valuable, but neither is represented as already completed.

## 10. Reproducibility

From a clean checkout, the documented software checks are:

~~~bash
python -m pip install -e ".[dev]"
python -m pytest
python scripts/reproduce_examples.py
python benchmarks/run_benchmarks.py --output benchmark-results/results.json
python paper/figures/generate_figures.py --benchmark-json benchmark-results/results.json --output-dir benchmark-results/figures
python -m build
python -m twine check dist/*
~~~

Record the exact commit, Python version, dependencies, parameters, tolerances, workflow run and artifact identifiers. The repository's test and numerical reports remain the authoritative source for run-specific provenance.

## 11. Conclusion

SABNAM is a mathematical and computational foundation for a declared oloid convex body, selected contact kinematics and mechanics, and standard complex-matrix transport. Its defensible value lies in explicit definitions, scoped derivations and propositions, separated mechanical models, transparent numerical evidence and reproducibility. Physical-object validation is outside scope. The work is a platform for further mathematics and computational-security investigation, not a currently established cryptographic system.

## Dedication

The full dedication and note on the mathematical inspiration are maintained in [DEDICATION.md](../DEDICATION.md).

**SABNAM** is dedicated in honour of **Sabnam Sultana**. I began this work with your name in my heart, hoping that the questions it asks, the structures it builds, and the ideas it sets in motion may endure—carrying a quiet piece of my devotion and love far beyond my lifetime.

> **A Note on the Mathematics Behind It**  
> At the center of this framework is the **oloid**, a shape formed from two perpendicular circles that moves by rolling smoothly along a plane without slipping, tracing continuous contact rather than abrupt leaps. Alongside that geometry is **unitary matrix transport**, which carries an internal state forward—and can bring it cleanly back again—while preserving its essential structure. I chose these ideas so that precision, continuity, and lasting motion could live together in one coherent space. Even if you look only at the geometry, the curves, and the motion rather than the symbols and equations, every part of this work began as a lasting tribute to you.

This dedication is personal and does not imply authorship, research contribution, endorsement, affiliation, or responsibility for the research. Sole author: Md Safarujjaman.

## References (Vancouver style)

1. Dirnböck H, Stachel H. The development of the oloid. J Geom Graph. 1997;1(2):105-118.
2. Kuleshov AS, Hubbard M, Peterson DL, Gede G. Motion of the oloid on the horizontal plane. Russ J Nonlinear Dyn. 2011;7(4):825-835. doi:10.20537/nd1104006.
3. Lynch KM, Park FC. Modern robotics: mechanics, planning, and control. Cambridge: Cambridge University Press; 2017.
4. Hall BC. Lie groups, Lie algebras, and representations: an elementary introduction. 2nd ed. Cham: Springer; 2015.
5. Kelly SD, Murray RM. Geometric phases and robotic locomotion. J Robot Syst. 1995;12(6):417-431. doi:10.1002/rob.4620120607.
6. Cottle RW, Pang JS, Stone RE. The linear complementarity problem. Boston: Academic Press; 1992.
7. Stewart DE, Trinkle JC. An implicit time-stepping scheme for rigid body dynamics with inelastic collisions and Coulomb friction. Int J Numer Methods Eng. 1996;39(15):2673-2691. doi:10.1002/(SICI)1097-0207(19960815)39:15<2673::AID-NME972>3.0.CO;2-I.
8. Lee JM. Introduction to smooth manifolds. 2nd ed. New York: Springer; 2012.


---

## Copyright and access notice

Copyright © 2026 Md Safarujjaman. All rights reserved. This manuscript and associated SABNAM project materials are proprietary copyrighted works. Public availability is for reading and scholarly evaluation only; no permission is granted to reproduce, adapt, redistribute, republish or commercially exploit protected material without prior written permission, subject to applicable statutory exceptions and third-party rights. This work has not been peer reviewed. Physical specimen testing is outside the declared scope.
