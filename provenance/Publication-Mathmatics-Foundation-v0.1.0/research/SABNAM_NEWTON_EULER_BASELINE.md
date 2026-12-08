# SABNAM — Newton–Euler Mechanics Baseline

**Document:** SABNAM-NE-01  
**Branch:** Alpha  
**Status:** Standard rigid-body mechanics formulated for SABNAM's coordinate conventions; not an oloid-specific discovery  
**Date:** 2026-12-05

## 1. Purpose and scope

The previous reference model specifies ideal no-slip kinematics but supplies angular velocity as input. It therefore cannot predict motion from gravity and contact forces. This note adds the standard Newton–Euler baseline. A separate reduced-branch routine now reconstructs two-contact reactions from the selected Lagrangian model; it is documented in SABNAM_OLOID_REDUCED_LAGRANGIAN.md and does not close the general 3D contact problem.

This is deliberately a **general rigid-body equation layer**. It does not yet solve the oloid's unilateral contact, distributed segment traction, friction cone, impacts, or contact-mode transitions. The generic Newton–Euler module accepts an externally determined wrench. It must not be described as a complete oloid simulator. The separate reduced branch computes ideal two-contact reactions and minimum Coulomb demand for two specified mass models, then reconstructs a 3D pose; it does not handle unilateral mode changes, impacts or arbitrary segment traction.

## 2. Frames and state

Let the centre-of-mass state be \((c,v,R,\omega)\), where:
- \(c,v\in\mathbb R^3\) are world-frame centre-of-mass position and velocity;
- \(R\in SO(3)\) maps body coordinates to world coordinates;
- \(\omega\in\mathbb R^3\) is world-frame angular velocity;
- \(m>0\) is total mass;
- \(I_b\) is the constant symmetric positive-definite inertia tensor about the centre of mass, expressed in body coordinates.

Then
\[
I_w=R I_b R^T,\qquad H_w=I_w\omega.
\]
For total applied force \(F_a\), applied torque \(\tau_a\) about the centre of mass, and gravitational acceleration \(g\), the world-frame balance laws are
\[
m\dot v=F_a+mg,\qquad \dot H_w=\tau_a.
\]
Since \(I_w\) changes with orientation, differentiating \(H_w=I_w\omega\) gives
\[
\dot I_w\,\omega=\omega\times(I_w\omega).
\]
Therefore
\[
\boxed{\dot\omega=I_w^{-1}\left(\tau_a-\omega\times(I_w\omega)\right).}
\]
The pose kinematics are
\[
\dot c=v,\qquad \dot R=\widehat\omega R.
\]

The implementation returns \((\dot v,\dot\omega)\), the net force and the applied torque. Gravity is included in the net force. The inertia tensor is rotated into the world frame before solving the angular equation.

## 3. Contact forces as an external wrench

For point forces \(f_j\) applied at world positions \(x_j\), the resultant wrench about the centre of mass is
\[
F_c=\sum_j f_j,\qquad
\tau_c=\sum_j(x_j-c)\times f_j.
\]
The implementation's contact_wrench function evaluates this finite sum. For a distributed traction density \(f(s)\) over a contact segment \(S\), the continuum expression is
\[
F_c=\int_S f(s)\,ds,\qquad
\tau_c=\int_S(x(s)-c)\times f(s)\,ds.
\]
A finite endpoint-force approximation is a modelling choice, not an exact representation of arbitrary distributed traction.

## 4. Sticking kinematics and unilateral contact

For a contact material point at \(x_j\), its world velocity is
\[
v_j=v+\omega\times(x_j-c).
\]
Ideal sticking requires
\[
\boxed{v+\omega\times(x_j-c)=0.}
\]
This is implemented as sticking_contact_residual. For a segment, the condition must hold at every point of the segment; because the residual is affine along a straight segment, checking both endpoints is sufficient for a rigid body.

A physical contact solver must additionally impose:
- nonnegative normal reaction \(N\ge0\);
- nonnegative gap \(g\ge0\);
- complementarity \(Ng=0\);
- a friction law, for example \(\|f_t\|\le\mu N\) for Coulomb static friction;
- impact/restitution rules when a contact is created or lost.

For a segment contact, a traction distribution or a justified finite-dimensional contact-force parameterization is required. The rigid-body equations alone do not determine that distribution.

## 5. What is and is not derived

Established standard mechanics:
- Newton's translational balance;
- Euler's angular-momentum balance;
- transformation \(I_w=RI_bR^T\);
- point-contact velocity and wrench summation.

SABNAM implementation choices:
- world-frame angular velocity;
- body-frame inertia about the centre of mass;
- explicit finite point-force aggregation;
- a separate contact-velocity residual.

Not established:
- the mass and inertia tensor of a specified manufactured or homogeneous oloid;
- a general closed contact-force solution for arbitrary segment traction (a reduced two-point branch diagnostic now exists);
- static/dynamic friction feasibility;
- the hybrid point/segment contact transition law;
- a force-driven oloid trajectory or energy-conservation result;
- any new theorem or cryptographic hardness.

## 6. Validation obligations before an oloid dynamics claim

1. Fix the physical body model: homogeneous solid convex hull, thin shell, two joined disks, or a measured manufactured body. These have different mass and inertia.
2. Derive or numerically integrate its centre of mass and inertia tensor.
3. Define the contact traction model and friction coefficient.
4. Enforce gap, normal-force and friction complementarity.
5. Integrate the resulting constrained/hybrid equations and test constraint drift.
6. Compare trajectories and energy behaviour with published oloid mechanics and experiments.
7. Validate contact-mode transitions and convergence under time-step refinement.

## 7. Literature relation

Kuleshov, Hubbard, Peterson and Gede (2011) analyse ideal no-slip oloid motion on a horizontal plane and derive its contact trajectories and kinematic relations. The present note does not claim to supersede or rediscover those results. It makes explicit the general Newton–Euler layer that a physically parameterized force-driven model still needs.

Reference: A. S. Kuleshov, M. Hubbard, D. L. Peterson and G. Gede, “Motion of the oloid on the horizontal plane,” *Russian Journal of Nonlinear Dynamics*, 7(4), 825–835 (2011), DOI: [10.20537/nd1104006](https://doi.org/10.20537/nd1104006).

## 8. Exit criterion

This work package is complete only when a specific mass distribution and contact-force law are selected, the constrained dynamics are derived, and numerical results reproduce an independent reference or experiment. This module is a mechanics foundation, not that completed milestone.
