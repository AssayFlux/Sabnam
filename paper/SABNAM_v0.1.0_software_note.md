# SABNAM 0.1.0: An Oloid-Inspired Geometric–Algebraic Reference Implementation

**Author:** Md Safarujjaman  
**Affiliation:** Independent researcher; no institutional affiliation  
**Project/trademark namespace:** AssayFlux (not an institution)  
**Corresponding author:** assayflux@gmail.com
**Package version:** 0.1.0  
**Date:** 2026-12-05  
**Document type:** Software research note  
**Status:** Pre-alpha research software; not peer reviewed

## Abstract

SABNAM is an exploratory mathematical research programme investigating whether the geometry and rolling contact of an oloid can be coupled to an internal algebraic state through a precisely specified transformation system. Its working Alpha branch contains complex 2×2 matrix operations and Pauli-coordinate conversion, standard SU(2) rotation lifts and unitary-conjugation transport, analytic oloid support geometry, and a point/segment contact-face classifier with exact instantaneous no-slip compatibility. The mathematical ingredients are established constructions. This work provides a documented and testable software baseline, not a claim of a new algebra, novel physical law, cryptographic primitive or post-quantum security result. A force-driven rolling model and a genuinely new geometry-dependent internal-state coupling remain open research problems.

**Version note:** the historical Git tag v0.1.0 points to an earlier commit and does not include the later Alpha-branch contact-closure extension. This note describes the research programme and identifies that extension separately; the current source snapshot must receive a new reviewed tag before being archived as a version containing it.

## 1. Research question and scope

The oloid is a rigid body whose geometry and rolling motion connect shape, orientation, contact and time evolution. Prior work has studied its geometry and motion. SABNAM asks whether exact contact geometry can motivate a mathematically justified interaction between spatial pose and an internal algebraic state.

The present software is a reference construction. It does not establish a new branch of mathematics. Proposed contributions must be distinguished from established rigid-body kinematics, geometric mechanics, representation theory, matrix differential equations and connection/holonomy theory.

## 2. State-space model

A rigid pose is (T=(R,p)\in SE(3)), with (R\in SO(3)) and (p\in\mathbb R^3). The implemented internal state is (X\in M_2(\mathbb C)), giving
\[
\mathcal M_{\mathrm{alg}}=SE(3)\times M_2(\mathbb C).
\]
This product is a modelling choice, not a novelty claim.

## 3. Internal matrix algebra and rotation action

Every complex 2×2 matrix has a unique Pauli decomposition
\[
X=aI_2+w_x\sigma_x+w_y\sigma_y+w_z\sigma_z,
\quad a\in\mathbb C,\quad w\in\mathbb C^3.
\]
For a real rotation vector (r=\theta n), define
\[
U(r)=\exp(-\tfrac i2r\cdot\sigma)
=\cos(\tfrac\theta2)I_2-i\sin(\tfrac\theta2)(n\cdot\sigma).
\]
The internal action is (X\mapsto UXU^\dagger), the standard adjoint action of (SU(2)) associated with (SO(3)). The sign of the lift cancels in conjugation.

For prescribed spatial angular velocity \(\omega_s\),
\[
\dot X=-\frac{i}{2}[\omega_s\cdot\sigma,X].
\]
This is standard unitary-conjugation transport. It preserves trace, determinant, characteristic polynomial, eigenvalues, singular values and Frobenius norm. These are standard consequences, not new SABNAM invariants.

## 4. Oloid support geometry

Let
\[
C_1=\{(x,y,0):x^2+(y+\tfrac12)^2=1\},\quad
C_2=\{(0,y,z):(y-\tfrac12)^2+z^2=1\},
\quad B=\operatorname{conv}(C_1\cup C_2).
\]
For (q=(q_x,q_y,q_z)), the minimum support value is
\[
h_B^-(q)=\min\left\{
-\tfrac12q_y-\sqrt{q_x^2+q_y^2},
\tfrac12q_y-\sqrt{q_y^2+q_z^2}
\right\}.
\]
For a unit plane normal (n) and pose ((R,p)), the signed support gap is
\[
g(R,p;n)=n\cdot p+h_B^-(R^Tn).
\]

For every nonzero support direction, the exposed face of this particular convex hull is a point or a segment. A segment occurs when the two nondegenerate circle minima tie. Its length is exactly R√3 for circle radius R, a constant already reported by Kuleshov et al. (2011); SABNAM reproduces rather than claims this property. Although a zero projected direction makes a functional constant on one generating circle, that circle cannot be the active global minimum for nonzero q: the other circle has a strictly lower support value. The proof is documented in the contact-closure note.

## 5. No-slip kinematics

