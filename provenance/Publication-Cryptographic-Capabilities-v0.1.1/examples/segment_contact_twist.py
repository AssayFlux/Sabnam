"""Evaluate one admissible instantaneous segment-contact twist.

This is a kinematic evaluation, not a force-driven rolling simulation.
"""
import math
from sabnam import classify_oloid_contact_face, contact_geometry, oloid_rolling_constraint
from sabnam.geometry import mat_vec, norm

c, s = math.cos(-math.pi/4), math.sin(-math.pi/4)
rotation = ((c, 0.0, s), (0.0, 1.0, 0.0), (-s, 0.0, c))
gap = contact_geometry(rotation, (0.0, 0.0, 0.0)).gap
translation = (0.0, 0.0, -gap)
face = classify_oloid_contact_face(rotation, translation)
b0, b1 = face.body_generators
x0 = tuple(mat_vec(rotation, b0)[i] + translation[i] for i in range(3))
x1 = tuple(mat_vec(rotation, b1)[i] + translation[i] for i in range(3))
d = tuple(x1[i]-x0[i] for i in range(3))
omega = tuple(value/norm(d) for value in d)
twist = oloid_rolling_constraint(omega, rotation, translation)

print("Contact mode:", twist.contact_face.kind)
print("Contact segment length:", twist.contact_face.segment_length)
print("Spatial angular velocity:", twist.angular_velocity)
print("Spatial linear velocity:", twist.spatial_linear_velocity)
print("No-slip twist is compatible with the full segment.")
