# SABNAM mathematical foundations and conventions

**Status:** working mathematical definition of the model; individual results have the narrower statuses recorded in [RESULTS_AND_OPEN_QUESTIONS.md](RESULTS_AND_OPEN_QUESTIONS.md).

## 1. Geometric body

For unit radius, define the two generating circles
[
C_1=\{(x,y,0):x^2+(y+\tfrac12)^2=1\},
\qquad
C_2=\{(0,y,z):(y-\tfrac12)^2+z^2=1\},
]
and the compact convex body
[
B=\operatorname{conv}(C_1\cup C_2)\subset\mathbb R^3.
]
For radius (r>0), use (B_r=rB).

Let (n\in S^2) be a fixed world support-plane normal and let (R\in SO(3)) be the body-to-world orientation. The body-frame support direction is
[
q=R^Tn=(x,y,z)\in S^2.
]
Write
[
A=\sqrt{x^2+y^2},\qquad B_*=\sqrt{y^2+z^2}.
]
The two circle support minima at unit radius are
[
m_1(q)=-\frac y2-A,\qquad
m_2(q)=\frac y2-B_*.
]
The support discriminator is
[
\Delta(q)=m_1(q)-m_2(q)=B_*-A-y.
]
The strict regions (\Delta<0) and (\Delta>0) have distinct active point-support branches. The tie set
[
\Sigma=\{q\in S^2:\Delta(q)=0\}
]
has a segment as its exposed face, with the degenerate support directions treated directly rather than by division by zero.

On the tie set, if (b_1,b_2\) are the two active support points and (d=b_2-b_1) is their unit-radius difference, the audited identities are
[
d\cdot q=0,\qquad \|d\|=\sqrt3.
]
For radius (r), the segment vector is (d_r=rd).

## 2. Pose and spatial-twist convention

A pose is (T=(R,p)\in SE(3)), with (p\in\mathbb R^3). Throughout this branch the spatial convention is
[
\dot R=\widehat{\omega_s}R,\qquad
\dot p=\omega_s\times p+v_s,
]
where (\widehat{\omega_s}x=\omega_s\times x).

For a body-fixed contact point (b), its world position is (x_c=p+Rb). No slip means
[
v_s+\omega_s\times x_c=0,
]
equivalently
[
\dot p=-\omega_s\times Rb.
]
Spatial and body twists are different coordinates. Any conversion must use the full (SE(3)) adjoint relation, including its translational term; (R^Tv_s) alone is not the body linear velocity.

## 3. Point and segment contact

On a strict point-support interval, the active support point (b_i(q)) determines the no-slip translation equation
[
\dot p=-\omega_s\times Rb_i(q).
]

On the tie stratum, no slip at both segment endpoints gives
[
\omega_s\times R(rd)=0,
\qquad
\omega_s=\kappa(t)R(rd),
]
for a scalar prescribed kinematic control (\kappa(t)). This is a kinematic constraint, not a force law and not a friction-selection rule.

Since (q=R^Tn) and (n) is fixed,
[
\dot q=-R^T(\omega_s\times n)
       =-\kappa r(d\times q).
]
With normalized orbit parameter
[
\tau(t)=r\int_{t_0}^{t}\kappa(s)\,ds,
]
the segment-stratum direction follows
[
\frac{dq}{d\tau}=X(q),\qquad X(q)=-d(q)\times q.
]
Thus a positive-duration segment-contact interval is constrained to a reparameterized integral curve of (X); it is not an arbitrary curve on the tie set.

## 4. Exact segment-orbit identities

For the stated unit-radius support model, the tie set has the four-arc parameterization recorded in the independent derivation. Along the orbit,
[
\left(\frac{dy}{d\tau}\right)^2
=2-7y^2-4y^4
=(1-4y^2)(2+y^2).
]
The normalized period is
[
P=4\int_{-1/2}^{1/2}
\frac{dy}{\sqrt{2-7y^2-4y^4}}
=2\sqrt2\,K(-1/8),
]
where (K(m)=\int_0^{\pi/2}(1-m\sin^2\theta)^{-1/2}\,d\theta) uses the elliptic parameter (m).

The independently audited one-cycle orientation return is the identity in (SO(3)), with continuous spinor lift (-I\in SU(2)). Under the stated phase and frame convention, the one-cycle translation is
[
\Delta p_\parallel=
\left(\frac{40\pi}{27},-\frac{8\pi\sqrt2}{27},0\right).
]
These are model-specific holonomy statements; their conventions and derivations are detailed in the segment derivation. They are not a force-driven motion law.

## 5. Admissible paths and endpoints

An admissible path must specify:
- a continuous pose (T(t)=(R(t),p(t))\in SE(3));
- its support direction (q(t)=R(t)^Tn);
- the active point or segment stratum;
- the no-slip equation on each mode interval;
- the regularity class on each interval and at every junction;
- whether velocity corners are allowed or a common twist is required;
- any chosen continuous (SU(2)) lift and its initial value.

The complete endpoint is the element (T(1)\in SE(3)), not merely the orientation or spinor endpoint. An endpoint-preserving homotopy must keep both (R) and (p) fixed at the path endpoints for every homotopy parameter.

Piecewise-(C^1) paths with velocity corners and globally (C^1) paths with common limiting twist are different admissible classes. They must not be merged without proof.

## 6. Standard mathematical dependencies

The following are used as established mathematics, not claimed as new SABNAM results:
- convex hulls, support functions, exposed faces, and subgradients;
- (SO(3)), (SE(3)), their Lie algebras, and spatial/body trivializations;
- the (SU(2)\to SO(3)) double covering and path lifting;
- standard spherical parallel-transport holonomy;
- relative transversality and Morse perturbation with fixed boundary collars;
- ordinary path homotopy and fundamental-group facts.

The model-specific content is the particular support geometry, constrained vector field, orbit integrals, and the precisely delimited homotopy result. Novelty requires a separate literature comparison.
