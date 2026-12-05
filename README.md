# SABNAM

**Spatial Algebra and Bidirectional Nonlinear Analytical Mechanics**  
**Research identity:** Spatial geometry, reversible transformations and nonlinear analytical mechanics  
**Author:** Md Safarujjaman  
**Repository:** https://github.com/AssayFlux/Sabnam  
**Package version:** 0.1.0  
**Research status:** Pre-alpha contact-reduced geometric–algebraic reference theory

## Overview

SABNAM is an exploratory research programme investigating whether an oloid's exact contact geometry can support a mathematically justified coupling to an internal algebraic state.

The working `Alpha` branch currently contains:
- complex scalar rotation and inverse;
- complex 2×2 matrix algebra and Pauli-coordinate decomposition;
- standard SU(2) rotation lifts and unitary-conjugation transport;
- analytic support geometry for the convex hull of two generating circles;
- point/segment support-face classification;
- exact instantaneous no-slip compatibility for those contact modes;
- instantaneous pose derivatives for a caller-supplied angular velocity;
- a proved segment-contact twist reduction;
- an endpoint-factorization result showing what the matrix state cannot remember;
- a sampled contact-axis winding-number diagnostic for closed planar loops;
- a general Newton–Euler acceleration layer driven by supplied external wrenches;
- one-coordinate Lagrangian models for both a two-uniform-thin-lamina assembly and a uniform-density solid convex-hull oloid, with analytic reduced inertia and fixed-step RK4 integration;
- instantaneous two-contact reaction solvers on both branches, exact pointwise unilateral normal-load speed intervals, and minimum Coulomb-friction diagnostics over the internal contact-force self-stress;
- a quaternion-based 3D pose integrator that reconstructs COM translation and orientation from the reduced rolling twist, recording energy and contact-friction diagnostics;
- an extended signed contact chart that continues the same two-segment support face across both square-root endpoints, with reduced RK4 and quaternion/COM pose reconstruction plus recorded two-contact gap and no-slip residuals;
- automated regression checks for the published contact curves and both-contact no-slip pose reconstruction.

The components are established mathematics assembled into a reproducible research baseline. No new algebra, novel physical law, cryptographic hardness result or post-quantum security claim is made.

**Versioning warning:** the existing historical Git tag `v0.1.0` was found to point to a commit older than the current `Alpha` branch. The newer `rolling.py` contact-closure implementation is on `Alpha` and is not part of that historical tag. Do not archive or cite the old tag as containing the newer implementation. A new reviewed release snapshot must be tagged after the version decision.

## Mathematical reference model

### State space and matrix algebra

A rigid pose is (T=(R,p)\in SE(3)), where (R\in SO(3)) and (p\in\mathbb R^3). The implemented algebraic state is (X\in M_2(\mathbb C)), giving the product modelling space
\[
\mathcal M_{\mathrm{alg}}=SE(3)\times M_2(\mathbb C).
\]
Its real dimension is 14.

Every complex 2×2 matrix has a unique Pauli decomposition
\[
X=aI_2+w_x\sigma_x+w_y\sigma_y+w_z\sigma_z,
\quad a\in\mathbb C,\quad w\in\mathbb C^3.
\]
The coefficient formulas and matrix operations are implemented in `algebra.py`.

### Standard rotation transport

For a real rotation vector (r=\theta n),
\[
U(r)=\exp\left(-\frac{i}{2}r\cdot\sigma\right)
=\cos\frac\theta2 I_2-i\sin\frac\theta2(n\cdot\sigma).
\]
The transport and inverse are
\[
\Phi_U(X)=UXU^\dagger,\qquad
\Phi_U^{-1}(X)=U^\dagger XU.
\]
For prescribed spatial angular velocity (\omega_s),
\[
\dot X=-\frac{i}{2}[\omega_s\cdot\sigma,X],
\qquad \dot a=0,\qquad \dot w=\omega_s\times w.
\]
This is the standard adjoint/conjugation action associated with (SU(2)\to SO(3)), not a newly claimed SABNAM equation. Trace, determinant, spectrum and Frobenius norm are preserved by unitary similarity.

