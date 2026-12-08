"""Integrate the homogeneous solid convex-hull oloid model."""
from sabnam.dynamics import (
    integrate_oloid_solid_reduced,
    oloid_homogeneous_solid_inertia_tensor,
)

mass, radius = 1.0, 1.0
inertia = oloid_homogeneous_solid_inertia_tensor(mass, radius)
trajectory = integrate_oloid_solid_reduced(
    theta0=0.2,
    theta_rate0=0.1,
    total_mass=mass,
    radius=radius,
    duration=0.5,
    steps=400,
)
energy_drift = max(abs(value-trajectory.energy[0]) for value in trajectory.energy)
print("body inertia (kg m^2 for the chosen units):", inertia)
print("samples:", len(trajectory.time))
print("initial theta/rate:", trajectory.theta[0], trajectory.theta_rate[0])
print("final theta/rate:", trajectory.theta[-1], trajectory.theta_rate[-1])
print("maximum absolute energy drift:", energy_drift)

print("maximum absolute energy drift per unit initial energy:", energy_drift/abs(trajectory.energy[0]))
