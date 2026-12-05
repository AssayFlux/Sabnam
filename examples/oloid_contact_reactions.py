"""Evaluate two-contact reactions and minimum static-friction demand."""
from sabnam.dynamics import oloid_two_contact_reactions

for model in ("solid", "thin_lamina"):
    result = oloid_two_contact_reactions(
        theta=0.5,
        theta_rate=0.5,
        total_mass=1.0,
        radius=0.1,
        mass_model=model,
    )
    print("mass model:", model)
    print("normal reactions:", result.normal_a, result.normal_b)
    print("minimum friction coefficient for sticking:", result.minimum_friction_coefficient)
    print("wrench compatibility residual:", result.wrench_compatibility_residual)
    print("contact A force:", result.force_a_body)
    print("contact B force:", result.force_b_body)