### Oloid support geometry

In body coordinates, define
\[
C_1=\{(x,y,0):x^2+(y+\tfrac12)^2=1\},\quad
C_2=\{(0,y,z):(y-\tfrac12)^2+z^2=1\},
\]
\[
B=\operatorname{conv}(C_1\cup C_2).
\]
For (q=(q_x,q_y,q_z)), the minimum support value is
\[
h_B^-(q)=\min\left\{
-\frac12q_y-\sqrt{q_x^2+q_y^2},
\frac12q_y-\sqrt{q_y^2+q_z^2}
\right\}.
\]
For a unit world plane normal (n), pose ((R,p)), and plane (n\cdot x=0), the signed support gap is
\[
g(R,p;n)=n\cdot p+h_B^-(R^Tn).
\]
Contact occurs when (g=0).

For nonzero (q), the exposed face of this oloid convex hull is either a point or a segment. If both nondegenerate circle minima tie, the exposed face is the segment joining the two minimizers. A zero projected direction on one circle cannot be active because the other circle has a strictly lower support value. The segment length is exactly √3 for the unit-radius model, independent of orientation. This is already reported by Kuleshov et al. (2011), so it is a reproduced property, not a new discovery. The proof is in `research/MATHEMATICAL_FOUNDATION_CONTACT_CLOSURE.md`.

### Exact no-slip compatibility

For a contact point (x=Rb+p), spatial rigid-body kinematics gives
\[
\dot x=\omega_s\times x+v_s.
\]
No-slip requires (v_s+\omega_s\times x=0). For segment endpoints (x_0,x_1), a common (v_s) satisfies no-slip on the entire segment if and only if
\[
\omega_s\times(x_1-x_0)=0,
\qquad v_s=-\omega_s\times x_0.
\]
The proof follows by subtracting the endpoint equations and using the affine dependence of the residual along the segment. For point contact, any instantaneous angular velocity is compatible, with translation fixed by the point constraint.

The resulting pose derivative is evaluated for caller-supplied angular velocity. This is a kinematic constraint evaluator, not a full force-driven simulator. The reduced Lagrangians in dynamics.py predict theta acceleration under either a two-thin-lamina assembly or a uniform-density solid convex-hull inertia model, each on the same ideal two-contact branch.

### Contact-reduced theory and path descriptor

For a segment contact with endpoints \(x_0,x_1\) in a fixed support plane with unit normal \(n\), let \(d=x_1-x_0\). Exact no-slip across the full segment is equivalent to
\[
\omega_s=
u\hat d,\qquad v_s=-
u\hat d\times x_0,
\quad \hat d=d/\|d\|.
\]
Thus \(\omega_s\cdot n=0\) and \(v_s\) is parallel to \(n\). The proof and assumptions are in `research/SABNAM_CONTACT_REDUCED_THEORY.md`.

The standard matrix state \(X\) depends only on the endpoint orientation under unitary conjugation. It does not retain the detailed contact path. To study path history separately, SABNAM now defines the winding number of a closed contact-axis loop:
\[
W=\frac1{2\pi}\int n\cdot(\hat d\times\dot{\hat d})\,dt\in\mathbb Z.
\]
This is the standard degree of a circle map applied to the contact axis, not a newly discovered topological invariant. The published Kuleshov horizontal-plane contact-axis branch has zero winding for every closed path within its image: its second component is bounded below by 7R√3/9, so it remains in one open semicircle. The API is `oloid_contact_axis_direction`; the numerical diagnostic is `contact_axis_winding_number`. This result does not classify arbitrary initial conditions, mode transitions or other support surfaces.


## Software map

