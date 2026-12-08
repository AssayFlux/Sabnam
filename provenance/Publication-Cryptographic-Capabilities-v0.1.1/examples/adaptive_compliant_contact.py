"""Demonstrate adaptive integration of the regularized compliant ODE."""
from sabnam.compliant_contact import ContactParameters, RigidBodyState
from sabnam.integration import integrate_compliant_contacts_adaptive

result = integrate_compliant_contacts_adaptive(
    RigidBodyState((0, 0, -0.002), (1, 0, 0, 0), (0.1, 0, 0), (0, 0, 0)),
    mass=1.0,
    inertia_body=((0.2, 0, 0), (0, 0.2, 0), (0, 0, 0.2)),
    body_contact_points=((-0.1, 0, 0), (0.1, 0, 0)),
    support_planes=(((0, 0, 1), 0),),
    parameters=ContactParameters(2e4, 20, 0.35, 0.01, 0.001),
    duration=0.01,
    absolute_tolerance=1e-8,
    relative_tolerance=1e-6,
)
last = result.trajectory.frames[-1]
print("accepted/rejected:", result.statistics.accepted_steps, result.statistics.rejected_steps)
print("final position:", last.state.position)
print("final linear velocity:", last.state.linear_velocity)
