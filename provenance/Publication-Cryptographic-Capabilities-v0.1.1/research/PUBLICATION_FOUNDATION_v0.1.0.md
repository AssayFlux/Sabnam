# SABNAM v0.1.0 — Mathematics Foundation and Publication Dossier

**Author:** Md Safarujjaman  
**Version:** 0.1.0  
**Project:** SABNAM — Spatial Algebra and Bidirectional Nonlinear Analytical Mechanics  
**Development branch:** `Alpha`  
**Publication branch:** `Publication/Mathmatics-Foundation/v0.1.0`  
**Status:** prepared for external scholarly scrutiny; not peer reviewed

## 1. Research identity and purpose

SABNAM is an independent mathematical and computational research project. Version 0.1.0 freezes a foundation in convex geometry, rigid-body configuration and contact kinematics, reduced mechanics, matrix representation and transport, topology of a restricted contact-axis loop, regularized contact dynamics, finite-contact impact computation, and reproducible numerical assessment.

The project is independent in authorship and development. That does not make every mathematical ingredient new: its claims are classified against prior literature and standard theory. The v0.1.0 contribution is an auditable research framework, explicit model-specific derivations, reference implementations, tests, numerical evidence and traceability—not an assertion that a new mathematical discipline has been established.

## 2. Abstract

We define an oloid as the convex hull of two congruent circles in perpendicular planes and derive its minimum support function and active exposed-face classification. On (SE(3)), we formulate spatial-twist point and segment no-slip compatibility. We separate two reduced mass idealizations and distinct computational models: supplied-wrench Newton–Euler acceleration, regularized finite-site compliant contact, and finite-contact frictionless Newton-restitution impact. We represent complex (2\times2) matrices in the Pauli basis and implement the standard (SU(2)) lift and unitary-conjugation action. For closed nondegenerate planar contact-axis loops, we use the standard degree/winding number. We document why the current transport is endpoint-factorized and why the available mechanical data do not select a unique internal (SU(2)) connection. Proof statements are scoped to explicit hypotheses; numerical results are tied to exact commits, configurations and artifacts. No experimental validation, generally novel theorem, cryptographic hardness or post-quantum security is claimed.

## 3. Mathematical definitions

For radius (r>0), define
[
C_1=\{(x,y,0):x^2+(y+r/2)^2=r^2\},\quad
C_2=\{(0,y,z):(y-r/2)^2+z^2=r^2\},\quad
B=\operatorname{conv}(C_1\cup C_2).
]
For (q=(q_x,q_y,q_z)), the minimum support value is
[
h_B^-(q)=\min\left\{
-\frac r2q_y-r\sqrt{q_x^2+q_y^2},\frac r2q_y-r\sqrt{q_y^2+q_z^2}
\right\}.
]
For pose (T=(R,p)\in SE(3)) and world support normal (n), the signed gap is
[
g(T;n)=n\cdot p+h_B^-(R^Tn).
]
The convention is (g\geq0) for nonpenetration and (g=0) at contact.

With spatial twist (widehat\xi_s=\dot T T^{-1}), a fixed body point has velocity (dot x=\omega_s\times x+v_s). On a nondegenerate straight segment (x(s)=x_0+sd), (d\ne0), one spatial twist satisfies ideal no-slip everywhere iff
[
\omega_s\times d=0,\qquad v_s=-\omega_s\times x_0.
]
This is a kinematic compatibility statement, not a force law.

For Pauli matrices (sigma_j), write (X=aI+w\cdot\sigma). The implemented standard transport is
[
\Omega_s=-\frac i2\omega_s\cdot\sigma,\quad
\dot U=\Omega_sU,\quad
X(t)=U(t)X(0)U(t)^\dagger.
]
This is reversible endpoint-dependent conjugation, not a one-way map or a cryptographic hardness assumption.

For a continuous, closed, nonzero planar unit contact-axis loop,
[
W=\frac1{2\pi}\int_0^T n\cdot(\hat d\times\dot{\hat d})\,dt\in\mathbb Z.
]
The integer and homotopy invariance are standard degree theory; the descriptor is undefined outside the stated loop domain.

## 4. Included mathematical and computational layers

- Explicit convex-hull geometry, support formula, minimizers and point/segment exposed-face classification.
- Spatial (SE(3)) conventions and instantaneous point/segment no-slip compatibility.
- Published oloid contact-curve and contact-segment identities implemented as attributed reproductions/regression targets.
- Two separate one-coordinate mechanics models: two thin uniform laminae and a homogeneous solid convex hull.
- Supplied-wrench Newton–Euler acceleration evaluator.
- Regularized finite-site compliant-contact ODE with model-scoped well-posedness analysis.
- Finite-contact frictionless instantaneous Newton-restitution LCP.
- Complex matrix and Pauli algebra, standard (SU(2)) transport and inverse.
- Closed-loop contact-axis degree/winding estimator with domain checks.
- Tests, worked examples, deterministic benchmarks, generated figures, proof audit, literature audit, bibliography and reproducibility records.

