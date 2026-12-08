# F5 Regularized Contact ODE — Proof and Code-Correspondence Audit

**Branch:** `Publication/Novel-Theorem/v0.1.2`  
**Archived mathematical source blob:** `2897e5eeb9846f2e0659f6ede7de3137961a0f02`  
**Archived implementation blob:** `052e9939981aacf2f710886eef2529500c890fce`  
**Status:** mathematical proof reviewed and conditionally verified for the stated finite-site regularized ODE; code correspondence inspected; no claim about rigid Coulomb contact.

## 1. Model and assumptions

The state is ((p,v,q,\omega_b)), with (m>0), symmetric positive-definite body inertia I, scalar-first unit quaternion q, finite body sample set (b_j), finite fixed support-plane set ((n_\ell,d_\ell)), and finite parameters
[
k>0,\quad c\ge0,\quad \mu\ge0,\quad \ell>0,\quad v_s>0.
]
Plane normals are unit length after normalization. The implementation stores world position/linear velocity, body angular velocity/inertia, and a body-to-world quaternion.

For each sample-plane pair:
[
g=n\cdot(p+R(q)b)-d,\quad
\delta=(-g)_+,\quad
u=v+R(q)(\omega_b\times b),
]
[
u_n=n\cdot u,\quad u_t=u-u_n n,
\quad a(\delta)=\frac{\delta}{\delta+\ell},
]
[
N=k\delta+c a(\delta)(-u_n)_+,
\quad
T=-\mu N\frac{u_t}{\sqrt{\|u_t\|^2+v_s^2}},
\quad F=Nn+T.
]

The model is a compliant penalty ODE. It is not exact rigid unilateral contact, set-valued Coulomb friction, or an impact reset model.

## 2. Dissipation identity

For each contact pair define (V_c=\tfrac12 k\delta^2). Almost everywhere on the state trajectory:
- when (g<0), (dot\delta=-u_n);
- when (g>0), (delta=N=V_c=0);
- at the boundary, the positive-part chain rule holds almost everywhere.

The spring power cancels:
[
(k\delta n)\cdot u+\dot V_c
=k\delta u_n-k\delta u_n=0
]
on the penetrated region. The damping power is
[
c a(\delta)(-u_n)_+u_n\le0.
]
The tangential power is
[
T\cdot u_t
=-\mu N\frac{\|u_t\|^2}{\sqrt{\|u_t\|^2+v_s^2}}\le0.
]
Summing over the finite contact pairs and adding gravitational potential (-mg\cdot p) yields
[
\dot E\le0
]
for the continuous ODE with constant gravity and no other applied loads. This is a continuous-time inequality; a finite-step RK integrator need not be exactly energy monotone.

## 3. Local Lipschitz property

The vector field is locally Lipschitz on the state manifold:
- q ↦ R(q) is polynomial/smooth in quaternion components;
- the gap and contact velocity are smooth in the state;
- (x\mapsto x_+) is Lipschitz;
- (a(\delta)=\delta/(\delta+\ell)) has derivative (\ell/(\delta+\ell)^2\le1/\ell);
- (u_t\mapsto u_t/\sqrt{\|u_t\|^2+v_s^2}) is smooth with bounded derivative because (v_s>0);
- finite sums preserve local Lipschitz continuity;
- the rigid-body angular acceleration uses the fixed inverse SPD inertia.

Thus Picard–Lindelöf gives a unique maximal local solution. The strict assumptions ℓ>0 and (v_s>0) are essential to the stated regularity argument.

## 4. Quaternion invariant

With scalar-first q and body angular velocity,
[
\dot q=\tfrac12q\otimes(0,\omega_b).
]
Right multiplication by a pure quaternion is skew with respect to the Euclidean inner product, so
[
\frac d{dt}\|q\|^2=2q\cdot\dot q=0.
]
Hence initial (q\in S^3) remains on (S^3). This is an invariant of the continuous ODE. The implementation additionally normalizes the quaternion at Runge–Kutta intermediate and output stages to control floating-point drift; that projection is a numerical implementation detail, not part of the continuous proof.

## 5. Global continuation bound

On (S^3), R(q) is bounded and orthogonal. With finitely many fixed samples and planes:
[
\delta\le C(1+\|p\|),\qquad
|u_n|\le C(\|v\|+\|\omega_b\|).
]
Since (0\le a\le1) and
[
\left\|\frac{u_t}{\sqrt{\|u_t\|^2+v_s^2}}\right\|\le1,
]
there is a constant C depending only on fixed model data such that
[
\|F_{all}\|+\|\tau_b\|
\le C(1+\|p\|+\|v\|+\|\omega_b\|).
]
For the rotational equation
[
I\dot\omega_b+\omega_b\times(I\omega_b)=\tau_b,
]
the gyroscopic term does no work:
[
\frac d{dt}\frac12\omega_b^TI\omega_b
=\omega_b\cdot\tau_b.
]
Positive definiteness of I makes the kinetic-energy norm equivalent to ∥ω_b∥². Combining this with the translational equations yields an upper-Dini-derivative estimate
[
D^+Y\le C(1+Y),\qquad
Y=1+\|p\|+\|v\|+\|\omega_b\|.
]
Gronwall bounds Y on every finite time interval. Together with quaternion norm preservation, no finite-time escape is possible. The local solution therefore extends uniquely for all (t\ge0).

This continuation proof is valid for the finite-site regularized law under the assumptions above. It does not prove well-posedness for a continuum contact patch or set-valued rigid Coulomb contact.

## 6. Implementation correspondence

The archived `src/sabnam/compliant_contact.py` was inspected:
- `_validate_planes`: normalizes plane normals and offsets;
- `ContactParameters.__post_init__`: enforces finite parameter values and the required signs;
- `_contact_forces`: computes gap, normal/tangential velocity, penetration, activation, normal penalty/damping, regularized tangential force and finite sums;
- `_rhs`: computes translational and body-frame rotational acceleration and uses right quaternion multiplication by body angular velocity;
- `_energies`: computes translational/rotational kinetic energy, penalty energy and gravitational potential;
- `integrate_compliant_contacts`: uses fixed-step RK4 and quaternion normalization.

The code and theorem use the same intended frame convention: world position/linear velocity and plane data; body angular velocity and inertia; body-to-world quaternion. The force and torque transformations agree with this convention.

### Numerical-method qualification

The integrator is fixed-step RK4 with quaternion normalization at intermediate stages. The continuous ODE theorem does not prove a global error bound or fourth-order convergence for every projected implementation detail. Step-refinement, stiff-parameter stability, and comparison against an independent integrator remain numerical obligations.

## 7. Open code and adversarial checks

Still required:
1. inspect `_matrix3` and `_inverse_spd` for symmetry/SPD validation and conditioning behaviour;
2. test zero damping, zero friction, zero penetration, grazing (g=0), zero tangential speed, large finite penetration and large angular velocity;
3. test multiple planes and duplicate/redundant sample-plane pairs;
4. verify continuous energy dissipation against high-accuracy integration (not merely fixed-step monotonicity);
5. perform step refinement for stiff and non-stiff parameter regimes;
6. compare force/torque results against an independent implementation;
7. ensure the public API documentation consistently states that this is a regularized compliant model.

## 8. Verdict

The written global existence/uniqueness proof is mathematically coherent for the stated finite-dimensional regularized ODE. The code inspected implements the declared force law and frame convention. This is a **conditionally verified model-specific ODE theorem**, not a new general contact-mechanics theorem. The remaining numerical and independent code checks are open. No rigid Coulomb, impact, specimen-validation, or cryptographic conclusion follows.
