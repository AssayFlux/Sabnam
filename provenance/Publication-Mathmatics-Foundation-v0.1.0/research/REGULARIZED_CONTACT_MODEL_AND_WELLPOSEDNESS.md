# Regularized 3-D Multi-Contact Model: Equations, Solver and Well-Posedness

**SABNAM / Alpha**  
**Model class:** compliant finite-site contact with regularized sliding friction  
**Status:** implemented reference model; mathematical well-posedness result for the stated ODE; not a rigid impact solver and not specimen-calibrated

## 1. Purpose and model boundary

This note defines the first time-evolving 3-D multi-contact model in SABNAM. It is deliberately a compliant penalty model. It has a unique continuous trajectory under the assumptions below. It does not implement instantaneous impact impulses, rigid unilateral complementarity, a set-valued static Coulomb branch, or automatic physical identification of a manufactured oloid's contact patch.

The model is useful as a reproducible numerical baseline and as a mathematical object with a tractable global existence-and-uniqueness theorem. It must not be described as solving the general rigid Coulomb impact problem.

## 2. State, geometry and conventions

Let the body have mass m > 0, positive-definite constant body-frame inertia I, centre-of-mass position p in R^3, world-frame centre velocity v, unit quaternion q in S^3, and body-frame angular velocity omega.

The quaternion is scalar-first and maps body vectors to world vectors. The rotation it represents is denoted R(q). For a finite set of body-fixed contact sample points b_j and a finite set of fixed support planes (n_l,d_l), with |n_l|=1, the gap is

\[
g_{j\ell}(p,q)=n_\ell\cdot(p+R(q)b_j)-d_\ell.
\]

The admissible half-space is g >= 0. Define penetration and contact-point velocity by

\[
\delta_{j\ell}=(-g_{j\ell})_+,
\qquad
u_{j\ell}=v+R(q)(\omega\times b_j),
\]
\[
u_n=n_\ell\cdot u_{j\ell},\qquad
u_t=u_{j\ell}-u_n n_\ell.
\]

The code sums each supplied body sample against each supplied plane. The user must choose the sample set; it is not inferred as a continuum traction distribution.

## 3. Constitutive law

Choose fixed constants

\[
k>0,\quad c\ge0,\quad \mu\ge0,\quad
\ell>0,\quad v_s>0.
\]

Here k is penalty stiffness, c is normal damping, mu is a friction coefficient, ell is a penetration regularization length, and v_s is a slip-speed regularization.

For each sample-plane pair, define

\[
a(\delta)=\frac{\delta}{\delta+\ell},
\]
\[
N=k\delta+c\,a(\delta)(-u_n)_+,
\]
\[
T=-\mu N\frac{u_t}{\sqrt{\|u_t\|^2+v_s^2}},
\qquad
F=Nn+T.
\]

This law is continuous and locally Lipschitz. It has a smooth regularized sliding response but no exact static-friction set-valued branch. In particular, T tends to zero with u_t and cannot enforce exact sticking at nonzero tangential constraint demand.

The contact wrench about the centre of mass is

\[
F_{\rm all}=\sum_{j,\ell}F_{j\ell},
\qquad
\tau_{\rm body}=\sum_{j,\ell}b_j\times R(q)^TF_{j\ell}.
\]

The equations of motion are

\[
\dot p=v,\qquad
m\dot v=mg+F_{\rm all},
\]
\[
I\dot\omega+\omega\times(I\omega)=\tau_{\rm body},
\qquad
\dot q=\frac12q\otimes(0,\omega).
\]

No impact reset is applied. A fast contact transient is resolved by the penalty dynamics and therefore depends on stiffness, damping and time-step resolution.

## 4. Dissipation identity

For each contact pair, let

\[
V_{j\ell}=\frac12k\delta_{j\ell}^2.
\]

Where g < 0, delta-dot = -u_n; where g > 0, both the penalty force and V vanish. The spring contribution N_s = k delta satisfies

\[
N_su_n+\dot V_{j\ell}=0.
\]

The damping contribution has power

\[
c\,a(\delta)(-u_n)_+u_n\le0,
\]

and the regularized tangential force has power

\[
T\cdot u_t
=-\mu N\frac{\|u_t\|^2}{\sqrt{\|u_t\|^2+v_s^2}}\le0.
\]

Consequently, for constant gravity and no other applied loads, the total energy

\[
E=\frac12m\|v\|^2+
\frac12\omega^TI\omega
-mg\cdot p+
\sum_{j,\ell}\frac12k\delta_{j\ell}^2
\]

satisfies

\[
\boxed{\dot E\le0.}
\]

This is a dissipation result for this compliant law, not for every rigid multi-contact impact law.

## 5. Global existence and uniqueness theorem

