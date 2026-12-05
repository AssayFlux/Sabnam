"""Numerically integrate the signed contact-axis turning density.

This is a geometric branch calculation, not a claim that every point on the
full signed cycle is physically feasible under unilateral contact.
"""
import math

from sabnam.dynamics import oloid_extended_contact_axis_turning_density

steps = 20000
width = 2.0*math.pi/steps
values = [
    oloid_extended_contact_axis_turning_density(index*width)
    for index in range(steps+1)
]
turning = width*(
    0.5*values[0] + sum(values[1:-1]) + 0.5*values[-1]
)
winding = turning/(2.0*math.pi)
print("integrated contact-axis angle:", turning)
print("contact-axis winding:", winding)
print("analytic result: zero")
