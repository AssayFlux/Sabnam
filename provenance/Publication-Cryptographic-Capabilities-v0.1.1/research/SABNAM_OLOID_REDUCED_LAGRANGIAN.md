# SABNAM — One-Coordinate Oloid Lagrangian (Thin-Lamina Model)

**Document:** SABNAM-OL-01  
**Status:** Derived reduced model under explicit idealizations; not a novelty or validation claim  
**Branch:** Alpha  
**Date:** 2026-12-05

## 1. Model choice

This note selects one explicit physical idealization: two equal-mass, uniform, zero-thickness circular laminae of radius \(R\), in perpendicular planes, with their centres separated by \(R\). Their midpoint \(G\) is the centre of mass. The body axes are:
- \(e_1\): in the first disk plane and normal to the second;
- \(e_2\): along the line joining the disk centres;
- \(e_3\): in the second disk plane and normal to the first.

This is a two-lamina assembly. It is **not** the inertia model of a homogeneous solid convex hull, a thick shell, or an arbitrary manufactured oloid. The distinction is essential.

The derivation assumes:
1. ideal rigid body;
2. persistent two-point contact on a fixed horizontal plane;
3. exact no-slip at both contacts;
4. gravity as the only applied external field;
5. no impact, deformation, rolling resistance or slip;
6. the Kuleshov one-coordinate branch, with \(-2\pi/3<\theta<2\pi/3\).

## 2. Body inertia tensor

Each lamina has mass \(M/2\). A uniform thin circular disk has centroidal principal moments \(I_{\rm diam}=m_dR^2/4\) in its plane and \(I_{\rm normal}=m_dR^2/2\) about its normal. Applying the parallel-axis theorem to the two centres at \((0,\mp R/2,0)\), and summing, gives
\[
\boxed{
I_b=MR^2
\begin{pmatrix}
5/8&0&0\\
0&1/4&0\\
0&0&5/8
\end{pmatrix}.
}
\]
This result is specific to the thin-lamina model.

## 3. Published no-slip kinematics used

Kuleshov et al. parameterize the first contact by \(s=R\theta\), and show that the angular velocity is parallel to the line joining the two contact points. Their Frenet-frame relation for the body angular velocity is
\[
\omega=\dot\varphi\,\tau_1+\dot\theta\sin\varphi\,\nu_1,
\]
because the support-plane-normal component vanishes under their two-contact constraint. Here \(\tau_1,\nu_1\) are orthonormal directions in the support plane.

Their support-plane normal gives
\[
\cos\varphi=\frac{\sqrt{1+2\cos\theta}}{2\cos(\theta/2)}.
\]
On the open parameter interval,
\[
\sin\varphi=\frac{1}{2\cos(\theta/2)},\qquad
\frac{d\varphi}{d\theta}=
\frac{\tan(\theta/2)}{2\sqrt{1+2\cos\theta}}.
\]
Consequently
\[
\|\omega\|^2
=\dot\theta^2\left[
\left(\frac{d\varphi}{d\theta}\right)^2+\sin^2\varphi
\right]
=\frac{3\dot\theta^2}{4(1+2\cos\theta)}.
\]
Define
\[
\kappa(\theta)=\frac{\sqrt3}{2\sqrt{1+2\cos\theta}},
\qquad \|\omega\|=\kappa|\dot\theta|.
\]
The body-frame contact points relative to \(G\) are
\[
r_A=R\begin{pmatrix}\sin\theta\\-(1/2+\cos\theta)\\0\end{pmatrix},
\quad
r_B=R\begin{pmatrix}
0\\1/2-\dfrac{\cos\theta}{1+\cos\theta}\\
-\dfrac{\sqrt{1+2\cos\theta}}{1+\cos\theta}
\end{pmatrix}.
\]
They satisfy \(\|r_B-r_A\|=\sqrt3R\). Let
\[
\widehat d=\frac{r_B-r_A}{\sqrt3R}.
\]
The two-contact no-slip condition fixes the angular-velocity axis to \(\widehat d\). Its magnitude is \(\kappa\dot\theta\), up to the consistent orientation sign; the sign does not affect kinetic energy.