A material point (b) has world position (x=Rb+p) and spatial velocity
\[
\dot x=\omega_s\times x+v_s.
\]
No-slip requires (v_s+\omega_s\times x=0). For a segment contact with endpoints (x_0,x_1), a common translation velocity exists over the entire segment if and only if
\[
\omega_s\times(x_1-x_0)=0,
\qquad v_s=-\omega_s\times x_0.
\]
The necessity follows by subtracting endpoint constraints; sufficiency follows because the residual is affine along the segment. For point contact, any instantaneous angular velocity is compatible and the point equation determines translation.

The instantaneous pose derivative is evaluated for a caller-supplied angular velocity. This is a kinematic constraint model, not a force-driven rolling simulator.

## 6. Internal-state coupling boundary

The contact geometry constrains which spatial angular velocities are kinematically admissible. The internal matrix is then transported using the standard SU(2) conjugation action along that prescribed path. This is a well-defined composition of established constructions. It does not yet produce an oloid-specific internal generator, nontrivial new invariant, or novel theorem.

## 7. Software and verification

The working Alpha branch contains:
- `complex_flow.py`: scalar complex rotation and inverse;
- `algebra.py`: complex 2×2 matrix operations and Pauli conversion;
- `transport.py`: SU(2) lifts, conjugation and inverse transport;
- `geometry.py`: support minimum, signed contact gap and instantaneous pose kinematics;
- `rolling.py`: point/segment contact-face classification, no-slip compatibility, published contact-angle parameterization and ground-plane contact trajectories.

Tests cover scalar flow, matrix identities, Pauli reconstruction, SU(2) unitarity, inverse transport, invariant preservation, support values, contact geometry, point/segment contact modes and segment compatibility/rejection. The final Alpha CI run is recorded in the repository release audit.

All numerical operations use ordinary floating-point arithmetic. Tests are not formal verification and do not validate a force-driven physical trajectory.

## 8. Prior work and novelty boundary

Oloid geometry and rolling have prior literature. Relevant starting points include:
1. H. Dirnböck and H. Stachel, “The Development of the Oloid,” *Journal for Geometry and Graphics* 1(2), 105–118 (1997).
2. A. S. Kuleshov, M. Hubbard, D. L. Peterson and G. Gede, “Motion of the oloid on the horizontal plane,” *Russian Journal of Nonlinear Dynamics* 7(4), 825–835 (2011), DOI: 10.20537/nd1104006.
3. Y. I. Sobolev et al., “Solid-body trajectoids shaped to roll along desired pathways,” *Nature* 620, 310–315 (2023), DOI: 10.1038/s41586-023-06306-y.

The Pauli representation, SU(2)-to-SO(3) action, spatial twist, no-slip point-velocity condition and unitary-conjugation matrix flow are standard. The targeted literature review is preliminary and not exhaustive. A full equation-by-equation reproduction of published oloid rolling dynamics remains necessary.

## 9. Physical dynamics still open

A force-driven rolling model requires mass distribution/inertia, gravity, external forces and torques, contact reactions, friction assumptions and initial pose/velocity. It also needs a derivation of constrained equations of motion, existence/uniqueness analysis, a validated integrator and comparison with published results. These assumptions cannot be selected arbitrarily merely to close the code.

## 10. Cryptographic non-claims

Reversibility is not computational hardness. The current code contains no cryptographic primitive, finite hardness assumption, trapdoor, security reduction, constant-time secret-key operation or post-quantum security argument. It must not be used to protect real data or described as quantum resistant.

## Programme name and rationale

**SABNAM** is the programme name formed from **Spatial Algebra and Bidirectional Nonlinear Analytical Mechanics**. The words describe the programme's intended scope; they do not assert the creation of a new branch of mathematics.

- **Spatial** refers to rigid-body pose and motion in three-dimensional space, represented through the standard groups and coordinates of spatial mechanics, including \\(SE(3)\\).
- **Algebra** refers to the internal algebraic representation used in the computational framework, including complex matrices, Pauli coordinates and standard \\(SU(2)\\)/\\(SO(3)\\) actions.
- **Bidirectional** refers narrowly to the invertibility of the prescribed unitary-conjugation transport when its propagator is known. It does **not** imply that dissipative compliant contact, impacts or every mechanical evolution in the repository is reversible.
- **Nonlinear** describes the nonlinear geometric constraints and reduced mechanical equations studied in the programme.
- **Analytical Mechanics** identifies the use of kinematics, Newton–Euler balance and Lagrangian formulations to derive and analyse the mechanical models.

The name is therefore a concise description of the research programme's connected themes. It is not a claim that these standard mathematical ingredients are new, that every component is analytically solvable, or that a novel unified theory has already been established.

## 11. Conclusion

SABNAM is a reproducible pre-alpha reference-software baseline for an oloid-inspired geometric–algebraic research programme. The current Alpha branch closes the ideal instantaneous point/segment no-slip kinematics for the stated convex-hull model and couples an admissible prescribed path to standard matrix transport. A force-driven physical dynamics model and a genuinely novel geometry-dependent mathematical result remain future work.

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

