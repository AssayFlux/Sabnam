# SABNAM — Consolidated Mathematical Reference

**Author:** Md Safarujjaman  
**Project:** Spatial Algebra and Bidirectional Nonlinear Analytical Mechanics  
**Version:** Research reference 1.0  
**Scope:** Mathematical and computational only  
**Branch:** Alpha

## 1. Status and purpose

This is the controlling mathematical reference for the current SABNAM computational model. It consolidates the state space, oloid geometry, spatial kinematics, internal algebra, matrix transport, contact-axis topology, reduced mechanics, compliant contact and instantaneous impact. It distinguishes definitions, proved consequences, standard theory, numerical models and open questions.

The framework is not claimed to be a new mathematical discipline. Its ingredients include established convex geometry, rigid-body kinematics, Lie-group representation theory, Lagrangian mechanics, regularized ODEs and finite-dimensional complementarity problems. A new theorem or law must be established separately by exact comparison with prior work.

Physical specimen validation is explicitly out of scope. All numerical trajectories are simulations.

## 2. Notation and conventions

- (r>0): generating-circle radius.
- (Bsubsetmathbb R^3): oloid reference convex body.
- (T=(R,p)in SE(3)): body-to-world pose.
- (Rin SO(3)), (pinmathbb R^3).
- (n): unit world support-plane normal.
- (q=R^Tn): body-frame support direction.
- (omega_s,v_s): spatial angular and linear twist components.
- (Xin M_2(mathbb C)): internal matrix state.
- (sigma_1,sigma_2,sigma_3): Pauli basis.
- (Uin SU(2)): lift of an orientation path.

The spatial-twist convention is fixed throughout:
[
dot T T^{-1}=
egin{pmatrix}widehat{omega_s}&v_s\0&0end{pmatrix},
quad
dot R=widehat{omega_s}R,quad
dot p=omega_s	imes p+v_s.
]
For a body-fixed point (b), (x=Rb+p) and (dot x=omega_s	imes x+v_s). Do not substitute a body twist without the (SE(3)) adjoint map.

## 3. Oloid reference geometry

Define
[
C_1={(x,y,0):x^2+(y+r/2)^2=r^2},
]
[
C_2={(0,y,z):(y-r/2)^2+z^2=r^2},
qquad B=operatorname{conv}(C_1cup C_2).
]

For (q=(q_x,q_y,q_z)), put
[
ho_1=sqrt{q_x^2+q_y^2},qquad
ho_2=sqrt{q_y^2+q_z^2}.
]
The two circle minima are
[
m_1(q)=-rac r2q_y-rho_1,qquad
m_2(q)=rac r2q_y-rho_2.
]
Therefore
[
oxed{h^-_B(q)=min(m_1(q),m_2(q)).}
]
For a pose and unit plane normal, the signed support gap is
[
oxed{g(R,p;n)=ncdot p+h^-_B(R^Tn).}
]
With this sign convention, nonpenetration is (gge0), and contact is (g=0).

When (ho_1,ho_2>0), the unique minimizers on the generating circles are
[
b_1=(-rq_x/ho_1,-r/2-rq_y/ho_1,0),
]
[
b_2=(0,r/2-rq_y/ho_2,-rq_z/ho_2).
]
A strict inequality between (m_1,m_2) selects one point; equality selects the segment joining the two minimizers.

### Proposition 1 — exposed support face classification

For every nonzero (q), the exposed support face of (B) is a point or a segment.

**Proof.** A linear functional minimized over a convex hull has a minimizing face equal to the convex hull of the minimizers on its generating sets. If both projected directions are nonzero, each circle has a unique minimizer. A strict minimum selects one; a tie selects the segment between them. If (ho_1=0), then (q_x=q_y=0) and (q_z
e0), so (m_1=0) and (m_2=-r|q_z|<0); the first whole circle cannot be active. If (ho_2=0), then (q_y=q_z=0) and (q_x
e0), so (m_2=0) and (m_1=-r|q_x|<0); the second whole circle cannot be active. Thus no nonzero direction exposes a whole generating circle. (square)

### Proposition 2 — segment length

When both circle minima tie, the distance between the two support generators is (sqrt3r). This is a known oloid property reported in the prior literature, not claimed as new here. See the detailed algebra in [MATHEMATICAL_FOUNDATION_CONTACT_CLOSURE.md](MATHEMATICAL_FOUNDATION_CONTACT_CLOSURE.md).

## 4. Instantaneous no-slip kinematics

