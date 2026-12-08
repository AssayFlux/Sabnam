# Analytical benchmark cases — historical regression references

These examples are hand-derived or exact reference cases used by the earlier software tests. They are not experimental observations and are not independent proof of the general solver.

## B1 — Ballistic free fall

For constant acceleration (g_z), the free-flight reference is
[
z(t)=z_0+v_{z,0}t+	frac12g_zt^2,qquad v_z(t)=v_{z,0}+g_zt.
]
The test checks the free-flight branch with no active contact force.

## B2 — Central frictionless impact

For a point mass (m), incoming normal velocity (v_n^-<0), restitution (e), and inverse effective mass (W=1/m), the scalar impulse is
[
lambda=-rac{(1+e)v_n^-}{W},qquad v_n^+=v_n^-+Wlambda.
]
This is the one-contact frictionless Newton restitution case.

## B3 — Orthogonal central inelastic impacts

For independent orthogonal contact normals and identity Delassus matrix, the normal impulses cancel the corresponding incoming velocity components when (e=0). This is a special diagonal case, not a general multi-contact uniqueness theorem.

## B4 — Off-centre impact

An off-centre contact couples linear and angular velocity through the contact Jacobian and effective mass. The specific numerical test belongs to the historical test suite; it does not establish a general frictional impact model.

## B5 — Smooth free rigid rotation

Torque-free rigid-body motion is checked against the declared inertia and integration convention. The test is a numerical regression, not a global error bound.

## Interpretation

Retain each benchmark's exact parameters and expected values in the corresponding test. Record the source commit when reporting execution. Do not describe these cases as physical validation or as an independent oracle unless the oracle implementation is separately derived.
