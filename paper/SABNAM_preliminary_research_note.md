# SABNAM: Toward an Oloid-Inspired Framework for Continuous Reversible Geometric–Algebraic Systems

**Author:** Md Safarujjaman  
**Affiliation:** Independent researcher; no institutional affiliation  
**Project/trademark namespace:** AssayFlux (not an institution)  
**Corresponding author:** assayflux@gmail.com
**Version:** Preliminary concept note, 0.4  
**Status:** Research proposal, not a peer-reviewed paper

## Abstract

This note proposes SABNAM (official expansion: *Spatial Algebra and Bidirectional Nonlinear Analytical Mechanics*) as a research programme motivated by spatial geometry and the rolling motion of the oloid. The programme investigates whether a spatial configuration can be paired with an internal algebraic state and whether meaningful transformations can later be defined on the combined state. Step 1 specifies a candidate product state space \(SE(3)\times\mathbb C^m\). This construction uses established rigid-body geometry and complex vector spaces; it is not claimed as a novel mathematical structure. No new algebra, evolution law, theorem, invariant, or cryptographic primitive is claimed. The purpose of this note is to state the research questions and the criteria by which future contributions will be assessed.

## Programme name and rationale

**SABNAM** is the programme name formed from **Spatial Algebra and Bidirectional Nonlinear Analytical Mechanics**. The words describe the programme's intended scope; they do not assert the creation of a new branch of mathematics.

- **Spatial** refers to rigid-body pose and motion in three-dimensional space, represented through the standard groups and coordinates of spatial mechanics, including \\(SE(3)\\).
- **Algebra** refers to the internal algebraic representation used in the computational framework, including complex matrices, Pauli coordinates and standard \\(SU(2)\\)/\\(SO(3)\\) actions.
- **Bidirectional** refers narrowly to the invertibility of the prescribed unitary-conjugation transport when its propagator is known. It does **not** imply that dissipative compliant contact, impacts or every mechanical evolution in the repository is reversible.
- **Nonlinear** describes the nonlinear geometric constraints and reduced mechanical equations studied in the programme.
- **Analytical Mechanics** identifies the use of kinematics, Newton–Euler balance and Lagrangian formulations to derive and analyse the mechanical models.

The name is therefore a concise description of the research programme's connected themes. It is not a claim that these standard mathematical ingredients are new, that every component is analytically solvable, or that a novel unified theory has already been established.

## 1. Motivation

The oloid provides a concrete geometric object whose rolling motion connects shape, orientation, contact geometry, and time evolution. Existing work has studied its geometry and kinematics; therefore, the oloid itself and its rolling behaviour are not claimed here as new. SABNAM asks whether this geometric inspiration can motivate a carefully defined framework for studying transformations of coupled geometric and algebraic states.

## 2. Research objectives

1. Define a state space combining rigid-body pose and internal algebraic variables.
2. Determine whether an additional algebraic structure on the internal variables is mathematically justified.
3. Specify any interaction between geometry and internal state.
4. Define transformations and establish conditions for existence, uniqueness and reversibility.
5. Identify candidate invariants and prove whether they are preserved.
6. Build reproducible computational experiments.
7. Assess applications only after the underlying mathematics is clear.

## 3. Step 1: candidate state space

### 3.1 Reference body

In body coordinates \((x,y,z)\), take the unit-radius generating circles

\[
\begin{aligned}
C_1&=\{(x,y,z):x^2+(y+\tfrac12)^2=1,\ z=0\},\\
C_2&=\{(x,y,z):x=0,\ (y-\tfrac12)^2+z^2=1\}.
\end{aligned}
\]

Let

\[
B=\operatorname{conv}(C_1\cup C_2).
\]

This is the reference oloid solid. The construction is established geometry; its coordinate representation is a chosen convention and must be checked against the primary geometric literature.

### 3.2 Spatial pose

A rigid pose is \(T=(R,p)\), where

\[
R\in SO(3),\qquad p\in\mathbb R^3,
\]

and

\[
SO(3)=\{R\in\mathbb R^{3\times3}:R^TR=I_3,\det R=1\}.
\]

A body point \(b\in B\) has world position

\[
x=Rb+p.
\]

The pose space is \(SE(3)=SO(3)\ltimes\mathbb R^3\), a six-dimensional real smooth manifold.

### 3.3 Internal state

For a fixed integer \(m\geq1\), let

