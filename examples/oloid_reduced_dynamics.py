"""One-DOF ideal-rolling model for two uniform thin disks.

This is a stated mass-distribution model, not a homogeneous solid-oloid model.
"""
from sabnam.dynamics import (
    oloid_reduced_acceleration,
    oloid_reduced_mass_coefficient,
    oloid_reduced_potential_energy,
    oloid_two_lamina_inertia_tensor,
)

mass, radius, theta, theta_rate = 1.0, 1.0, 0.35, 0.2
print("body inertia:", oloid_two_lamina_inertia_tensor(mass, radius))
print("generalized inertia:", oloid_reduced_mass_coefficient(theta, mass, radius))
print("gravitational potential:", oloid_reduced_potential_energy(theta, mass, radius))
print("theta acceleration:", oloid_reduced_acceleration(theta, theta_rate, mass, radius))