These models are not interchangeable. A penalty ODE is not exact rigid Coulomb contact. The frictionless impact LCP is not persistent contact or a frictional hybrid solver. The Newton–Euler evaluator does not infer unknown contact reactions.

## 5. Claim classification

| Item | Status | Classification |
|---|---|---|
| Oloid support function | Derived for declared coordinates | Model-specific convex-analytic derivation |
| Point/segment exposed-face classification | Proved for every nonzero support direction under the body definition | Model-specific proposition; no broad novelty claim |
| Segment no-slip criterion | Necessary and sufficient under straight-segment and spatial-twist assumptions | Rigid-body kinematics |
| Constant contact-segment length and published contact curves | Reproduced and tested | Prior result; credit Kuleshov et al. |
| Reduced Lagrangian equations | Implemented for two declared mass models | Classical mechanics and model-specific calculation |
| SU(2)/Pauli representation and conjugation | Implemented | Established representation theory |
| Endpoint factorization | Proved for this conjugation law | Standard group-action consequence |
| Winding/degree | Implemented only on valid closed planar loops | Standard topology |
| Regularized ODE well-posedness | Conditional on stated regularity and boundedness assumptions | Standard ODE theorem applied to declared vector field |
| Finite frictionless impact LCP | Implemented for finite candidate contacts | Standard complementarity formulation |
| Generally novel theorem / new discipline | Not established | No claim |
| Cryptographic hardness / post-quantum security | Not present | Deferred research phase |

## 6. Proof and numerical evidence policy

Every claim is indexed by statement, hypotheses, proof route, implementation location, tests or numerical evidence, and limitations in [the Proof and Claim Register](PROOF_AND_CLAIM_REGISTER_v0.1.0.md). Passing tests support only tested software properties; they do not prove a theorem. Internal author review is not independent peer review.

The numerical report preserves adverse evidence: the rotated high-condition-number inertia family shows approximately 4.63% relative error at condition number (10^8). Smooth RK4 refinement and stiffness results are local diagnostics, not global convergence or stiff-stability theorems. Exact run IDs, commits, configurations and artifact identifiers are recorded in the numerical and execution reports.

## 7. Literature and novelty position

Dirnböck and Stachel (1997) treat oloid geometry and development. Kuleshov, Hubbard, Peterson and Gede (2011) directly study horizontal-plane oloid motion, integrable no-slip constraints and contact trajectories. Huisman (2026) is the source for the homogeneous-solid oloid inertia tensor used by one model. Sobolev et al. (2023) place rolling-body path design in a wider contemporary context. SU(2), Pauli matrices, rigid-body twists, winding degree, Lagrangian mechanics, ODE well-posedness and complementarity are established mathematics.

The targeted literature audit is not exhaustive and cannot prove absence of prior art. No generally new theorem has passed independent novelty review. The defensible contribution is a traceable, reproducible mathematical/computational reference with explicit boundaries and attribution.

## 8. Explicit exclusions

- Physical specimen testing, material characterization, traction/friction calibration and experimental validation are outside v0.1.0 scope.
- No full 3D hybrid unilateral contact-and-impact solver is claimed.
- No uniquely physically derived internal (SU(2)) connection is claimed.
- No path-history memory is claimed for endpoint-factorized conjugation.
- No cryptographic primitive, key exchange, signature, encryption scheme, hardness reduction, attack-cost estimate or post-quantum security claim is included.

## 9. Next phase: security and post-quantum exploration

The next phase is separate from this foundation. It must first define a finite bit-level computational problem: input/output encoding, parameter generation, correctness, adversary capabilities, classical and quantum oracle access, success probability, asymptotic cost model, reduction target, concrete parameters, implementation leakage model and independent cryptanalysis criteria.

A continuous reversible transformation, complex-valued state, geometric winding number or SU(2) action is not by itself a hard computational problem. Reversibility often makes inversion easier, not harder. Security requires a demonstrable computational asymmetry or a reduction to a well-studied hard problem. v0.1.0 supplies mathematical infrastructure only.

## 10. External review request

An independent specialist is asked to verify the support function and boundary cases; audit the segment no-slip iff proof and frame conventions; compare reduced Lagrangian derivations with primary oloid literature; verify compliant ODE hypotheses; assess the finite LCP formulation and degeneracies; check endpoint factorization and winding conditions; identify missing prior art; and recommend whether this is suitable as a software note, expository article or original research article.

Zenodo provides archival persistence and a DOI; it does not itself certify peer review or mathematical novelty. Journal or other publication-house review is a separate process.

## 11. Reproduction

```bash
python -m pip install -e ".[dev]" build twine
python -m pytest
python scripts/reproduce_examples.py
python benchmarks/run_benchmarks.py --output benchmark-results/results.json
python paper/figures/generate_figures.py --benchmark-json benchmark-results/results.json --output-dir benchmark-results/figures
python -m build
python -m twine check dist/*
```