\[
z=(z_1,\ldots,z_m)\in\mathbb C^m.
\]

At this stage \(\mathbb C^m\) is only a complex vector space. No new multiplication, norm, physical meaning, or coupling is assumed.

### 3.4 Proposed definition

Define the candidate state space and state by

\[
\boxed{\mathcal M_m=SE(3)\times\mathbb C^m,\qquad
\mathsf X=(T,z).}
\]

Since \(\dim_{\mathbb R}SE(3)=6\) and \(\dim_{\mathbb R}\mathbb C^m=2m\),

\[
\dim_{\mathbb R}\mathcal M_m=6+2m.
\]

This is a proposed modelling definition using standard ingredients, not a novelty claim. It specifies configuration plus internal data. It does not yet specify dynamics, rolling constraints, or a complete second-order mechanical state.

## 4. Questions left open at the initial proposal stage

At the time of the initial state-space proposal, the following questions were deliberately left for later work. The subsequent Step 2 and Step 3 sections below record the reference choices made since then; the deeper novelty questions remain open.

- whether the internal state should remain \(\mathbb C^m\) or carry an additional algebraic operation;
- whether and how the internal state should interact with the geometric pose;
- which transformations are admissible;
- whether an evolution exists uniquely;
- whether inverse evolution or nontrivial invariants exist.

These questions must be answered through definitions, literature comparison, examples, proof and counterexample testing.

## 5. Baseline example: complex rotation

Consider the standard equation

\[
\frac{dz}{dt}=i\omega z,\qquad \omega\in\mathbb R.
\]

Its solution is

\[
z(t)=z(0)e^{i\omega t}.
\]

It preserves \(|z|\) and is reversed by evolving for negative time. This is established mathematics and serves only as a reference test for the software. It is not an original SABNAM equation.

## 6. Computational methodology

The initial Python implementation provides the analytic complex-rotation baseline. Future experiments should compare numerical integration with analytic solutions, quantify reversibility error, track invariant drift, and use randomized tests to search for counterexamples. Computation can suggest conjectures and expose bugs; proofs are required for mathematical claims.

## 7. Cryptographic scope and limitations

Reversibility alone is not a cryptographic hardness assumption: an invertible transformation may be easy to compute in both directions. A cryptographic application would require a precisely defined problem, a threat model, reduction or other defensible security argument, and extensive independent cryptanalysis. No quantum-resistance claim is made in this note.

## 8. Conclusion

The initial three-step reference construction is now documented. It begins with a candidate state space, specializes the internal factor to the established matrix algebra \(M_2(\mathbb C)\), and defines prescribed-path transport by unitary conjugation.

The matrix action, commutator evolution, inverse and standard spectral invariants are established mathematics used as a reference model. The oloid's geometry and rolling kinematics also have prior literature. No new algebra, oloid rolling law, invariant theorem, or cryptographic hardness result is claimed.

The open research question is whether the oloid's exact contact geometry can justify an internal-state coupling or a theorem that is not already covered by rigid-body kinematics, geometric mechanics, representation theory, connection/holonomy theory or isospectral matrix dynamics.

The current Python package implements only the scalar complex-rotation reference flow. The matrix transport and oloid rolling equations remain documented mathematical models, not implemented package features.

This document remains a preliminary research note, not a results paper. See the repository's literature audit, worked examples and repository audit for the current comparison and implementation boundaries.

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

## Appendix A — Step 2: Internal algebra and spatial action

Choose the established complex matrix algebra \(\mathcal A=M_2(\mathbb C)\cong\mathbb C^4\). The working state space is \(SE(3)\times M_2(\mathbb C)\), of real dimension 14. Every internal matrix can be written uniquely as \(X=aI_2+\sigma(w)\) in the Pauli basis. For \(R\in SO(3)\), choose either lift \(U_R\in SU(2)\) under the standard double cover and define \(\alpha_R(X)=U_RXU_R^\dagger\). In Pauli coordinates this sends \((a,w)\) to \((a,Rw)\). This action is independent of lift sign and preserves the standard matrix-algebra structure.

The algebra, Pauli representation and conjugation action are established mathematics. They are a reference construction, not a claimed original SABNAM result. The detailed definitions, action identities and limitations are recorded in [Step 2 specification](../research/MATHEMATICAL_STEP_2_ALGEBRA_AND_ACTION.md). Time-dependent dynamics, oloid rolling constraints and any new invariants remain open.


## Appendix B — Step 3: Time-dependent transport and reversibility

