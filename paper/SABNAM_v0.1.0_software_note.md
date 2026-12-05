# SABNAM 0.1.0: An Oloid-Inspired Geometric–Algebraic Reference Implementation

**Author:** Md Safarujjaman  
**Affiliation:** Independent researcher; AssayFlux  
**Version:** 0.1.0  
**Date:** 2026-12-05  
**Document type:** Software research note  
**Status:** Pre-alpha research software; not peer reviewed

## Abstract

SABNAM is an exploratory mathematical research programme investigating whether the geometry and rolling contact of an oloid can be coupled to an internal algebraic state through a precisely specified transformation system. This software release provides a floating-point reference implementation of complex (2\times2) matrix operations and Pauli-coordinate conversion, standard (SU(2)) rotation lifts and unitary-conjugation transport, and analytic support geometry with finite-contact-generator no-slip kinematics for an oloid model. The implemented mathematical ingredients are established constructions. The release contributes a documented and testable software baseline, not a claim of a new algebra, theorem, invariant, physical rolling law or cryptographic primitive. Full force-driven rolling dynamics and a genuinely novel geometry-dependent internal-state coupling remain open research problems.

## 1. Research question and scope

The oloid is a concrete rigid body whose geometry and rolling motion connect shape, orientation, contact and time evolution. Prior work has studied its geometry and motion. SABNAM asks whether its exact contact geometry can motivate a mathematically justified interaction between spatial pose and an internal algebraic state.

The present software should be understood as a reference construction. It does not establish that the combined framework is a new branch of mathematics. Every proposed contribution must be distinguished from established rigid-body kinematics, geometric mechanics, representation theory, matrix differential equations and connection/holonomy theory.

## 2. State-space model

A rigid pose is (T=(R,p)\in SE(3)), with (R\in SO(3)) and (p\in\mathbb R^3). A general candidate internal state is (z\in\mathbb C^m), giving the modelling space
[
\mathcal M_m=SE(3)\times\mathbb C^m.
]
For the implemented matrix specialization, use
[
\mathcal M_{\mathrm{alg}}=SE(3)\times M_2(\mathbb C),
\qquad \dim_{\mathbb R}\mathcal M_{\mathrm{alg}}=14.
]
This is a product of established spaces and an explicit modelling choice, not a novelty claim.

## 3. Internal matrix algebra and rotation action

Let (I_2) be the identity and ((\sigma_x,\sigma_y,\sigma_z)) the Pauli matrices. Every complex (2\times2) matrix has a unique representation
[
X=aI_2+\sigma(w),\qquad a\in\mathbb C,\quad w\in\mathbb C^3.
]
The coefficients are
[
a=\tfrac12\operatorname{tr}X,
\quad w_x=\tfrac12(X_{12}+X_{21}),
\quad w_y=\tfrac1{2i}(X_{21}-X_{12}),
\quad w_z=\tfrac12(X_{11}-X_{22}).
]
The Pauli identity
[
[\sigma(u),\sigma(w)]=2i\sigma(u\times w)
]
is a standard matrix identity.

For a real rotation vector (r=\theta n), define
[
U(r)=\exp(-\tfrac i2r\cdot\sigma)
=\cos(\tfrac\theta2)I_2-i\sin(\tfrac\theta2)(n\cdot\sigma).
]
The internal action is
[
\Phi_U(X)=UXU^\dagger,
\qquad
\Phi_U^{-1}(X)=U^\dagger XU.
]
This is the standard (SU(2)\to SO(3)) adjoint action. It is independent of the sign of the chosen lift. In Pauli coordinates it leaves (a) fixed and rotates (w) by the corresponding real rotation.

## 4. Time-dependent reference transport

For a prescribed differentiable spatial orientation path, let (\omega_s) be its spatial angular velocity and
[
\Omega=-\frac i2\omega_s\cdot\sigma.
]
The baseline transport equation is
[
\dot X=[\Omega,X]
=-\frac i2[\omega_s\cdot\sigma,X].
]
In Pauli coordinates,
[
\dot a=0,\qquad \dot w=\omega_s\times w.
]
The solution is unitary conjugation along the prescribed path. It has an explicit inverse and preserves trace, determinant, eigenvalues and Frobenius norm. These are standard consequences of unitary similarity, not new SABNAM invariants.

The angular-velocity path is supplied to the current implementation. It is not computed from an oloid's forces or mass properties.

## 5. Oloid support geometry

In body coordinates, define the generating circles
[
C_1=\{(x,y,0):x^2+(y+\tfrac12)^2=1\},
\quad
C_2=\{(0,y,z):(y-\tfrac12)^2+z^2=1\},
]
and the solid (B=\operatorname{conv}(C_1\cup C_2)).

