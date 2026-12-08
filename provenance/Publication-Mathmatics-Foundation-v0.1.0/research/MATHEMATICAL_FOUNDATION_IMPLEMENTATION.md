# SABNAM Mathematical Foundation — Implemented Reference Layer

**Author:** Md Safarujjaman  
**Status:** Implemented reference mathematics; exploratory research, not cryptography.

This document records what the package computes. Mathematical identities are distinguished from floating-point implementation behavior.

## 1. Oloid body and support function

In body coordinates, let

\[
C_1=\{(x,y,0):x^2+(y+\tfrac12)^2=1\},\quad
C_2=\{(0,y,z):(y-\tfrac12)^2+z^2=1\},
\]
\[
B=\operatorname{conv}(C_1\cup C_2).
\]

For \(q=(q_x,q_y,q_z)\), minimizing a linear functional over a convex hull reduces to minimizing it over the generating sets:

\[
h_B^-(q)=\min_{b\in B}q\cdot b
=\min\{m_1(q),m_2(q)\},
\]
\[
m_1(q)=-\tfrac12q_y-\sqrt{q_x^2+q_y^2},\qquad
m_2(q)=\tfrac12q_y-\sqrt{q_y^2+q_z^2}.
\]

For nonzero projected directions, the circle minimizers are

\[
b_1(q)=(-q_x/r_1,-\tfrac12-q_y/r_1,0),\quad
r_1=\sqrt{q_x^2+q_y^2},
\]
\[
b_2(q)=(0,\tfrac12-q_y/r_2,-q_z/r_2),\quad
r_2=\sqrt{q_y^2+q_z^2}.
\]

If a projected direction vanishes, the linear functional is constant on that generating circle. However, for any nonzero q this circle cannot be the global minimizing support face of this particular oloid: the other circle has a strictly smaller support value. The support routine reports active minimizers after comparing both circles. For a unit plane normal and a valid rotation, q=R^T n is nonzero.

For a world plane \(n\cdot x=0\), pose \(x=Rb+p\), and unit normal \(n\), the signed support gap is

\[
g(R,p;n)=n\cdot p+h_B^-(R^Tn).
\]

Non-penetration requires \(g\ge0\); contact occurs at \(g=0\). This is implemented in geometry.py. It is not a rolling integrator.

At a material contact point \(b\),

\[
x_b=Rb+p,\qquad \dot x_b=\omega_s\times x_b+v_s,
\]
and the no-slip residual is
\[
r_{\rm ns}=v_s+\omega_s\times x_b.
\]

The code computes this residual and solves the spatial linear velocity for a finite set of active contact generators. It also evaluates the instantaneous pose derivative for a caller-supplied angular velocity. With spatial twist convention,
[
\dot R=\widehat\omega_sR,\quad \dot p=\omega_s\times p+v_s.
]
At a contact generator (b_i), (x_i=Rb_i+p), and no slip gives (v_s=-\omega_s\times x_i). Thus for a single contact,
[
\boxed{\dot p=-\omega_s\times Rb_i.}
]
For multiple simultaneous contact generators, a common (v_s) exists exactly when all (-\omega_s\times x_i) agree, equivalently (\omega_s\times(x_i-x_j)=0). For contact points x_i, a common no-slip translation exists exactly when all vectors -omega_s × x_i agree; equivalently omega_s × (x_i-x_j)=0 for every pair. For a straight support segment, checking both endpoints checks the whole segment because the residual is affine. Degenerate whole-circle contact is explicitly rejected until a full contact-set parameterization is supplied. A physical solver still needs initial conditions, forces, mass distribution, and a complete mechanical model.

## 2. Complex matrix algebra

Every complex 2x2 matrix has a unique Pauli decomposition

\[
X=aI+w_x\sigma_x+w_y\sigma_y+w_z\sigma_z,
\]
\[
a=\tfrac12\operatorname{tr}X,\quad
w_x=\tfrac12(X_{12}+X_{21}),\quad
w_y=\tfrac1{2i}(X_{21}-X_{12}),\quad
w_z=\tfrac12(X_{11}-X_{22}).
\]

The implementation supplies matrix multiplication, adjoint, trace, determinant, Frobenius norm, commutator and Pauli coordinate conversions. The identity

\[
[\sigma(u),\sigma(w)]=2i\sigma(u\times w)
\]
is tested.

## 3. SU(2) transport

For real rotation vector \(r=\theta n\),

\[
U(r)=\exp(-\tfrac i2r\cdot\sigma)
=\cos(\tfrac\theta2)I-i\sin(\tfrac\theta2)(n\cdot\sigma).
\]

The transport and inverse are

\[
\Phi_U(X)=UXU^\dagger,\qquad \Phi_U^{-1}(X)=U^\dagger XU.
\]

For constant spatial angular velocity \(\omega_s\) over time \(t\), use \(r=t\omega_s\). Then

\[
\dot X=[\Omega,X],\quad \Omega=-\tfrac i2\omega_s\cdot\sigma,
\qquad \dot a=0,\quad \dot w=\omega_s\times w.
\]

This is standard unitary conjugation. Trace, determinant and Frobenius norm are preserved and tested.

## 4. Numerical and security limits

All calculations use Python floating-point values. They are not symbolic proofs, exact finite-field operations, constant-time routines, or suitable for secret-key operations. No cryptographic primitive, finite hardness assumption, trapdoor, security reduction, post-quantum guarantee, or security parameter is implemented. Complicated or reversible motion does not imply one-wayness.

## 5. Implementation map

| Mathematics | Module | Tests |
|---|---|---|
| Pauli decomposition and matrix operations | algebra.py | test_algebra_transport.py |
| SU(2) exponential and conjugation | transport.py | test_algebra_transport.py |
| Oloid support minimum and degeneracy | geometry.py | test_oloid_geometry.py |
| Signed support gap, contact generators and compatible no-slip twist | geometry.py | test_oloid_geometry.py |

This is a reproducible baseline, not a claim that the open geometric-coupling question has been solved. The current Alpha extension also implements the contact-axis winding diagnostic and proves zero winding for the published one-cycle oloid parameterization; see research/SABNAM_CONTACT_REDUCED_THEORY.md.


## 6. Contact-face-complete kinematic closure (added 2026-12-05)

The module `rolling.py` classifies the exposed support face for a nonzero plane-normal direction as either a point or a segment. A segment occurs when both nondegenerate generating-circle minima tie. The apparent full-circle degeneracy of one circle cannot be active: if r1=0, then m1=0 and m2=-|qz|<0; if r2=0, then m2=0 and m1=-|qx|<0. Thus the other circle always has a strictly lower value. The only possible active contact faces are a point and a segment.

For a segment with world endpoints x0 and x1, a common no-slip spatial translation exists if and only if omega_s × (x1 - x0) = 0; then v_s = -omega_s × x0. Necessity follows by subtracting endpoint constraints; sufficiency follows because the no-slip residual is affine along the segment. Point contact permits any instantaneous angular velocity, with translation fixed by the point constraint.

These statements close the instantaneous ideal rigid-body kinematic constraints for the specified support model. They do not provide a general 3D angular-velocity evolution law. The repository now also contains a Newton–Euler acceleration evaluator for supplied wrenches and a separate reduced one-coordinate gravity-driven thin-lamina model; neither is a closed general contact solver. See `research/SABNAM_NEWTON_EULER_BASELINE.md` and `research/SABNAM_OLOID_REDUCED_LAGRANGIAN.md`.
