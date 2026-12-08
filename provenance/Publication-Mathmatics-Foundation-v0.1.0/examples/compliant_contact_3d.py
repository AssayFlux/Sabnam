"""Run a small compliant multi-contact demonstration (illustrative parameters)."""
from sabnam.compliant_contact import (
    ContactParameters, RigidBodyState, integrate_compliant_contacts,
)

state = RigidBodyState(
    position=(0.0, 0.0, -0.005),
    orientation=(1.0, 0.0, 0.0, 0.0),
    linear_velocity=(0.25, 0.0, 0.0),
    angular_velocity_body=(0.0, 0.0, 0.0),
)
parameters = ContactParameters(
    normal_stiffness=2.0e4,
    normal_damping=20.0,
    friction_coefficient=0.35,
    slip_regularization_speed=0.01,
    penetration_regularization_length=0.001,
)
trajectory = integrate_compliant_contacts(
    state,
    mass=1.0,
    inertia_body=((0.2, 0, 0), (0, 0.2, 0), (0, 0, 0.2)),
    body_contact_points=((-0.1, 0, 0), (0.1, 0, 0)),
    support_planes=(((0, 0, 1), 0),),
    parameters=parameters,
    duration=0.02,
    steps=2000,
)
last = trajectory.frames[-1]
print("time:", last.time)
print("position:", last.state.position)
print("linear velocity:", last.state.linear_velocity)
print("contact samples:", len(last.contacts))
print("total normal force:", sum(c.normal_force for c in last.contacts))
print("energy:", last.kinetic_energy)
