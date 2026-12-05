"""Demonstrate the signed two-contact chart through both endpoint sheets.

This is a reduced-Lagrangian and kinematic continuation check. It is not a
unilateral impact solver, point-contact transition model, or experiment.
"""
import math

from sabnam.dynamics import (
    integrate_oloid_extended_reduced,
    oloid_extended_contact_frame,
    oloid_extended_angular_velocity_body,
)

for mass_model in ("solid", "thin_lamina"):
    trajectory = integrate_oloid_extended_reduced(
        chi0=math.pi/2-0.1,
        arc_speed0=0.2,
        total_mass=1.0,
        radius=0.8,
        duration=1.2,
        steps=600,
        gravity=0.0,
        mass_model=mass_model,
    )
    endpoint_index = min(
        range(len(trajectory.chi)),
        key=lambda index: abs(trajectory.chi[index]-math.pi/2),
    )
    before = oloid_extended_contact_frame(math.pi/2-1e-6, 0.8)
    after = oloid_extended_contact_frame(math.pi/2+1e-6, 0.8)
    omega_before = oloid_extended_angular_velocity_body(math.pi/2-1e-6, 0.1)
    omega_after = oloid_extended_angular_velocity_body(math.pi/2+1e-6, 0.1)
    energy_drift = max(abs(value-trajectory.energy[0]) for value in trajectory.energy)
    print("mass model:", mass_model)
    print("chi range:", min(trajectory.chi), max(trajectory.chi))
    print("theta endpoint:", trajectory.theta[endpoint_index])
    print("maximum energy drift:", energy_drift)
    print("contact A continuity error:", math.dist(before.body_contact_a, after.body_contact_a))
    print("contact B continuity error:", math.dist(before.body_contact_b, after.body_contact_b))
    print("support-normal continuity error:", math.dist(before.body_support_normal, after.body_support_normal))
    print("angular-velocity continuity error:", math.dist(omega_before, omega_after))