## 4. Generalized kinetic energy

No slip at \(A\) gives the centre-of-mass velocity in body coordinates:
\[
v_G=-\omega\times r_A.
\]
The rigid-body kinetic energy is
\[
T=\frac12M\|v_G\|^2+\frac12\omega^TI_b\omega
=\frac12A(\theta)\dot\theta^2,
\]
where
\[
A(\theta)=M\kappa(\theta)^2
\left(
\|\widehat d\times r_A\|^2+
\widehat d^T\frac{I_b}{M}\widehat d
\right).
\]
Writing \(c=\cos\theta\), the contact-axis vector is
\[
d=r_B-r_A=R\begin{pmatrix}
-\sin\theta\\
\dfrac{1+c+c^2}{1+c}\\
-\dfrac{\sqrt{1+2c}}{1+c}
\end{pmatrix},
\qquad \widehat d=d/(\sqrt3R).
\]
Direct expansion gives the two contributions
\[
\|\widehat d\times r_A\|^2
=-\frac{R^2(c^4-2c^3-8c^2-12c-6)}{12(1+c)^2},
\]
\[
\widehat d^T\frac{I_b}{M}\widehat d
=-\frac{R^2(c^4+2c^3-2c^2-8c-4)}{8(1+c)^2}.
\]
Their sum, multiplied by \(\kappa^2=3/[4(1+2c)]\), simplifies to
\[
\boxed{
A(\theta)=
MR^2\frac{(2+2c-c^2)(5c^2+12c+12)}
{32(1+c)^2(1+2c)},\qquad c=\cos\theta.
}
\]
The implementation evaluates this closed form. At \(\theta=0\),
\[
A(0)=\frac{29}{128}MR^2.
\]
The analytic derivative used by the equation of motion is
\[
\boxed{
A'(\theta)=
MR^2\frac{\sin\theta\,
(5c^5+20c^4+37c^3+77c^2+74c+24)}
{16(1+c)^3(1+2c)^2}.
}
\]
The derivative is tested against a central finite difference.

## 5. Gravitational potential and reduced equation

