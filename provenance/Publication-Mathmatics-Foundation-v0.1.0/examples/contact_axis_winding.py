"""Illustrate the contact-axis winding diagnostic on a planar loop.

This synthetic loop demonstrates the numerical/topological API. It is not
claimed to be a dynamically realized oloid rolling trajectory.
"""
import math
from sabnam import contact_axis_winding_number

count = 128
axes = [
    (math.cos(2.0 * math.pi * k / count),
     math.sin(2.0 * math.pi * k / count),
     0.0)
    for k in range(count)
]
axes.append(axes[0])

print("Planar closed contact-axis loop")
print("Winding number:", contact_axis_winding_number(axes))
