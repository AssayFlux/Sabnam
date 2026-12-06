# SABNAM — Worked Examples, Operation and Intended Use

**Document ID:** SABNAM-GUIDE-02  
**Date:** 2026-12-05  
**Status:** Guide to the consolidated mathematical/computational reference on Alpha  
**Author:** Md Safarujjaman

## 1. What SABNAM models

SABNAM places a rigid oloid pose and an internal matrix state in one research framework. It then asks what the exact contact geometry permits, what the standard matrix transport records, and whether contact history supplies additional mathematically meaningful information.

The controlling formal model is collected in `research/SABNAM_COMPLETE_MATHEMATICAL_REFERENCE.md`; the detailed contact-reduced derivations remain in `research/SABNAM_CONTACT_REDUCED_THEORY.md`. Its ingredients are established mathematics; no theorem-level novelty or cryptographic security is claimed.

## 2. The model at a glance

- Pose: (T=(R,p)\in SE(3)).
- Body: convex hull of two perpendicular generating circles.
- Support plane: (P=\{x:n\cdot x=0\}).
- Contact mode: point or segment.
- Internal state: (X\in M_2(\mathbb C)).
- Matrix transport: (\dot X=[-\frac i2\omega_s\cdot\sigma,X]).
- Segment contact: the admissible angular velocity is parallel to the contact segment.
- Closed contact-axis path: a winding number can be computed as a separate topological descriptor.

See `docs/SABNAM_RESEARCH_ARCHITECTURE.md` for the consolidated dependency diagrams and `research/COMPUTATIONAL_REPRODUCIBILITY.md` for the complete run protocol.

## 3. Worked example A — Complex scalar rotation

The scalar reference flow is
\[
\dot z=i\omega z,\qquad z(t)=z(0)e^{i\omega t}.
\]
For (z(0)=3+4i), (omega=2) rad/s and (t=0.25) s, the angle is (0.5) rad and
\[
z(t)=(3+4i)(\cos0.5+i\sin0.5)
\approx0.7150+4.9486i.
\]
The magnitude remains (5). Applying the inverse angle returns the initial value. This is standard complex rotation, implemented in `complex_flow.py`.

Run:
```bash
python -m pytest tests/test_complex_flow.py
```

## 4. Worked example B — Matrix transport

For a rotation through angle (	heta) about the (z)-axis,
\[
U=\begin{pmatrix}e^{-i\theta/2}&0\\0&e^{i\theta/2}\end{pmatrix}.
\]
With (X_0=\sigma_x),
\[
X_1=UX_0U^\dagger
=\cos\theta\,\sigma_x+\sin\theta\,\sigma_y.
\]
At (	heta=0.5), the off-diagonal entries are (e^{\mp i0.5}). The eigenvalues remain (+1,-1). This is the standard SU(2) adjoint action, not a new algebra.

The API is in `transport.py`; tests are in `tests/test_algebra_transport.py`.

## 5. Worked example C — Segment-contact twist

For a horizontal support plane, choose the reference orientation (R_y(-\pi/4)), and translate the body vertically until the support gap is zero. The support face is a segment with endpoints (x_0,x_1). Let
\[
\hat d=\frac{x_1-x_0}{\|x_1-x_0\|},\qquad \omega_s=\hat d.
\]
Then
\[
v_s=-\omega_s\times x_0.
\]
The complete segment is instantaneously no-slip. Because both endpoints lie in the horizontal plane, (omega_s) is horizontal and (v_s) is vertical.

Run the reproducible implementation:
```bash
python examples/segment_contact_twist.py
```
This is an instantaneous kinematic example, not a force-driven simulation. The proof is Proposition 1 in `research/SABNAM_CONTACT_REDUCED_THEORY.md`.

## 6. Worked example D — Contact-axis winding

For a closed planar unit-vector loop (hat d(t)), define
\[
W=\frac1{2\pi}\int n\cdot(\hat d\times\dot{\hat d})\,dt\in\mathbb Z.
\]
A counterclockwise unit circle has (W=+1); the reversed loop has (W=-1); a contractible loop has (W=0).

Run the synthetic API demonstration:
```bash
python examples/contact_axis_winding.py
```

Run the published oloid one-cycle calculation:
```bash
python examples/published_contact_axis.py
```

The published contact axis is evaluated directly by `oloid_contact_axis_direction`. Its winding is zero, proved in Proposition 4 of the contact-reduced theory. The synthetic circle example only demonstrates positive/negative winding values for the estimator; it is not a physical oloid path. The result does not classify arbitrary initial conditions, repeated/mixed contact modes or other rolling surfaces.

The sampled implementation rejects open curves, nonplanar axes, zero vectors and antipodal adjacent samples. Sampling must be sufficiently dense to avoid aliasing.

## 7. What the internal matrix remembers — and what it cannot remember