The support plane in the Kuleshov body frame is
\[
-\sin\theta\,X+\cos\theta\,Y+\sqrt{1+2\cos\theta}\,Z
+\frac R2(2+\cos\theta)=0.
\]
Its unnormalized normal is
\[
N(\theta)=(-\sin\theta,\cos\theta,\sqrt{1+2\cos\theta}),
\quad \|N(\theta)\|=2\cos(\theta/2)
\]
on the open interval. The centre-of-mass height is the plane offset divided by this norm:
\[
h_G(\theta)=\frac{R(2+\cos\theta)}{4\cos(\theta/2)}.
\]
Thus
\[
V(\theta)=\frac{MgR(2+\cos\theta)}{4\cos(\theta/2)},\qquad
V'(\theta)=-\frac{MgR\cos\theta\sin(\theta/2)}{4(1+\cos\theta)}.
\]
For \(L=T-V\), the one-coordinate Euler–Lagrange equation is
\[
\boxed{
A(\theta)\ddot\theta+\frac12A'(\theta)\dot\theta^2
-\frac{MgR\cos\theta\sin(\theta/2)}{4(1+\cos\theta)}=0.
}
\]
Equivalently,
\[
\boxed{
\ddot\theta=
\frac{\frac{MgR\cos\theta\sin(\theta/2)}{4(1+\cos\theta)}
-\frac12A'(\theta)\dot\theta^2}{A(\theta)}.
}
\]
The conserved mechanical energy is
\[
E=\frac12A(\theta)\dot\theta^2+V(\theta).
\]
The potential has stationary points at \(\theta=0\) and \(\theta=\pm\pi/2\) in this branch; the centre \(\theta=0\) is a local maximum and \(\pm\pi/2\) are minima.

## 6. Singular endpoints and limitations

As \(\theta\to\pm2\pi/3\), \(1+2\cos\theta\to0\), and both \(\kappa\) and \(A\) diverge in the \(\theta\)-chart. This is not by itself a physical infinite-energy or infinite-angular-speed result: for finite conserved energy, \(\dot\theta=O(\sqrt{1+2\cos\theta})\), so the product \(\kappa\dot\theta\) can remain finite. The original theta-based integrators reject the endpoints rather than crossing a contact-branch boundary. A finite regularized coordinate chart is now implemented, but no post-endpoint contact-mode transition law is supplied.

The model still does not establish:
- whether the thin-lamina model matches the mass distribution used in every published simulation;
- whether the contact-force distribution is feasible under a specified friction coefficient;
- how point/segment contact changes at the endpoints;
- impact or loss-of-contact behaviour;
- a validated numerical trajectory against measured data;
- any novel mathematical theorem or cryptographic property.

## 7. Literature relationship

The kinematic relations used here are reproduced from A. S. Kuleshov, M. Hubbard, D. L. Peterson and G. Gede, “Motion of the oloid on the horizontal plane,” *Russian Journal of Nonlinear Dynamics*, 7(4), 825–835 (2011), DOI: [10.20537/nd1104006](https://doi.org/10.20537/nd1104006), and their ENOC 2011 conference paper “Motion of the Oloid-toy.” The generalized inertia \(A(\theta)\) is derived here for the explicitly declared two-uniform-lamina mass model. It is not claimed to be the authors' mass model or a novel result until independently checked against their complete simulation assumptions and other prior work.

## 8. Reproducibility

Run python examples/oloid_reduced_dynamics.py. It integrates a short trajectory and reports the maximum energy drift. Tests cover:
- the parallel-axis inertia tensor;
- the closed-form generalized inertia and even symmetry;
- the analytic derivative against finite differences;
- the Lagrange equation identity and potential-energy shape;
- rejection of singular parameter endpoints;
- reduced RK4 trajectory sampling and decreasing energy error under refinement.

A passing test suite checks the implementation of the stated derivation; it does not prove that the physical assumptions describe a real oloid or that the model is experimentally validated.


## 9. Comparison target in the prior dynamics literature

The ENOC 2011 conference paper by Kuleshov et al. reports a numerical one-degree-of-freedom simulation with conserved energy and describes a qualitative change in the generalized-speed waveform as the initial speed changes. The present reduced equation has not yet been calibrated against that figure or shown to reproduce the reported waveform transition. In particular, the thin-lamina inertia assumption must not be silently treated as the authors' exact simulation mass model.

The next reproducibility task is to digitize the published speed curves (with uncertainty), recover the authors' exact initial conditions and mass/inertia assumptions if available, and compare the predicted generalized speed and energy drift. Until that is done, this note is a derived candidate mechanics model, not a reproduction of their dynamics.


### Reference run (implementation check, not experimental validation)

The earlier numerical value above came from the superseded, incorrectly normalized potential and is withdrawn. With the corrected support height, the CI example \(examples/oloid_3d_pose.py\) uses \(M=1\), \(R=0.1\), \(g=9.81\), \(\theta_0=0.2\), \(\dot\theta_0=0.1\), duration \(0.5\) s and 400 fixed RK4 steps. It produced 401 samples, maximum absolute energy drift \(3.955724636739433\times10^{-13}\), and maximum instantaneous minimum-friction demand \(0.0610701495793357\). These are implementation diagnostics for one idealized trajectory, not experimental validation or a material-friction measurement.


## 10. Homogeneous solid convex-hull mass model

A distinct, physically more relevant mass model is now implemented: a uniform-density solid convex hull of the two generating circles. Its exact inertia tensor is already available in the 2026 preprint by S. G. Huisman, *The moment of inertia tensor of an oloid*, arXiv:2603.15145. SABNAM does not claim that inertia result as original.

For unit radius and unit density, Huisman derives
\[
V_1=\frac23K(3/4)+\frac43E(3/4),
\]
\[
I_{\parallel,1}=\frac{32}{45}E(3/4)-\frac{2}{45}K(3/4),
\]
\[
I_{\perp,1}=\frac{71}{45}E(3/4)-\frac{19}{90}K(3/4),
\]
where \(K(m)\) and \(E(m)\) are complete elliptic integrals with parameter \(m\). The center-line axis is the \(e_2\) axis in the Kuleshov frame. Dividing by the volume to convert from unit density to specified total mass gives
\[
I_b=MR^2\operatorname{diag}(j_\perp,j_\parallel,j_\perp),
\]
\[
j_\parallel=0.2507356921766397\ldots,\qquad
j_\perp=0.4768392304415990\ldots.
\]
The implementation evaluates \(K,E\) by the arithmetic-geometric mean, without an external numerical dependency.

For a general diagonal principal tensor in this frame, set \(c=\cos\theta\), \(j_p=I_{11}/(MR^2)=I_{33}/(MR^2)\), and \(j_\parallel=I_{22}/(MR^2)\). The reduced inertia is
\[
A(\theta)=MR^2\frac{-P(c)}
{16(1+c)^2(1+2c)},
\]
where
\[
\begin{aligned}
P(c)={}&(4j_p-4j_\parallel+1)c^4
 +(8j_p-8j_\parallel-2)c^3\\
&-(12j_\parallel+8)c^2
 -(16j_p+8j_\parallel+12)c\\
&-8j_p-4j_\parallel-6.
\end{aligned}
\]
Its derivative is implemented analytically. Substituting the thin-lamina coefficients recovers exactly the expression in Section 4; substituting the homogeneous-solid coefficients gives the solid-convex-hull reduced model. Both use the same published kinematic branch and gravitational potential, but have different generalized inertia and trajectories.

**Prior-art boundary:** the homogeneous solid inertia tensor is not a SABNAM discovery. The reduced one-coordinate Lagrangian is a direct application of classical rigid-body kinetic energy and the published oloid kinematics. No novelty claim is made for either expression. The remaining scientific task is a reproducible quantitative comparison against an independently specified rolling simulation or experiment, including contact feasibility.


### Endpoint asymptotic

For a diagonal principal tensor \(MR^2\operatorname{diag}(j_p,j_\parallel,j_p)\), the generalized inertia has the leading asymptotic
\[
A(\theta)\sim MR^2\frac{3(4j_p+12j_\parallel+9)}
{64(1+2\cos\theta)}
\quad\text{as }\theta\to\pm2\pi/3.
\]
The coefficient is positive for both implemented mass models. The divergence belongs to the chosen generalized coordinate: finite energy implies the generalized rate tends to zero at the boundary while the physical spin magnitude \(\kappa|\dot\theta|\) may remain bounded. This asymptotic is now covered by a numerical regression test. It does not determine what contact mode follows the boundary.


## 11. Correction note: support-plane normalization

An earlier draft used the constant term of the unnormalized plane equation directly as the height. That omitted the normal norm \(2\cos(\theta/2)\) and therefore gave an incorrect gravitational potential and acceleration law. The current source code and equations use the normalized height \(R(2+\cos\theta)/(4\cos(\theta/2))\). Regression tests check the potential derivative. Any results produced by the earlier potential are superseded and must not be cited.


## 12. Instantaneous two-contact reaction and friction feasibility

For a specified reduced state \((\theta,\dot\theta)\), the code reconstructs the body-frame angular velocity and angular acceleration from the contact-axis direction, computes the centre-of-mass acceleration by differentiating the no-slip velocity at contact \(A\), and evaluates the required contact wrench:
\[
F_c=M(a_G-g_b),\qquad
\tau_c=I_b\alpha_b+\omega_b\times(I_b\omega_b).
\]
The plane normal in body coordinates is
\[
n_b=\frac{(-\sin\theta,\cos\theta,\sqrt{1+2\cos\theta})}
{2\cos(\theta/2)}.
\]
The point-force equations are
\[
f_A+f_B=F_c,\qquad r_A\times f_A+r_B\times f_B=\tau_c.
\]
For two point contacts, the split contains a one-dimensional self-stress: adding \(\lambda\hat d\) to \(f_A\) and subtracting it from \(f_B\) leaves the resultant wrench unchanged. The implementation minimizes the maximum local Coulomb ratio
\[
\mu_{\min}=\min_\lambda\max\left(
\frac{\|f_A-(f_A\cdot n_b)n_b\|}{f_A\cdot n_b},
\frac{\|f_B-(f_B\cdot n_b)n_b\|}{f_B\cdot n_b}
\right)
\]
over this scalar self-stress parameter. The minimization is a deterministic bounded one-dimensional search between the two individual tangential-force cancellation points.

The API oloid_two_contact_reactions returns the force split, normal reactions, tangential forces, required minimum static-friction coefficient, wrench-compatibility residual and required net wrench. It supports both the solid and thin-lamina inertia models. The example examples/oloid_contact_reactions.py runs both.

**Interpretation:** mu_min is a model-based instantaneous sticking requirement, not a measured material coefficient. Positive normal reactions and a supplied real-world mu_s >= mu_min are necessary for this two-point Coulomb test. This diagnostic does not yet solve unilateral contact transitions, impacts, finite contact patches, rolling resistance or a full 3D trajectory with changing contact modes.


## 13. Finite endpoint chart

Set
\[
a=\frac{\sqrt3}{2},\qquad
\sin\frac{\theta}{2}=a\sin\chi,\qquad
-\frac\pi2\leq\chi\leq\frac\pi2.
\]
The theta endpoints now correspond to finite chart boundaries \(\chi=\pm\pi/2\). Define the arc-length-like coordinate \(s\) by
\[
\frac{ds}{d\theta}=\sqrt{A(\theta)},\qquad
g(\chi)=\frac{ds}{d\chi}
=\sqrt{A(\theta(\chi))}\frac{d\theta}{d\chi}.
\]
Although \(A(\theta)\) diverges, \(g(\chi)\) has the finite endpoint limit
\[
g\left(\pm\frac\pi2\right)
=\frac{\sqrt{M}R}{4}\sqrt{3(4j_p+12j_\parallel+9)}.
\]
The implementation evaluates this limit directly at the boundary and evaluates the transformed expression in the interior.

With \(u=\dot s=g(\chi)\dot\chi\), the regular first-order equations are
\[
\dot\chi=\frac{u}{g(\chi)},\qquad
\dot u=-\frac{V_\theta(\theta(\chi))\,\theta_\chi}{g(\chi)}.
\]
Both right-hand sides remain finite at \(\chi=\pm\pi/2\). The functions oloid_endpoint_regularized_metric and oloid_endpoint_regularized_rhs implement this chart for both mass models, with endpoint-limit and interior-equivalence tests.

This removes the coordinate blow-up from the local equations; it does **not** determine the continuation after the boundary. The body changes its active contact description there, so a new contact-mode chart and matching conditions are still required. The current fixed-branch pose integrator therefore stops before crossing the original theta-domain boundary.


## 14. Signed two-contact continuation across the endpoint chart

The endpoint-regularized coordinate can be extended beyond the closed interval
\([-\pi/2,\pi/2]\). Define
\[
a=\frac{\sqrt3}{2},\qquad
\sin\frac{\theta(\chi)}2=a\sin\chi,\qquad
D(\chi)=1-a^2\sin^2\chi.
\]
Then
\[
\theta_\chi=\frac{\sqrt3\cos\chi}{\sqrt{D(\chi)}},
\qquad
\sqrt{1+2\cos\theta}=\sqrt3\,|\cos\chi|.
\]
The nonnegative square root in the original branch formula must be replaced by the **signed** quantity
\[
q_3(\chi)=\sqrt3\cos\chi.
\]
The corresponding body support normal is
\[
n_b(\chi)=\frac{1}{2\sqrt{D(\chi)}}
\begin{pmatrix}
-\sin\theta(\chi)\\
\cos\theta(\chi)\\
\sqrt3\cos\chi
\end{pmatrix}.
\]
It is a unit vector for every real \(\chi\).

The two body contact points on the signed sheet are
\[
r_A=R\begin{pmatrix}\sin\theta\\-(1/2+\cos\theta)\\0\end{pmatrix},
\quad
r_B=R\begin{pmatrix}
0\\
1/2-\dfrac{\cos\theta}{1+\cos\theta}\\
-\dfrac{\sqrt3\cos\chi}{1+\cos\theta}
\end{pmatrix}.
\]
Substitution into the two generating-circle equations shows that \(r_A\in C_1\) and \(r_B\in C_2\). Direct evaluation of the support functional gives
\[
n_b\cdot r_A=n_b\cdot r_B=h_B^-(n_b),
\qquad
\|r_B-r_A\|=\sqrt3R.
\]
Thus both points remain the endpoints of the same exposed support segment through each chart boundary. The third component of the support normal and the \(z\)-coordinate of \(r_B\) change sign continuously; no point-contact mode is introduced by this continuation.

Let \(\hat d=(r_B-r_A)/(\sqrt3R)\). The finite body angular velocity is
\[
\boxed{\omega_b=
\frac{\sqrt3}{2\sqrt{D(\chi)}}\,\dot\chi\,\hat d.}
\]
It is the signed-coordinate form of the published reduced rolling twist. It remains finite at \(\chi=(2k+1)\pi/2\), where \(\dot\theta=0\) but \(\dot\chi\) need not vanish. With \(v_b=-\omega_b\times r_A\), both contact points have zero material velocity because \(\omega_b\) is parallel to \(r_B-r_A\).

For either declared mass model, put \(u=\dot s\), where
\[
g(\chi)=\frac{ds}{d\chi}
=\sqrt{A(\theta(\chi))}\,|\theta_\chi|.
\]
This metric is positive and finite for all real \(\chi\), with endpoint value
\[
g\left(\frac{(2k+1)\pi}{2}\right)
=\frac{\sqrt{M}R}{4}\sqrt{3(4j_p+12j_\parallel+9)}.
\]
The extended reduced equations are
\[
\boxed{
\dot\chi=\frac{u}{g(\chi)},\qquad
\dot u=-\frac{V_\theta(\theta(\chi))\,\theta_\chi}{g(\chi)}.
}
\]
The absolute value belongs in the positive metric \(g\); the signed derivative \(\theta_\chi\) belongs in the potential force. Consequently \(\theta\) reverses direction at a chart edge while \(\chi\) can pass through it smoothly. The conserved energy of the exact reduced flow is
\[
E=\frac12u^2+V(\theta(\chi)).
\]

### What this establishes

The code now includes:
- \`oloid_extended_contact_frame\`: signed support normal, contact endpoints and segment axis for arbitrary real \(\chi\);
- \`oloid_extended_angular_velocity_body\`: finite body angular velocity in the signed chart;
- \`oloid_endpoint_regularized_metric\` and \`oloid_endpoint_regularized_rhs\`: extended positive metric and reduced equations;
- \`integrate_oloid_extended_reduced\`: reduced RK4 integration through chart edges;
- \`integrate_oloid_extended_pose\`: quaternion/COM pose reconstruction with both contact gaps and both no-slip residuals recorded;
- \`examples/extended_contact_branch.py\`: a runnable two-mass-model continuation check.

The new tests verify the support-face equality, constant segment length, two-sided continuity at both chart boundaries, finite metric/RHS, reduced energy conservation, 3D contact gaps, both material no-slip residuals, sampled positive normal reactions, finite friction demand and pose convergence under time-step refinement.

### Critical scope boundary

This is a continuation of the same ideal two-segment support branch on the two signed sheets. It resolves the square-root chart edge in the reduced kinematic/Lagrangian description. It does **not** derive a transition to point contact, unilateral contact activation/deactivation, impact impulses, stick-slip switching, or a full complementarity solution. Nor does the reduced model prove that the computed normal reactions remain nonnegative and the friction demand remains feasible for every extended trajectory. Those remain separate mechanical admissibility gates.


## 15. Regular reaction diagnostics on the signed two-contact branch

The metric has a closed form that avoids evaluating the singular generalized inertia at a chart edge. Let
\[
c(\chi)=1-\frac32\sin^2\chi,\qquad
D(\chi)=1-\frac34\sin^2\chi.
\]
For either declared mass model write the reduced inertia as
\[
A(\theta)=-\frac{MR^2P(c)}
{16(1+c)^2(1+2c)}.
\]
For the thin-lamina model,
\[
P_{\rm lam}(c)=\frac52c^4+c^3-11c^2-24c-12.
\]
For the homogeneous solid, \(P_{\rm sol}\) is the numerator polynomial displayed in Section 10, using the published dimensionless principal moments \(j_\perp,j_\parallel\). Since \(1+c=2D\), \(1+2c=3\cos^2\chi\), and
\[
\theta_\chi=\frac{\sqrt3\cos\chi}{\sqrt D},
\]
the positive metric is exactly
\[
\boxed{g(\chi)=\frac{\sqrt M\,R\sqrt{-P(c(\chi))}}{8D(\chi)^{3/2}}.}
\]
The square-root dependence on mass is required by \(A\propto MR^2\). Its derivative is
\[
\boxed{
g_\chi=g\,c_\chi\left(\frac{P'(c)}{2P(c)}-\frac{3}{4D}\right),
\qquad c_\chi=-3\sin\chi\cos\chi.
}
\]
In particular \(g_\chi=0\) at every chart edge. The implementation tests this derivative against centered finite differences and separately checks the \(\sqrt M\) scaling.

For \(u=\dot s\), the coordinate acceleration is
\[
\ddot\chi=\frac{\dot u}{g}-\frac{u^2g_\chi}{g^3}.
\]
Writing
\[
K(\chi)=\frac{\sqrt3}{2\sqrt D},\qquad
\omega_b=K\dot\chi\,\hat d,
\]
the body angular acceleration follows by differentiating \(K\dot\chi\hat d\):
\[
\alpha_b=
(K_\chi\dot\chi^2+K\ddot\chi)\hat d
+K\dot\chi^2\hat d_\chi.
\]
The COM acceleration is obtained by differentiating the no-slip identity at contact \(A\), with the body-frame transport term included:
\[
a_G^b=-\alpha_b\times r_A
-\omega_b\times\dot r_A^b
+\omega_b\times v_G^b,\qquad
v_G^b=-\omega_b\times r_A.
\]
The required contact wrench is then
\[
F_c=M(a_G^b+g\,n_b),\qquad
\tau_c=I_b\alpha_b+\omega_b\times(I_b\omega_b).
\]
The same one-dimensional point-force self-stress split used on the original branch is solved for the two endpoint forces. The routine raises an arithmetic error if the two-point wrench compatibility residual is not sufficiently small.

The new API \`oloid_endpoint_regularized_metric_derivative\` and \`oloid_extended_two_contact_reactions\` evaluate these expressions without dividing by \(\sqrt{1+2\cos\theta}\). Tests compare the metric derivative to finite differences and check force/moment closure at interior and endpoint states for both mass models.

**Interpretation:** this is a regular instantaneous reaction/friction diagnostic on the signed reduced trajectory. It does not integrate the contact forces or solve complementarity, impacts or stick-slip. A sampled low-speed gravity-driven trajectory has positive normal reactions for both mass models, but a separate zero-gravity, nonzero-speed trajectory produces a negative normal reaction at one contact. This is an explicit counterexample to the assumption that every kinematically admissible signed-branch trajectory is physically maintainable with unilateral contact. A negative normal reaction is reported as infeasible and the friction demand as infinite; it must not be clipped to zero to conceal loss of contact.


## 16. Full signed-cycle contact-axis turning and zero winding

Let \(R(\chi)\in SO(3)\) be any differentiable body-to-world pose lift that keeps the support normal vertical and satisfies the signed two-contact no-slip twist. Let
\[
\hat d_w(\chi)=R(\chi)\hat d_b(\chi)
\]
be the world contact-axis direction. The body angular velocity per unit \(\chi\) is \(K(\chi)\hat d_b\), so
\[
\frac{d\hat d_w}{d\chi}
=R\left(\frac{d\hat d_b}{d\chi}
+K\hat d_b\times\hat d_b\right)
=R\frac{d\hat d_b}{d\chi}.
\]
Since the world support normal is \(e_z=Rn_b\), the ground-plane turning density is
\[
e_z\cdot\left(\hat d_w\times\frac{d\hat d_w}{d\chi}\right)
=n_b\cdot\left(\hat d_b\times\frac{d\hat d_b}{d\chi}\right).
\]
Direct differentiation of the signed contact frame simplifies this to
\[
\boxed{
\rho(\chi)=
\frac{2(3\sin^2\chi-2)}{3\sin^2\chi-4}
=2-\frac{4}{4-3\sin^2\chi}.
}
\]

### Proposition 3. Zero winding of the full signed contact-axis cycle

For any smooth no-slip pose lift over one full signed chart cycle \(\chi\in[0,2\pi]\), the world contact-axis direction is closed and has winding number zero.

**Proof.** The net angular increment of the planar unit vector is
\[
\Delta\varphi=\int_0^{2\pi}\rho(\chi)\,d\chi
=4\pi-4\int_0^{2\pi}\frac{d\chi}{4-3\sin^2\chi}.
\]
The standard trigonometric integral
\[
\int_0^{2\pi}\frac{d\chi}{a-b\sin^2\chi}
=\frac{2\pi}{\sqrt{a(a-b)}}\qquad(a>b>0)
\]
with \(a=4,b=3\) equals \(\pi\). Hence \(\Delta\varphi=4\pi-4\pi=0\). The direction therefore returns to its initial value and its degree is \(W=\Delta\varphi/(2\pi)=0\). Since both \(n_b(2\pi)=n_b(0)\) and \(\hat d_b(2\pi)=\hat d_b(0)\), and their world images are fixed/closed, the initial and final rotations agree on two independent vectors. Hence \(R(2\pi)=R(0)\) in \(SO(3)\): the signed cycle has trivial orientation holonomy. The corresponding \(SU(2)\) lift may end at either sign of its initial lift; conjugation is insensitive to that sign. \(\square\)

The API \`oloid_extended_contact_axis_turning_density\` evaluates \(\rho\). Tests compare it with a centered finite-difference derivative of the contact frame and numerically integrate it over a full cycle. This proposition concerns the geometric signed branch and its ideal no-slip pose lift. It does not assert that every such cycle is physically realizable under unilateral contact: the negative-normal counterexample above shows that some kinematic trajectories lose contact feasibility. This is a derived branch-specific result, not a claim of a new general topological invariant.


## 17. Exact unilateral normal-load speed interval

At fixed \(\chi\), the signed reduced equations have
\[
\dot\chi=\frac{u}{g(\chi)},\qquad
\ddot\chi=\frac{\dot u}{g}-\frac{u^2g_\chi}{g^3}.
\]
The potential contribution to \(\dot u\) is linear in gravitational acceleration \(G\), while the remaining terms in the body angular/linear accelerations are quadratic in \(u\). The required contact wrench and each endpoint normal reaction therefore split exactly as
\[
\boxed{N_i(\chi,u,G)=G\,A_i(\chi)+u^2B_i(\chi),\quad i\in\{A,B\}.}
\]
The coefficients are obtained without fitting:
\[
A_i(\chi)=N_i(\chi,0,1),\qquad
B_i(\chi)=N_i(\chi,1,0).
\]
Here the second and third arguments denote arc speed and gravitational acceleration respectively. For a fixed \(G\), the unilateral condition \(N_A,N_B\ge0\) is the intersection of two scalar inequalities in \(u^2\), hence is an interval in the absolute arc speed (possibly empty or unbounded).

The API \`oloid_extended_unilateral_speed_interval\` returns this interval and both coefficient pairs. Its tests verify the affine-in-\(G\), quadratic-in-\(u\) reconstruction for both mass models and verify that a speed below the endpoint threshold gives nonnegative normal loads while a speed above it produces a negative load.

This is a pointwise unilateral-normal condition only. It does not impose a measured Coulomb friction bound, guarantee feasibility between time samples, or integrate a mode switch. The interval can vary with \(\chi\); a trajectory must remain inside the interval at every point to retain both contacts.