## Citation

Safarujjaman, M. (2026). *SABNAM: Spatial Algebra and Bidirectional Nonlinear Analytical Mechanics* (Version 0.1.0) [Computer software]. https://github.com/AssayFlux/Sabnam

A version-specific Zenodo DOI should be added only after the correct source snapshot is archived and published.


## Appendix A — Contact-reduced theory addendum on Alpha

The current Alpha branch now includes a consolidated contact-reduced theory in `research/SABNAM_CONTACT_REDUCED_THEORY.md`. It formalizes:
- the segment-contact twist reduction (omega_s=
uhat d), (v_s=-
uhat d	imes x_0);
- the consequences (omega_scdot n=0) and (v_sparallel n);
- the endpoint-factorization limitation of the existing SU(2)-conjugation state;
- the integer winding number of a closed planar contact-axis loop.

The first two statements are consequences of rigid-body no-slip kinematics and the established oloid two-point contact mode. The endpoint result is standard representation theory. The winding number is the standard degree of a circle map. These are formalized and tested where computationally applicable, but no theorem-level novelty is claimed.

The synthetic winding estimator example does not establish physical reachability. The published Kuleshov horizontal-plane contact-axis branch is now proved to have zero winding for every closed path within its image. Reachability across point-contact transitions, other geometries and non-ideal rolling remains open. The new theory, examples and diagrams are on Alpha and are not part of the historical v0.1.0 tag. This document is an addendum to the older software note, not a replacement release artifact.



## Appendix B — v0.1.0 candidate implementation and verification update

The package metadata, runtime version, citation metadata and Zenodo metadata are now aligned to 0.1.0. The current Alpha candidate extends the initial matrix/geometry reference with separate reduced mechanics, a regularized finite-site compliant ODE, adaptive integration, a finite-contact frictionless impact LCP, a deterministic numerical benchmark harness and generated SVG figures.

The implementation snapshot 2d5aa8e9aeff97b7029b3c1ad28696c41fa9db23 passed GitHub Actions run 47605894403 on Python 3.10–3.13. The Python 3.12 job passed 196 tests and all 14 examples, ran the benchmark and figure-generation scripts, built the source distribution and wheel, and passed Twine checks. The benchmark JSON and three SVG figures are archived in the CI artifact sabnam-v0.1.0-research-artifacts (artifact ID 15969017279).

The numerical campaign includes:
- SU(2) round-trip errors near 1.51e-15 for the tested deterministic samples;
- diagonal and rotated SPD inertia conditioning families, with a 4.63% relative error at condition number 1e8 in the rotated case;
- diagonal inertia scale covariance with absolute error below 5.56e-17;
- one smooth compliant-contact RK4 refinement scenario with diagnostic order approximately 4.005;
- one- and three-candidate-contact frictionless impact checks.

These are selected deterministic software experiments. They do not establish global numerical accuracy or a general contact solver. The rotated high-condition-number result is a documented limitation.

## Appendix C — Current publication and tag status

This document describes the v0.1.0 package candidate, not a published release. The historical Git tag v0.1.0 points to an earlier source snapshot and does not contain the current Alpha implementation. It must not be silently moved or overwritten. The old tag is an obsolete snapshot and will be deleted by the owner. A fresh v0.1.0 tag will be created only on the final CI-verified publication-branch commit. The tag workflow builds and validates distributions but does not publish to PyPI. Zenodo DOI assignment occurs only after deposit.

The internal mathematical audit is not independent peer review. No generally new theorem has been established, and no independent novelty clearance is claimed. The strongest defensible publication position is a mathematical/computational software note with transparent prior-art attribution and model limitations.

Physical specimen validation remains explicitly out of scope. No cryptographic primitive, hardness proof or post-quantum security claim is made.


## References

1. Kuleshov AS, Hubbard M, Peterson DL, Gede G. Motion of the oloid on the horizontal plane. Russ J Nonlinear Dyn. 2011;7(4):825-835. doi:10.20537/nd1104006.
2. Dirnböck H, Stachel H. The development of the oloid. J Geom Graph. 1997;1(2):105-118.
3. Huisman SG. The moment of inertia tensor of an oloid. arXiv [Preprint]. 2026 Mar 16. arXiv:2603.15145. doi:10.48550/arXiv.2603.15145.
4. Hall BC. Lie groups, Lie algebras, and representations: an elementary introduction. 2nd ed. Cham: Springer; 2015. doi:10.1007/978-3-319-13467-3.
5. Lynch KM, Park FC. Modern robotics: mechanics, planning, and control. Cambridge: Cambridge University Press; 2017. ISBN:9781107156302.
6. Lee JM. Introduction to smooth manifolds. 2nd ed. New York: Springer; 2012. doi:10.1007/978-1-4419-9982-5.
