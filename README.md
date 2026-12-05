# SABNAM

**Spatial Algebraic Basis for Nonlinear Analysis of Motion**  
**Researcher and author:** Md Safarujjaman  
**Repository:** https://github.com/AssayFlux/Sabnam  
**Software version:** 0.1.0  
**Status:** Pre-alpha research software and mathematical reference implementation

## Overview

SABNAM is an exploratory mathematical research programme investigating whether the geometry and rolling contact of an oloid can be connected to an internal algebraic state through a precisely defined transformation system.

The current release establishes a reproducible reference construction using:
- the rigid-pose group (SE(3));
- the complex matrix algebra (M_2(\mathbb C));
- the Pauli basis and the standard double cover (SU(2)\to SO(3));
- unitary-conjugation transport along a prescribed orientation path;
- an analytic support-function description of the oloid as the convex hull of two generating circles;
- support-plane contact, finite contact-generator checks, no-slip compatibility, and instantaneous pose kinematics for a caller-prescribed angular velocity.

These are connected here as a research baseline. The underlying mathematical ingredients are established; this release does not claim that they are new discoveries.

## Mathematical reference model

### State and internal algebra

For a fixed reference body and (m\geq1), the initial modelling space is
[
\mathcal M_m=SE(3)\times\mathbb C^m.
]
For the implemented matrix specialization,
[
\mathcal M_{\mathrm{alg}}=SE(3)\times M_2(\mathbb C).
]
Every (X\in M_2(\mathbb C)) has a unique Pauli decomposition
[
X=aI_2+w_x\sigma_x+w_y\sigma_y+w_z\sigma_z,
\quad a\in\mathbb C,\quad w\in\mathbb C^3.
]
The real dimension of this specialized product is 14.

### Standard rotation transport

For a real rotation vector (r=\theta n\), the implementation evaluates
[
U(r)=\exp\left(-\frac{i}{2}r\cdot\sigma\right)
=\cos\frac\theta2 I_2-i\sin\frac\theta2(n\cdot\sigma).
]
The matrix and inverse transports are
[
\Phi_U(X)=UXU^\dagger,\qquad
\Phi_U^{-1}(X)=U^\dagger XU.
]
For prescribed spatial angular velocity (\omega_s),
[
\dot X=-\frac{i}{2}[\omega_s\cdot\sigma,X],
\qquad \dot a=0,\qquad \dot w=\omega_s\times w.
]
This is standard unitary conjugation (an isospectral matrix flow), not a newly claimed SABNAM law. Trace, determinant, spectrum and Frobenius norm are preserved by unitary similarity.

### Oloid support geometry and no-slip kinematics

In body coordinates, the two generating circles are
[
C_1=\{(x,y,0):x^2+(y+\tfrac12)^2=1\},
\quad
C_2=\{(0,y,z):(y-\tfrac12)^2+z^2=1\},
]
and the reference solid is (B=\operatorname{conv}(C_1\cup C_2)).

For (q=(q_x,q_y,q_z)), the minimum support value is
[
h_B^-(q)=\min\left\{
-\frac12q_y-\sqrt{q_x^2+q_y^2},
\frac12q_y-\sqrt{q_y^2+q_z^2}
\right\}.
]
For a world support plane with unit normal (n), pose (x=Rb+p), and translation (p), the signed support gap is
[
g(R,p;n)=n\cdot p+h_B^-(R^Tn).
]
The code identifies active generating-circle minimizers and handles or rejects degenerate cases explicitly. For material contact points (x_i=Rb_i+p), ideal no-slip requires
[
v_s+\omega_s\times x_i=0.
]
A common spatial translation velocity exists for a finite set of contact generators exactly when
[
\omega_s\times(x_i-x_j)=0
\quad\text{for every pair }i,j.
]
The implementation also evaluates the instantaneous pose derivative for a supplied angular velocity. It is a kinematic constraint evaluator, not a force-driven rolling simulator.

## Software contents

The Python package is imported as `sabnam` and contains:

| Module | Functionality |
|---|---|
| `complex_flow.py` | Closed-form complex rotation and inverse |
| `algebra.py` | Dependency-free complex 2×2 matrix operations, Pauli conversion, commutator and invariants |
| `transport.py` | SU(2) rotation lifts, matrix conjugation, inverse transport and constant-angular-velocity transport |
| `geometry.py` | Oloid support minimum, signed contact gap, no-slip residual and instantaneous pose kinematics |\n| `rolling.py` | Complete support-face classification and point/segment/circle no-slip constraints |

Install from the published Python distribution, if available for your platform:

```bash
python -m pip install sabnam==0.1.0
```

Or install from a source checkout:

```bash
python -m pip install .
```

Run the test suite from the repository root:

```bash
python -m pip install -e ".[dev]"
python -m pytest
```

## Scope and limitations

Version 0.1.0 is a floating-point reference implementation. It does **not** include:
- a complete force-driven or energy-based oloid rolling dynamics solver;
- a validated time integrator for a mechanically closed trajectory;
- a full parametrization of every degenerate contact set;
- symbolic or exact-arithmetic proofs;
- a new algebra, original theorem, or independently established invariant;
- a cryptographic primitive, hardness assumption, security reduction, constant-time implementation, or post-quantum security claim.

The internal matrix path is prescribed by an input rotation/angular-velocity path. The current code does not derive that path from forces, mass distribution, gravity and contact mechanics.

## Research status and novelty policy

The oloid, rigid-body kinematics, (SE(3)), Pauli matrices, (SU(2)\to SO(3)), unitary conjugation, commutator flows and no-slip constraints are established mathematics. SABNAM's present contribution is the author-led research framing, explicit combination of these reference ingredients, documented oloid support calculation, and reproducible reference software—not a claim to have invented those mathematical structures.

The open research question is whether exact oloid contact geometry can justify an internal-state coupling or theorem that is not reducible to established geometric mechanics, representation theory, connection/holonomy theory or matrix dynamics. That question remains unresolved.

Reversibility does not imply computational hardness. SABNAM must not be used to protect real data or presented as quantum-resistant cryptography.

## Documentation

- `MASTERPLAN.md` — research stages and milestones.
- `NORTH_STAR.md` — research question and principles.
- `research/MATHEMATICAL_STEP_1_STATE_SPACE.md` — state-space definition.
- `research/MATHEMATICAL_STEP_2_ALGEBRA_AND_ACTION.md` — matrix algebra and spatial action.
- `research/MATHEMATICAL_STEP_3_DYNAMICS_REVERSIBILITY_INVARIANTS.md` — transport derivation and invariant audit.
- `research/MATHEMATICAL_FOUNDATION_IMPLEMENTATION.md` — implemented equations and numerical scope.\n- `research/MATHEMATICAL_FOUNDATION_CONTACT_CLOSURE.md` — support-face classification and proved no-slip compatibility.
- `research/IMPLEMENTATION_TRACEABILITY.md` — equations-to-code-to-tests map.
- `research/LITERATURE_AND_NOVELTY_AUDIT.md` — preliminary prior-work comparison.
- `research/RELEASE_AUDIT_v0.1.0.md` — release scope, reproducibility and Zenodo checklist.
- `paper/SABNAM_v0.1.0_software_note.md` — versioned software research note.
- `tests/` — automated tests.

## Citation

Cite the archived version using its Zenodo DOI once Zenodo assigns it. Before a DOI exists, cite the versioned GitHub source:

> Safarujjaman, M. (2026). *SABNAM: Oloid-Inspired Geometric-Algebraic Mathematics Research* (Version 0.1.0) [Computer software]. https://github.com/AssayFlux/Sabnam

The repository includes `CITATION.cff` and `.zenodo.json` metadata. The DOI field is intentionally not fabricated; add the actual Zenodo concept/version DOI after successful archival.

## License and authorship

The software is distributed under the MIT License. SABNAM is authored by **Md Safarujjaman** and maintained in the AssayFlux repository namespace. Third-party mathematical results remain attributable to their original sources.