For (q=(q_x,q_y,q_z)), minimization of a linear functional over the convex hull reduces to minimization over the two generating circles:
[
h_B^-(q)=\min\left\{
-\tfrac12q_y-\sqrt{q_x^2+q_y^2},
\tfrac12q_y-\sqrt{q_y^2+q_z^2}
\right\}.
]
If a projected direction vanishes, an entire generating circle minimizes; if both circle minima tie, the minimizing face includes their convex hull. The implementation records active generators and treats degenerate cases explicitly rather than pretending that a finite list always parameterizes the full contact set.

For a support plane with unit normal (n), pose (x=Rb+p), the signed gap is
[
g(R,p;n)=n\cdot p+h_B^-(R^Tn).
]
Non-penetration requires (g\geq0), and contact occurs when (g=0).

## 6. No-slip kinematics and implementation boundary

A material point (b) has world position (x_b=Rb+p) and spatial velocity
[
\dot x_b=\omega_s\times x_b+v_s.
]
Ideal no-slip at contact requires
[
v_s+\omega_s\times x_b=0.
]
For a finite set of contact generators (x_i), one common translational velocity exists exactly when
[
\omega_s\times(x_i-x_j)=0
]
for every pair. The package computes the no-slip residual, checks compatibility and evaluates the instantaneous pose derivative for caller-supplied angular velocity.

This is a kinematic constraint evaluator, not a complete mechanical simulation. A physical model still requires a complete contact-set treatment, initial conditions, mass distribution, forces, gravity and constraint reactions. Degenerate full-circle contact is not silently approximated by a finite point sample.

## 7. Software and verification

The package modules are:
- `complex_flow.py`: scalar complex rotation and inverse;
- `algebra.py`: complex (2\times2) matrix operations and Pauli conversion;
- `transport.py`: SU(2) lifts, conjugation and inverse transport;
- `geometry.py`: oloid support, contact and instantaneous no-slip kinematics.

The test suite covers the scalar flow, matrix identities, Pauli reconstruction, SU(2) unitarity, inverse transport, standard invariant preservation, support values and degeneracies, contact geometry, no-slip compatibility and invalid inputs. Test execution and package building should be repeated on the exact release commit; see the repository's release audit and Zenodo checklist.

All numerical operations use ordinary floating-point arithmetic. Passing tests validates the tested implementation paths, not every mathematical assertion or a physical model.

## 8. Prior work and novelty boundary

Oloid geometry and rolling have a prior literature. The (SU(2)\to SO(3)) action, Pauli representation, rigid-body spatial twist, no-slip point-velocity condition and unitary-conjugation matrix flow are standard mathematics. The current research note does not claim to have invented them.

The targeted literature review is preliminary and not exhaustive. Relevant starting points include:
1. H. Dirnböck and H. Stachel, “The Development of the Oloid,” *Journal for Geometry and Graphics* 1(2), 105–118 (1997).
2. A. S. Kuleshov, M. Hubbard, D. L. Peterson and G. Gede, “Motion of the Oloid-toy,” ENOC 2011.
3. Y. I. Sobolev et al., “Solid-body trajectoids shaped to roll along desired pathways,” *Nature* 620, 310–315 (2023), https://doi.org/10.1038/s41586-023-06306-y.

The next mathematical milestone is to reproduce published oloid contact and rolling equations, then investigate whether the exact contact geometry induces an internal-state coupling or theorem not reducible to established theories. Any such claim requires precise definitions, comparison, proof or counterexample analysis and independent review.

## 9. Cryptographic non-claims

Reversibility is not computational hardness. The current code contains no cryptographic primitive, finite hardness assumption, trapdoor, security reduction, constant-time secret-key operation or post-quantum security argument. It must not be used to protect real data or described as quantum resistant.

## 10. Conclusion

SABNAM 0.1.0 is a reproducible pre-alpha reference-software baseline for an oloid-inspired geometric–algebraic research programme. It brings together explicit mathematical definitions, a small dependency-free implementation and automated tests while keeping established mathematics distinct from open research. A complete physical rolling model and a genuinely novel geometry-dependent mathematical result remain future work.

## Citation

Safarujjaman, M. (2026). *SABNAM: Oloid-Inspired Geometric-Algebraic Mathematics Research* (Version 0.1.0) [Computer software]. https://github.com/AssayFlux/Sabnam

A version-specific Zenodo DOI should be added after the archive is published. No DOI is asserted in this pre-deposition manuscript.


## 11. Contact-face closure added to the working Alpha branch

The working Alpha branch additionally contains a support-face classifier and no-slip constraint evaluator for point and segment contact. The segment compatibility condition is proved necessary and sufficient, and the support-face analysis rules out an active full-circle contact for a nonzero plane normal in the stated oloid model. This is a mathematical and software extension on the current working branch. It is not automatically part of the historical v0.1.0 tag or its Zenodo archive. A new versioned archive must be prepared from the final reviewed commit after resolving the existing tag mismatch. The extension remains within standard convex geometry and rigid-body kinematics; it is not claimed as a novel theory.