For a world contact point (x), ideal no-slip is
[
v_s+omega_s	imes x=0.
]
For a nondegenerate contact segment with endpoints (x_0,x_1), compatibility at both endpoints gives
[
omega_s	imes(x_1-x_0)=0,qquad v_s=-omega_s	imes x_0.
]

### Proposition 3 — segment compatibility

There exists one spatial translation (v_s) that enforces no-slip over the entire segment if and only if (omega_s) is parallel to (d=x_1-x_0
e0), with (v_s=-omega_s	imes x_0).

**Proof.** Subtracting the two endpoint equations proves necessity. Conversely, for (x(s)=x_0+sd), the residual is
[
v_s+omega_s	imes x(s)
=(v_s+omega_s	imes x_0)+s(omega_s	imes d)=0.
]
Thus the endpoint conditions imply no-slip at every point of the segment. (square)

For point contact, any supplied instantaneous (omega_s) is compatible with (v_s=-omega_s	imes x_0). These are kinematic constraints, not an equation that determines (omega_s(t)).

## 5. Internal algebra and spatial action

Use the standard algebra (M_2(mathbb C)). Every matrix has a unique Pauli decomposition
[
X=aI_2+w_1sigma_1+w_2sigma_2+w_3sigma_3,
quad ainmathbb C,quad winmathbb C^3.
]
The standard double cover (SU(2)	o SO(3)) induces
[
alpha_R(X)=UXU^dagger,
]
where (U) is either lift of (R); the sign choice is immaterial. In Pauli coordinates,
[
alpha_R(a,w)=(a,Rw).
]
Translation acts trivially in this reference representation. This is a declared modelling choice.

## 6. Time-dependent transport and reversibility

Choose a differentiable orientation lift (U(t)in SU(2)) with
[
dot U=Omega U,qquad
Omega=-rac i2omega_scdotsigma,qquad Omega^dagger=-Omega.
]
For a co-moving state (Y=U^dagger XU),
[
dot X-[Omega,X]=Udot YU^dagger.
]
The reference model chooses (dot Y=0), giving
[
oxed{dot X=[Omega,X]=-rac i2[omega_scdotsigma,X].}
]
In Pauli coordinates this is
[
dot a=0,qquad dot w=omega_s	imes w.
]
The solution is
[
X(t_1)=QX(t_0)Q^dagger,quad Q=U(t_1)U(t_0)^dagger,
]
and the inverse is (X(t_0)=Q^dagger X(t_1)Q).

### Proposition 4 — exact reversibility and endpoint dependence

For a prescribed path, the transport is bijective, with inverse conjugation by (Q^dagger). It depends on the endpoint relative orientation only; it does not store the detailed intermediate contact history.

**Proof.** (Qin SU(2)), hence (Q^dagger Q=QQ^dagger=I). The inverse formula follows by multiplication. Since (Q) is the lift of the relative endpoint rotation and the two lifts differ by sign, conjugation is independent of lift sign. (square)

Unitary conjugation preserves trace, determinant, characteristic polynomial, eigenvalues, singular values and Frobenius norm. These are standard invariants, not new SABNAM invariants. Exact reversibility of this state map is not cryptographic one-wayness.

## 7. Contact-axis winding

On a closed interval of persistent, nondegenerate segment contact, the normalized contact axis is a continuous map (hat d:S^1	o S^1) in the fixed support plane. In an oriented orthonormal basis,
[
hat d(t)=cosarphi(t)e_1+sinarphi(t)e_2.
]
Its winding is
[
W=rac1{2pi}int_0^T ncdot(hat d	imesdot{hat d})dt
=rac{arphi(T)-arphi(0)}{2pi}inmathbb Z.
]
This is the standard degree of a circle map. It is homotopy invariant while the loop remains closed and the axis never degenerates. The published one-cycle branch in this repository has a branch-specific zero-winding proof; no claim is made for every possible trajectory or mode transition.

## 8. Distinct mechanical models

### 8.1 Reduced one-coordinate Lagrangians

The repository implements two distinct mass idealizations. The thin-lamina model uses two equal uniform zero-thickness disks in perpendicular planes, with body inertia
[
I_b=Mr^2operatorname{diag}(5/8,1/4,5/8).
]
The homogeneous-solid convex-hull model has a different inertia tensor. Their generalized inertias, potentials and reduced equations are model-specific and must not be mixed. Both are ideal one-coordinate models on their declared contact branch, not general 3-D force-driven contact solvers.

### 8.2 Newton–Euler supplied-wrench baseline

With world angular velocity and body inertia transformed as (I_w=RI_bR^T),
[
mdot v=F,qquad
I_wdotomega+omega	imes(I_womega)=	au.
]
The module computes acceleration for supplied external wrenches. It does not infer contact reactions or solve friction/complementarity.