| Module | Functionality |
|---|---|
| `complex_flow.py` | Closed-form complex rotation and inverse |
| `algebra.py` | Complex 2×2 matrix operations, Pauli conversion, commutator and matrix norms/invariants |
| `transport.py` | SU(2) rotation lifts, conjugation, inverse and constant-angular-velocity transport |
| `geometry.py` | Oloid support minimum, contact gap, no-slip residual and instantaneous pose kinematics |
| `rolling.py` | Contact-face classification, no-slip twist, published contact benchmarks, contact-axis direction and winding diagnostics |
| `dynamics.py` | Newton–Euler baseline, two mass models, signed endpoint continuation, extended 3D pose reconstruction, analytic reaction/friction diagnostics, and unilateral speed intervals |

## Install and test

From a source checkout:

```bash
python -m pip install -e ".[dev]"
python -m pytest
```

Build and validate distributions:

```bash
python -m pip install build twine
python -m build
python -m twine check dist/*
```

## Scope and limitations

The working `Alpha` branch does **not** include:
- an experimentally validated rolling initial-value problem with measured contact/friction parameters;
- a closed contact-reaction/friction solver for the full Newton–Euler equations;
- a hybrid unilateral contact/impact solver, point-contact mode switch, time-dependent complementarity/stick-slip solver or experimental 3D trajectory validation;
- frictional slip, impacts, elastic deformation or a validated contact-transition integrator;
- a machine-checked symbolic proof system;
- a demonstrated new algebra, original physical theorem or independent invariant;
- a cryptographic primitive, finite hardness assumption, security reduction, constant-time implementation or post-quantum security claim.

The matrix path is driven by a prescribed admissible angular-velocity path. The reduced one-coordinate equations derive theta acceleration for both the thin-lamina and homogeneous-solid mass models. The original 3D pose integrator reconstructs the open theta branch. A second extended integrator now crosses the signed square-root endpoints while remaining on the same ideal two-segment support face; it records both contact gaps and both no-slip residuals. This is not a point-contact transition and does not establish reaction/friction feasibility across the extended path. The repository still does not solve hybrid unilateral contact, impacts or a general 3D complementarity problem. The synthetic winding example is not a simulated physical roll; the published one-cycle branch is separately proved to have zero winding. `examples/published_kinematics_validation.py` checks the published branch, and `examples/extended_contact_branch.py` checks signed-sheet continuation.

## Research status

The oloid geometry, rigid-body kinematics, (SE(3)), Pauli matrices, (SU(2)\to SO(3)), unitary conjugation, commutator flows and no-slip constraints are established mathematics. The current author contribution is the organized research framework, explicit derivations for the chosen coordinates, implementation and reproducibility work—not a claim to have invented these mathematical structures.

The central open research question is whether exact oloid contact geometry can justify a genuinely distinct internal-state transport law or theorem not reducible to established geometric mechanics, representation theory, connection/holonomy theory or matrix dynamics.

Reversibility does not imply computational hardness. SABNAM must not be used to protect real data or described as quantum-resistant cryptography.

## Documentation