For a differentiable pose path \(T(t)\in SE(3)\), use the spatial twist convention \(\widehat{\xi}_s=\dot T T^{-1}\), so \(\dot T=\widehat{\xi}_sT\). Lift \(R(t)\) to \(U(t)\in SU(2)\), with \(\dot U U^\dagger=\Omega=-\frac{i}{2}\omega_s\cdot\sigma\). Define \(Y=U^\dagger XU\). Direct differentiation gives

\[
\dot X-[\Omega,X]=U\dot YU^\dagger.
\]

For the reference choice \(\dot Y=0\),

\[
\dot X=-\frac{i}{2}[\omega_s\cdot\sigma,X].
\]

In Pauli coordinates \(X=aI_2+\sigma(w)\), this becomes \(\dot a=0\), \(\dot w=\omega_s\times w\). For \(Q=U(t_1)U(t_0)^\dagger\), the solution and inverse are

\[
X(t_1)=QX(t_0)Q^\dagger,\qquad
X(t_0)=Q^\dagger X(t_1)Q.
\]

Thus the prescribed-path transport is reversible and preserves the standard invariants of unitary similarity, including trace, determinant, spectrum and Frobenius norm. These are established consequences of the chosen representation, not new SABNAM results.

For a fixed supporting plane with unit normal \(n\), define the contact set by \(n\cdot(Rb+p)=0\), require non-penetration \(n\cdot(Rb+p)\geq0\) for all \(b\in B\), and impose zero instantaneous velocity of each material contact point for ideal no-slip rolling. The detailed condition and its limitations are in the [Step 3 specification](../research/MATHEMATICAL_STEP_3_DYNAMICS_REVERSIBILITY_INVARIANTS.md). Existing research by Kuleshov, Hubbard, Peterson and Gede (2011) already treats the oloid's horizontal-plane motion and integrable no-slip constraints.

This completes the three-step **reference construction**, not a claim of a new mathematical theory. An original oloid-dependent coupling, theorem or invariant remains to be discovered and independently validated.


## Appendix C — Alpha follow-up: contact-reduced reference theory

The current Alpha branch now contains a consolidated contact-reduced model in `research/SABNAM_CONTACT_REDUCED_THEORY.md`. In segment-contact mode, no-slip at both endpoints gives
[
\omega_s=\nu\hat d,qquad v_s=-\nu\hat d\times x_0.
]
It follows that angular velocity is tangent to the support plane and the spatial linear twist component is normal to it. The proof is a direct consequence of the two endpoint no-slip equations.

The existing matrix state still follows standard SU(2) conjugation and therefore cannot retain detailed contact history. A separate winding number is defined for closed planar contact-axis loops. Applying the published Kuleshov contact trajectories, the one-cycle axis remains in an open semicircle: the second component is bounded below by (7R\sqrt3/9). Hence its winding number is zero. This is a derived corollary of published trajectory equations, not a new trajectory law or a new topological invariant.

The package includes a numerical contact-axis direction function, a winding estimator, automated tests, worked examples and Mermaid diagrams. Physical reachability beyond the published one-cycle branch, force-driven dynamics, and a genuinely novel internal-state law remain open. No cryptographic or post-quantum claim is made.
## References and starting literature

1. H. Dirnböck and H. Stachel, “The Development of the Oloid,” *Journal for Geometry and Graphics* (1997). The work studies analytic properties and rolling of the oloid.
2. A. S. Kuleshov, M. Hubbard, D. L. Peterson, and G. Gede, “Motion of the Oloid-toy,” ENOC 2011. Kinematic analysis and dynamic simulation of oloid motion. [Conference paper PDF](https://istina.fnkcrr.ru/download/9649068/1uYAqh%3AwJXo4KRDp1SghqmJAA6senpAi1HbTWGC91raWUhBqMo/).
3. Y. I. Sobolev et al., “Solid-body trajectoids shaped to roll along desired pathways,” *Nature* 620, 310–315 (2023), DOI: [10.1038/s41586-023-06306-y](https://doi.org/10.1038/s41586-023-06306-y). Related work on rolling bodies and prescribed trajectories.
4. Standard references on Lie groups and rigid-body kinematics for \(SO(3)\) and \(SE(3)\).
5. Standard references on complex vector spaces and smooth product manifolds.

---
This manuscript is an initial project proposal. It is not ready to be represented as a completed discovery or submitted as a results paper.


