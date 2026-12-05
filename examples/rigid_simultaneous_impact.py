"""Demonstrate a frictionless simultaneous Newton impact."""
from sabnam.compliant_contact import RigidBodyState
from sabnam.rigid_impact import ImpactContact, resolve_frictionless_simultaneous_impact

result = resolve_frictionless_simultaneous_impact(
    RigidBodyState((0, 0, 0), (1, 0, 0, 0), (-1, -2, 0), (0, 0, 0)),
    mass=1.0,
    inertia_body=((1, 0, 0), (0, 1, 0), (0, 0, 1)),
    contacts=(
        ImpactContact((0, 0, 0), (1, 0, 0)),
        ImpactContact((0, 0, 0), (0, 1, 0)),
    ),
    restitution=0.0,
)
print("normal impulses:", result.normal_impulses)
print("post-impact velocity:", result.state_after.linear_velocity)
print("kinetic energy change:", result.kinetic_energy_after-result.kinetic_energy_before)