### 8.3 Regularized compliant finite-site ODE

For each sampled body point and plane, the implementation defines gap (g), penetration (delta=(-g)_+), normal speed (u_n), and tangential velocity (u_t). With (k>0,cge0,muge0,ell>0,v_s>0),
[
a(delta)=rac{delta}{delta+ell},quad
N=kdelta+c,a(delta)(-u_n)_+,
]
[
T=-mu Nrac{u_t}{sqrt{|u_t|^2+v_s^2}},quad F=Nn+T.
]
This is a regularized penalty ODE, not exact set-valued Coulomb friction or rigid unilateral contact. Its well-posedness proof applies only to this finite-site regularized vector field.

### 8.4 Frictionless instantaneous impact map

The finite-contact Newton restitution problem uses
[
0lelambdaperp Wlambda+(1+e)u^-ge0.
]
The solver enumerates active sets up to its declared contact limit and chooses a deterministic feasible active set. It is an instantaneous frictionless normal-impact map, not a persistent-contact solver or general rigid Coulomb hybrid model.

## 9. Numerical methods and reproducibility

- Smooth compliant dynamics: classical RK4 and adaptive RK4 step-doubling with a sign-invariant SO(3) quaternion geodesic error.
- Inertia validation/inversion: scaled Cholesky factorization for symmetric positive-definite 3×3 tensors.
- Simultaneous frictionless impact: finite-dimensional active-set enumeration and scale-aware feasibility/energy checks.
- Topological winding: ordered angular increments with ambiguity checks for adjacent antipodal samples.

Numerical outputs are simulations. Tests and independent numerical oracles are evidence of implementation consistency, not formal proof of every documented theorem or external validation.

## 10. Research status and open questions

Established/standard: oloid convex support representation, spatial twists, Pauli algebra, SU(2)/SO(3), unitary conjugation, circle-map degree, Euler–Lagrange and Newton–Euler mechanics.

Proved for stated model: point/segment support classification, segment no-slip compatibility, endpoint factorization and reversibility of prescribed-path transport, branch-specific winding result, and global existence/uniqueness of the specified compliant finite-site ODE.

Implemented reference models: support geometry, contact kinematics, matrix transport, reduced dynamics under two mass idealizations, supplied-wrench Newton–Euler acceleration, compliant finite-site dynamics, adaptive integration and frictionless simultaneous impact.

Not established: a new mathematical discipline, a novel generally applicable theorem, a unique geometry-derived SU(2) connection, a complete rigid Coulomb hybrid solver, a cryptographic primitive, a hardness reduction or post-quantum security.

## 11. Traceability

| Object | Implementation | Test module |
|---|---|---|
| Complex reversible scalar flow | `complex_flow.py` | `test_complex_flow.py` |
| 2×2 algebra and Pauli coordinates | `algebra.py` | `test_algebra_transport.py` |
| SU(2) lift and conjugation | `transport.py` | `test_algebra_transport.py` |
| Oloid support and signed gap | `geometry.py` | `test_oloid_geometry.py` |
| Contact-face classification and winding | `rolling.py` | `test_rolling_constraints.py`, `test_contact_topology.py` |
| Newton–Euler and reduced mechanics | `dynamics.py` | `test_dynamics.py`, `test_oloid_reduced_dynamics.py` |
| Regularized contact | `compliant_contact.py` | `test_compliant_contact.py` |
| Adaptive integration | `integration.py` | `test_integration.py` |
| Frictionless impact LCP | `rigid_impact.py` | `test_rigid_impact.py` |

## References

1. Dirnböck H, Stachel H. The Development of the Oloid. J Geom Graph. 1997;1(2):105–118.
2. Kuleshov AS, Hubbard M, Peterson DL, Gede G. Motion of the oloid on the horizontal plane. Russ J Nonlinear Dyn. 2011;7(4):825–835. doi:10.20537/nd1104006.
3. Hall BC. Lie Groups, Lie Algebras, and Representations: An Elementary Introduction. 2nd ed. Springer; 2015.
4. Kelly SD, Murray RM. Geometric phases and robotic locomotion. J Robot Syst. 1995;12(6):417–431. doi:10.1002/rob.4620120607.
5. Montgomery R. How much does the rigid body rotate? A Berry's phase from the 18th century. Am J Phys. 1991;59(5):394–398. doi:10.1119/1.16514.
6. Sobolev YI, et al. Solid-body trajectoids shaped to roll along desired pathways. Nature. 2023;620:310–315. doi:10.1038/s41586-023-06306-y.
