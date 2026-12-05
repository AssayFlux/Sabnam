"""Independent regression diagnostics for published oloid kinematics.

This is a numerical reproduction of Kuleshov et al. (2011) geometry plus
constraint checks for SABNAM's reduced 3D pose reconstruction. It is not an
experimental validation or a full hybrid contact simulation.
"""
from math import hypot, sqrt
from sabnam.rolling import oloid_contact_parameterization, oloid_contact_trajectories
from sabnam.dynamics import integrate_oloid_pose, _quat_rotate
from sabnam.geometry import cross

radius=0.1
parameters=(-1.8,-1.2,-0.6,0.0,0.6,1.2,1.8)
segment_error=0.0
for theta in parameters:
    body=oloid_contact_parameterization(theta,radius)
    ground=oloid_contact_trajectories(theta,radius)
    segment_error=max(segment_error,abs(body.separation-sqrt(3.0)*radius))
    segment_error=max(segment_error,abs(ground.separation-sqrt(3.0)*radius))
print("maximum published contact-segment length error:",segment_error)

for mass_model in ("solid","thin_lamina"):
    trajectory=integrate_oloid_pose(
        theta0=0.25,theta_rate0=0.15,total_mass=1.2,radius=radius,
        duration=0.12,steps=240,mass_model=mass_model,
    )
    max_no_slip=0.0
    max_gap=0.0
    for index,theta in enumerate(trajectory.theta):
        q=trajectory.orientation_body_to_world[index]
        p=trajectory.position_world[index]
        omega=trajectory.angular_velocity_body[index]
        contacts=(
            (radius*__import__("math").sin(theta),
             -radius*(0.5+__import__("math").cos(theta)),0.0),
            (0.0,radius*(0.5-__import__("math").cos(theta)/(1+__import__("math").cos(theta))),
             -radius*sqrt(1+2*__import__("math").cos(theta))/(1+__import__("math").cos(theta))),
        )
        for contact in contacts:
            world=_quat_rotate(q,contact)
            max_gap=max(max_gap,abs(p[2]+world[2]))
            spin=_quat_rotate(q,cross(omega,contact))
            residual=tuple(trajectory.com_velocity_world[index][j]+spin[j] for j in range(3))
            max_no_slip=max(max_no_slip,hypot(hypot(residual[0],residual[1]),residual[2]))
    energy_error=max(abs(value-trajectory.energy[0]) for value in trajectory.energy)
    print("mass model:",mass_model)
    print("samples:",len(trajectory.time))
    print("maximum two-contact no-slip residual:",max_no_slip)
    print("maximum support-plane gap residual:",max_gap)
    print("maximum absolute energy drift:",energy_error)
    print("minimum normal reaction:",min(min(pair) for pair in trajectory.normal_reactions))
    print("maximum instantaneous friction demand:",max(trajectory.minimum_friction_coefficient))
