"""Integrate the ideal one-coordinate two-thin-disk oloid model."""
from sabnam.dynamics import integrate_oloid_reduced

trajectory = integrate_oloid_reduced(
    theta0=0.2,
    theta_rate0=0.1,
    total_mass=1.0,
    radius=1.0,
    duration=0.5,
    steps=400,
)
energy_drift = max(abs(value-trajectory.energy[0]) for value in trajectory.energy)
print("samples:", len(trajectory.time))
print("initial theta/rate:", trajectory.theta[0], trajectory.theta_rate[0])
print("final theta/rate:", trajectory.theta[-1], trajectory.theta_rate[-1])
print("maximum absolute energy drift:", energy_drift)
