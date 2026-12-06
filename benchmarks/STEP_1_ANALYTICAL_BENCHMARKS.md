# Step 1 Analytical Benchmark Cases

These are exact or directly hand-derived reference cases for regression testing. They are not measurements and are not independent-solver comparisons.

## B1. Ballistic free fall

A unit-mass body starts at \(z_0=10\), \(v_{z,0}=0\), with constant gravity \(g_z=-9.81\), and remains separated from the support plane. At \(t=0.1\),
\[
z(t)=z_0+v_{z,0}t+\tfrac12g_zt^2=9.95095,
\qquad
v_z(t)=v_{z,0}+g_zt=-0.981.
\]
The compliant solver test checks these values and zero normal contact force.

## B2. Central frictionless impact with restitution

Take \(m=2\), \(v_n^-=-2\), \(e=0.5\), and a central contact with unit normal. The effective inverse mass is \(W=1/m=0.5\). The complementarity equality gives
\[
\lambda=-\frac{(1+e)v_n^-}{W}=6,
\qquad v_n^+=v_n^-+W\lambda=1.
\]
The kinetic energies are
\[
K^-=\tfrac12(2)(2^2)=4,
\qquad K^+=\tfrac12(2)(1^2)=1.
\]
The test checks the impulse, post-impact speed and energy.

## B3. Two orthogonal central inelastic impacts

For a unit mass with initial velocity \((-1,-2,0)\), identity inertia, two orthogonal central contact normals \(e_x,e_y\), and \(e=0\), the Delassus matrix is the 2 × 2 identity. The impulses are \((1,2)\), the post-impact velocity is zero, and the kinetic energy falls from \(\tfrac12(1^2+2^2)=2.5\) to zero.

## B4. Off-centre inelastic impact

For \(m=1\), identity inertia, contact arm \(r=e_x\), normal \(n=e_y\), initial centre velocity \(-e_y\), zero angular velocity and \(e=0\), the contact Jacobian is \((e_y^T,e_z^T)\), giving scalar Delassus value 2. Thus
\[
\lambda=\tfrac12,\quad v_y^+=-\tfrac12,\quad \omega_z^+=\tfrac12.
\]
The contact-point normal speed is zero and final kinetic energy is 0.25, compared with initial 0.5. The regression test checks both translation and rotation.

## B5. Smooth free rigid rotation

A spherical body with identity inertia, no applied torque, and constant body angular velocity \(\omega=(0,0,1)\) has an exact one-parameter quaternion rotation. The N/2N/4N refinement test uses this smooth nontrivial solution to estimate the numerical order of the RK4 implementation. The observed order is a diagnostic and depends on the chosen step sizes; it is not a universal convergence theorem.

## Interpretation

Passing these tests verifies the implementation against selected analytic cases. It does not establish accuracy for all stiff contact regimes, frictional rigid impacts or arbitrary simultaneous contacts. Those require independent numerical solvers, conditioning analysis and time-step refinement. Physical specimen validation is out of scope.
