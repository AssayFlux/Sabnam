# F5 — regularized finite-site contact ODE audit

**Source:** frozen v0.1.1 regularized-contact proof and implementation  
**Status:** conditional model-specific ODE result; external review and independent solver comparison remain open

## 1. Model

The state consists of centre position/velocity, a body-to-world unit quaternion and body angular velocity. Assume positive mass, symmetric positive-definite body inertia, a finite set of body contact samples, a finite set of fixed support planes, positive stiffness \(k\), positive regularization scales \(\ell,v_s\), and nonnegative damping/friction coefficients.

For a sample-plane pair, let
\[
g=n\cdot(p+R(q)b)-d,\qquad \delta=(-g)_+,
\]
\[
u=v+R(q)(\omega_b\times b),\qquad
u_n=n\cdot u,\qquad u_t=u-u_n n,
\]
\[
a(\delta)=\frac{\delta}{\delta+\ell},
\]
\[
N=k\delta+c\,a(\delta)(-u_n)_+,\qquad
T=-\mu N\frac{u_t}{\sqrt{\|u_t\|^2+v_s^2}},
\qquad F=Nn+T.
\]
This is a finite-site compliant penalty ODE. It is not exact rigid unilateral contact, set-valued Coulomb friction, or an impact reset model.

## 2. Dissipation calculation

For each pair define \(V_c=\tfrac12k\delta^2\). Almost everywhere on the penetrated set, \(\dot\delta=-u_n\). Therefore the spring power cancels the derivative of penalty energy:
\[
(k\delta n)\cdot u+\dot V_c
=k\delta u_n-k\delta u_n=0.
\]
The damping contribution is
\[
c\,a(\delta)(-u_n)_+u_n\le0,
\]
and the regularized tangential contribution is
\[
T\cdot u_t
=-\mu N\frac{\|u_t\|^2}{\sqrt{\|u_t\|^2+v_s^2}}\le0.
\]
Summing over the finite sample-plane pairs and adding gravitational potential gives \(\dot E\le0\) for the stated continuous ODE with constant gravity and no other applied loads.

This continuous-time inequality does not imply that a finite-step numerical integrator is exactly energy monotone.

## 3. Local Lipschitz property

The positive-part map is Lipschitz. The activation \(a(\delta)=\delta/(\delta+\ell)\) is Lipschitz on \(\delta\ge0\) for \(\ell>0\). The regularized tangential denominator is bounded below by \(v_s>0\). Quaternion-to-rotation entries are polynomial in quaternion components. Finite sums, products and compositions of these maps are locally Lipschitz.

Thus the declared finite-dimensional vector field is locally Lipschitz on the relevant state domain, subject to the stated parameter and normalization rules.

## 4. Quaternion invariant and continuation

For body angular velocity, the continuous quaternion equation is
\[
\dot q=\frac12q\otimes(0,\omega_b).
\]
The pure-quaternion right multiplication is skew with respect to the Euclidean inner product, so \(d\|q\|^2/dt=0\).

The force law has at most linear growth in the state under the finite-site assumptions: the rotation matrix is bounded on the unit-quaternion sphere; penetration grows at most linearly with position; the regularized friction factor has norm at most one; and finite contact arms are bounded. With positive-definite inertia, the rotational kinetic-energy estimate controls angular velocity. A Grönwall bound then prevents finite-time blow-up. Together with local Lipschitz continuity and quaternion invariance, this yields a unique global solution for the specified finite-site regularized ODE.

This theorem does not extend automatically to a continuum of contacts or an exact set-valued rigid Coulomb law.

## 5. Implementation correspondence

The archived implementation was inspected for:
- plane normalization and parameter validation;
- contact gap, penetration and relative contact velocity;
- normal penalty/damping and regularized tangential force;
- force and torque accumulation;
- translational and body-frame rotational acceleration;
- right quaternion multiplication by body angular velocity;
- energy diagnostics and quaternion normalization in the numerical integrator.

The mathematical theorem concerns the continuous ODE. It does not prove a global error bound or fourth-order convergence for the projected fixed-step RK4 implementation.

## 6. Remaining checks

- inspect matrix validation and SPD inversion under ill-conditioning;
- test zero damping, zero friction, zero penetration, grazing contact, zero tangential speed, large penetration and large angular velocity;
- test duplicate/redundant sample-plane pairs;
- compare force/torque results with an independent implementation;
- perform stiff and non-stiff step refinement;
- compare energy dissipation using a high-accuracy independent integrator.

**Verdict:** conditionally verified for the stated finite-site regularized vector field. No claim is made about exact rigid Coulomb contact, impact, physical specimens or cryptographic security.
