"""Demonstrate signed two-contact continuation through chart endpoints.

The example checks reduced energy, 3D support gaps and both contact no-slip
residuals. It is not a unilateral impact solver or a physical experiment.
"""
import math

from sabnam.dynamics import (
    integrate_oloid_extended_pose,
    oloid_extended_two_contact_reactions,
    oloid_extended_unilateral_speed_interval,
    oloid_extended_contact_frame,
    oloid_extended_angular_velocity_body,
)

for mass_model in ("solid", "thin_lamina"):
    trajectory = integrate_oloid_extended_pose(
        chi0=math.pi/2-0.1,
        arc_speed0=0.2,
        total_mass=1.0,
        radius=0.8,
        duration=1.2,
        steps=600,
        gravity=0.5,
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
    max_gap = max(abs(gap) for pair in trajectory.contact_gaps for gap in pair)
    max_no_slip = max(
        math.sqrt(sum(component*component for component in residual))
        for pair in trajectory.contact_velocity_residuals
        for residual in pair
    )
    print("mass model:", mass_model)
    print("chi range:", min(trajectory.chi), max(trajectory.chi))
    print("theta at nearest chart endpoint:", trajectory.theta[endpoint_index])
    print("maximum energy drift:", energy_drift)
    print("maximum contact gap:", max_gap)
    print("maximum contact no-slip residual:", max_no_slip)
    print("minimum sampled normal reaction:", min(min(pair) for pair in trajectory.normal_reactions))
    print("maximum sampled friction demand:", max(trajectory.minimum_friction_coefficient))
    print("contact A continuity error:", math.dist(before.body_contact_a, after.body_contact_a))
    print("contact B continuity error:", math.dist(before.body_contact_b, after.body_contact_b))
    print("support-normal continuity error:", math.dist(before.body_support_normal, after.body_support_normal))
    print("angular-velocity continuity error:", math.dist(omega_before, omega_after))
    interval = oloid_extended_unilateral_speed_interval(
        math.pi/2,1.0,0.8,gravity=0.5,mass_model=mass_model
    )
    print("normal-feasible arc-speed interval at chi=pi/2:",interval.minimum_speed,interval.maximum_speed)
    for chi in (0.2, math.pi/2, 1.75):
        reaction = oloid_extended_two_contact_reactions(
            chi,0.025,1.0,0.8,gravity=9.81,mass_model=mass_model
        )
        print("reaction chi:",chi)
        print("normal reactions:",reaction.normal_a,reaction.normal_b)
        print("instantaneous minimum friction coefficient:",reaction.minimum_friction_coefficient)
        print("wrench compatibility residual:",reaction.wrench_compatibility_residual)