**Theorem.** Fix finite contact-site and plane sets, m > 0, a symmetric positive-definite body inertia I, constant gravity g, and finite parameters k > 0, c >= 0, mu >= 0, ell > 0 and v_s > 0. For every initial state with q(0) in S^3, the equations in Section 3 have a unique solution for all t >= 0. The solution remains on S^3.

**Proof.**

1. The map q -> R(q) is smooth on S^3. The gap is smooth in (p,q), and delta = max(-g,0) is locally Lipschitz. The map delta -> delta/(delta+ell) is globally Lipschitz on delta >= 0 because ell > 0. The positive-part map is Lipschitz. The regularized tangential map u_t -> u_t/sqrt(||u_t||^2+v_s^2) is smooth with bounded derivative. Finite sums preserve local Lipschitz continuity. Thus the first-order vector field on R^3 × S^3 × R^3 × R^3 is locally Lipschitz and gives a unique maximal local solution.

2. Quaternion norm is preserved. Since q-dot = (1/2)q⊗(0,omega), the scalar product of q with q-dot is zero; hence d(||q||^2)/dt = 0. Therefore q remains on the compact unit sphere.

3. On every finite interval, R(q) and every R(q)b_j are bounded. The penetration satisfies delta <= C(1+||p||), and the normal speed satisfies |u_n| <= C(||v||+||omega||). Since 0 <= a(delta) <= 1 and ||T|| <= mu N, the total contact force and torque obey a bound
\[
\|F_{\rm all}\|+\|\tau_{\rm body}\|
\le C(1+\|p\|+\|v\|+\|\omega\|),
\]
where C depends only on the fixed model data and finite contact sets.

4. The translational equations therefore give a linear-growth bound for the derivatives of p and v in terms of 1+||p||+||v||+||omega||. For angular velocity, take the derivative of rotational kinetic energy:
\[
\frac{d}{dt}\left(\frac12\omega^TI\omega\right)
=\omega\cdot\tau_{\rm body},
\]
because omega · (omega × I omega) = 0. Positive definiteness of I makes the rotational kinetic-energy norm equivalent to ||omega||^2. The torque bound consequently gives an upper differential bound for ||omega|| in terms of 1+||p||+||v||+||omega||.

5. Combining these inequalities gives, in the upper-Dini-derivative sense,
\[
D^+Y(t)\le C(1+Y(t)),
\quad
Y=1+\|p\|+\|v\|+\|\omega\|.
\]
Gronwall's inequality bounds Y on every finite time interval. Thus no component of the state can blow up in finite time.

6. A locally Lipschitz ODE solution can be continued while its state remains in a compact subset of its domain. The finite-time bound and compactness of S^3 therefore rule out a finite maximal existence time. The local uniqueness from Step 1 extends to all t >= 0. This proves global existence and uniqueness. ∎

**Scope of theorem.** The result is for the specific compliant finite-site law above. It does not imply uniqueness of rigid Coulomb contact forces, simultaneous impact impulses, stick/slip mode sequences, or a continuum segment traction field. It is not a theorem about a measured specimen until its contact sites and parameters are independently identified.

## 6. Numerical implementation

The reference implementation is src/sabnam/compliant_contact.py. It provides:

- scalar-first quaternion rigid-body state;
- multiple fixed support planes;
- multiple body-fixed contact samples;
- normal penalty and damping forces;
- regularized sliding friction;
- summed contact force and body torque;
- fourth-order Runge–Kutta time stepping with quaternion normalization;
- per-step contact diagnostics, kinetic energy and penalty energy.

Run the tests with

\`\`\`bash
python -m pytest tests/test_compliant_contact.py
\`\`\`

The integrator is fixed-step RK4, not an adaptive event-driven impact integrator. Stiff penalty parameters require sufficiently small steps. Energy monotonicity is a property of the continuous model; a finite-step RK method can show numerical energy error.

## 7. Remaining mechanics work

This implementation does not close the original hybrid-impact gate. Remaining work includes:

1. exact rigid unilateral complementarity and set-valued sticking;
2. event localization and simultaneous impact impulse selection;
3. convergence and stability studies over stiffness/damping and step size;
4. benchmark comparison against an independent contact solver;
5. replacing generic sample points with the measured oloid support/contact geometry;
6. specimen-specific calibration and held-out physical validation.

The actual oloid's material, contact patch, compliance, surface friction and inertia must be measured. No values in the software defaults are presented as specimen measurements.

## 8. Research claim

The theorem is a rigorous well-posedness result for the explicitly defined regularized ODE. Its ingredients—locally Lipschitz ODE theory, Gronwall continuation and dissipative contact mechanics—are standard. The theorem is not represented as a novel mathematical discovery. Independent novelty review remains necessary for any stronger SABNAM claim.
