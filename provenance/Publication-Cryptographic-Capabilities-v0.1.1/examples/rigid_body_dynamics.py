"""Evaluate a generic rigid-body Newton–Euler step (not an oloid simulation)."""
from sabnam.dynamics import newton_euler_acceleration

identity = ((1.0, 0.0, 0.0), (0.0, 1.0, 0.0), (0.0, 0.0, 1.0))
result = newton_euler_acceleration(
    mass=2.0,
    inertia_body=((1.0, 0.0, 0.0), (0.0, 2.0, 0.0), (0.0, 0.0, 3.0)),
    rotation_body_to_world=identity,
    angular_velocity_world=(0.0, 0.0, 1.0),
    applied_force_world=(4.0, 0.0, 0.0),
    applied_torque_world=(0.0, 0.0, 0.0),
)
print("centre-of-mass acceleration:", result.linear)
print("world angular acceleration:", result.angular)
