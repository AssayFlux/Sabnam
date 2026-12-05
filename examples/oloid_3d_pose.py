"""Reconstruct the 3D rolling pose from the reduced oloid branch."""
from sabnam.dynamics import integrate_oloid_pose

trajectory = integrate_oloid_pose(
    theta0=0.2,
    theta_rate0=0.1,
    total_mass=1.0,
    radius=0.1,
    duration=0.5,
    steps=400,
    mass_model="solid",
)
energy_drift = max(abs(x-trajectory.energy[0]) for x in trajectory.energy)
print("3D pose samples:", len(trajectory.time))
print("initial COM:", trajectory.position_world[0])
print("final COM:", trajectory.position_world[-1])
print("final body-to-world quaternion:", trajectory.orientation_body_to_world[-1])
print("maximum energy drift:", energy_drift)
print("maximum required friction coefficient:",
      max(trajectory.minimum_friction_coefficient))
print("minimum normal reactions:",
      min(x[0] for x in trajectory.normal_reactions),
      min(x[1] for x in trajectory.normal_reactions))