The matrix state evolves only through orientation:
\[
X(T)=U(T)X(0)U(T)^\dagger.
\]
Consequently, if the orientation returns to its initial value, then (X) returns to its initial value. Translation and the detailed contact-axis path are not stored in (X). This endpoint-factorization result is proved in the contact-reduced theory.

The winding number is a separate path descriptor. It does not modify (X), and it is not a cryptographic key or hardness measure.

## 8. Current software map

| Module | Functionality |
|---|---|
| `complex_flow.py` | Complex scalar rotation and inverse |
| `algebra.py` | Complex 2×2 matrix operations and Pauli coordinates |
| `transport.py` | SU(2) lifts, conjugation, inverse and constant-rate transport |
| `geometry.py` | Oloid support geometry, gap and instantaneous no-slip kinematics |
| `rolling.py` | Contact-face classification, no-slip twist, published trajectory formulas and contact-axis winding |
| `examples/segment_contact_twist.py` | Instantaneous segment-contact worked example |
| `examples/contact_axis_winding.py` | Synthetic planar winding example |
| `dynamics.py` | Newton–Euler supplied-wrench and reduced Lagrangian mechanics |
| `compliant_contact.py` | Regularized finite-site compliant ODE |
| `integration.py` | Adaptive RK4 step-doubling for the compliant ODE |
| `rigid_impact.py` | Finite-contact frictionless instantaneous impact LCP |

Run the complete suite:
```bash
python -m pip install -e ".[dev]"
python -m pytest
```

## 9. Scientific status

**Proved for the stated model:** segment-contact twist reduction; endpoint factorization of orientation-only conjugation; integer and homotopy invariance of the winding number for closed planar axis loops.

**Reproduced from prior literature:** oloid contact-point separation and published contact trajectories.

**Implemented and tested:** reference algebra, transport, contact geometry, instantaneous constraints and sampled winding diagnostic.

**Still open:** winding reachability beyond the published one-cycle branch; a general rigid Coulomb hybrid solver; point/segment transition dynamics; broader independent numerical benchmarking; a genuinely novel law or theorem; independent review. Physical specimen validation is explicitly out of scope.

## 10. Intended use and prohibited inference

The package is useful for mathematical education, reproducible kinematic experiments and research into contact geometry. It is not a validated cryptographic primitive. Reversibility, matrix invariants and winding numbers do not imply computational hardness or post-quantum security. Do not use SABNAM to protect real data.

## 11. Reading order

1. `README.md`
2. `research/SABNAM_COMPLETE_MATHEMATICAL_REFERENCE.md`
3. `research/MATHEMATICAL_STEP_1_STATE_SPACE.md`
3. `research/MATHEMATICAL_STEP_2_ALGEBRA_AND_ACTION.md`
4. `research/MATHEMATICAL_STEP_3_DYNAMICS_REVERSIBILITY_INVARIANTS.md`
5. `research/SABNAM_CONTACT_REDUCED_THEORY.md`
6. `docs/SABNAM_MATHEMATICAL_ARCHITECTURE.md`
7. `research/LITERATURE_AND_NOVELTY_AUDIT.md`


## Example: generic Newton–Euler acceleration

Run `python examples/rigid_body_dynamics.py`. It evaluates translational and angular acceleration for a generic rigid body from a supplied external wrench. It is intentionally not called an oloid simulation: the oloid's mass distribution and contact reactions have not yet been closed.


## Example: reduced one-coordinate oloid dynamics

Run python examples/oloid_reduced_dynamics.py. This integrates the ideal gravity-driven Lagrangian for two uniform thin disks using fixed-step RK4 and reports the maximum energy drift. It is a reduced branch model; do not confuse its thin-lamina mass model with the homogeneous solid convex hull.


## Example: homogeneous-solid oloid mechanics

Run python examples/oloid_solid_dynamics.py. This uses the published Huisman (2026) inertia tensor for a uniform-density solid convex-hull oloid and integrates the reduced one-coordinate Lagrangian. The tensor is prior art and is attributed in the theory note.

## Example: two-contact reaction and friction demand

Run python examples/oloid_contact_reactions.py. This reconstructs the two point-contact reactions for both mass models and minimizes the maximum Coulomb ratio over the internal self-stress parameter. The returned coefficient is a theoretical sticking requirement, not a measured material property.

## Example: reconstructed 3D pose

Run python examples/oloid_3d_pose.py. This integrates the quaternion orientation and centre-of-mass position along the reduced one-coordinate branch. The test suite checks that both contact points remain on the plane and have zero instantaneous material-point velocity. The trajectory remains conditional on the ideal two-contact branch and does not cross contact-mode transitions.

**Still open:** quantitative reproduction of the ENOC 2011 speed-waveform plot with recoverable initial conditions; unilateral contact transitions and impacts; thin-shell mass model; a genuinely novel law or theorem; independent review. Physical specimen validation is out of scope.
