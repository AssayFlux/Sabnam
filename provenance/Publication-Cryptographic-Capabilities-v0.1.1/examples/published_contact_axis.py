"""Evaluate the published one-cycle oloid contact-axis path.

The axis is reconstructed from Kuleshov et al.'s analytic contact-point
trajectories. The result is a kinematic-path calculation, not a force-driven
simulation. The proved winding number for this parameter cycle is zero.
"""
import math
from sabnam import contact_axis_winding_number, oloid_contact_axis_direction

count = 256
theta_values = [
    -2.0 * math.pi / 3.0 + (4.0 * math.pi / 3.0) * k / count
    for k in range(count + 1)
]
axes = [oloid_contact_axis_direction(theta) for theta in theta_values]
winding = contact_axis_winding_number(axes)

minimum_second_component = min(axis[1] for axis in axes)
print("Published oloid one-cycle contact-axis path")
print("Samples:", len(axes))
print("Minimum second component (sampled):", minimum_second_component)
print("Winding number:", winding)