- `MASTERPLAN.md` — research stages and milestones.
- `NORTH_STAR.md` — research question and principles.
- `research/MATHEMATICAL_STEP_1_STATE_SPACE.md` — state-space definition.
- `research/MATHEMATICAL_STEP_2_ALGEBRA_AND_ACTION.md` — matrix algebra and spatial action.
- `research/MATHEMATICAL_STEP_3_DYNAMICS_REVERSIBILITY_INVARIANTS.md` — transport derivation and invariant audit.
- `research/MATHEMATICAL_FOUNDATION_IMPLEMENTATION.md` — implemented equations and numerical scope.
- `research/MATHEMATICAL_FOUNDATION_CONTACT_CLOSURE.md` — support-face theorem and no-slip proof.
- `research/SABNAM_CONTACT_REDUCED_THEORY.md` — consolidated definitions, segment-twist proposition, matrix endpoint theorem and contact-axis winding result.
- `research/SABNAM_NEWTON_EULER_BASELINE.md` — force/torque balance, inertia-frame conventions and contact-solver limitations.
- `research/SABNAM_OLOID_REDUCED_LAGRANGIAN.md` — both mass models, signed two-contact continuation, extended reactions, and full-cycle contact-axis zero-winding derivation.
- `research/VALIDATION_AND_MILESTONE_GATES.md` — evidence levels, benchmark limits and explicit exit gates for remaining milestones.
- `research/HYBRID_CONTACT_AND_COUPLING_COMPLETION.md` — distributed contact traction, unilateral complementarity, maximum-dissipation friction, conditional impact-energy result, and the connection underdetermination theorem.
- `research/EXPERIMENTAL_VALIDATION_PROTOCOL.md` — specimen, motion-capture, data schema and held-out validation protocol.
- `docs/SABNAM_MATHEMATICAL_ARCHITECTURE.md` — Mermaid diagrams of the model and dependencies.
- `research/IMPLEMENTATION_TRACEABILITY.md` — equations-to-code-to-tests map.
- `research/LITERATURE_AND_NOVELTY_AUDIT.md` — preliminary prior-work comparison.
- `research/RELEASE_AUDIT_v0.1.0.md` — release scope and archival caveats.
- `docs/ZENODO_RELEASE_CHECKLIST.md` — Zenodo deposit steps.
- `paper/SABNAM_v0.1.0_software_note.md` — software research note.
- `paper/SABNAM_mathematical_manuscript_draft.md` — full mathematical/computational manuscript draft; explicitly not yet a novelty-cleared journal submission.
- `paper/references.bib` and `paper/README.md` — bibliography records and manuscript preparation guidance.
- `paper/PUBLICATION_READINESS_CHECKLIST.md` — proof, novelty, mechanics, reproducibility and submission gates.
- `examples/` — runnable segment-twist, synthetic winding, published zero-winding, generic Newton–Euler, thin-lamina oloid, homogeneous-solid oloid, two-contact reaction, published-kinematics validation, extended signed-branch 3D pose, and full signed contact-axis winding examples.
- `tests/` — automated tests.

## Citation

Before Zenodo assigns a DOI:

> Safarujjaman, M. (2026). *SABNAM: Spatial Algebra and Bidirectional Nonlinear Analytical Mechanics* (Version 0.1.0) [Computer software]. https://github.com/AssayFlux/Sabnam

The repository includes `CITATION.cff` and `.zenodo.json`. Do not invent a DOI. After the correct source snapshot is archived, add the actual version DOI to the citation metadata.

## License and authorship

MIT License. SABNAM is authored by **Md Safarujjaman** and maintained in the AssayFlux repository namespace. Third-party mathematical results remain attributable to their original sources.


## M1–M5 mathematical resolution

The coordinated M1–M5 analysis is documented in [SABNAM M1–M5 Mathematical Resolution](research/SABNAM_M1_M5_MATHEMATICAL_RESOLUTION.md). It classifies established mathematics, proves the endpoint-factorization limitation of the current transport, derives a conditional connection/curvature framework for path-dependent transport, and establishes conditional existence, uniqueness, stability and invariant results.

**Important:** the connection framework is not yet a physical oloid coupling. The current assumptions do not select a unique connection, so no arbitrary contact term has been added to the implementation. The mathematical resolution is complete for the stated reference model; physical derivation, full hybrid contact dynamics and independent validation remain open.


### Hybrid-contact and coupling status

The hybrid model and conditional energy propositions are specified in
\`research/HYBRID_CONTACT_AND_COUPLING_COMPLETION.md\`. The note proves that
persistent maximum-dissipation Coulomb contact cannot add mechanical energy,
and gives the single frictionless Newton-impact energy identity. It also
establishes that the present geometry/contact data do not select a unique
SU(2) connection. The general hybrid solver, multi-contact well-posedness,
and a physically derived connection remain open; this is not a completed
force-driven oloid theory.
