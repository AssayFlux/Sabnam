"""Newton–Euler baseline for a rigid body with explicitly supplied wrenches.

This module is a general mechanics layer, not a complete oloid contact solver.
All vectors and angular velocities are expressed in the world frame; the
inertia tensor is supplied in body coordinates about the centre of mass.
"""
from __future__ import annotations

from dataclasses import dataclass
from math import isfinite
from typing import Iterable

from .geometry import Vec3, _rotation3, _v3, cross, dot, mat_vec, transpose


Mat3 = tuple[Vec3, Vec3, Vec3]


def _matmul(a: Mat3, b: Mat3) -> Mat3:
    bt = transpose(b)
    return tuple(tuple(dot(row, col) for col in bt) for row in a)  # type: ignore[return-value]


def _matrix3(value: Iterable[Iterable[float]]) -> Mat3:
    rows = tuple(_v3(row) for row in value)
    if len(rows) != 3:
        raise ValueError("a finite 3x3 matrix is required")
    return rows  # type: ignore[return-value]


def _inverse_spd(a: Mat3, tol: float = 1e-12) -> Mat3:
    """Invert a symmetric positive-definite 3x3 matrix with scale-aware checks."""
    scale = max(abs(value) for row in a for value in row)
    if scale == 0.0:
        raise ValueError("inertia tensor must be positive definite")
    if any(abs(a[i][j] - a[j][i])/scale > tol
           for i in range(3) for j in range(3)):
        raise ValueError("inertia tensor must be symmetric")
    b = tuple(tuple(value/scale for value in row) for row in a)
    a00, a01, a02 = b[0]
    a10, a11, a12 = b[1]
    a20, a21, a22 = b[2]
    c00 = a11*a22 - a12*a21
    c01 = a12*a20 - a10*a22
    c02 = a10*a21 - a11*a20
    c10 = a02*a21 - a01*a22
    c11 = a00*a22 - a02*a20
    c12 = a01*a20 - a00*a21
    c20 = a01*a12 - a02*a11
    c21 = a02*a10 - a00*a12
    c22 = a00*a11 - a01*a10
    det = a00*c00 + a01*c01 + a02*c02
    minor2 = a00*a11 - a01*a10
    if a00 <= tol or minor2 <= tol or det <= tol:
        raise ValueError("inertia tensor must be positive definite")
    inverse_scaled = tuple(tuple(x/det for x in row) for row in (
        (c00, c10, c20), (c01, c11, c21), (c02, c12, c22)
    ))
    return tuple(tuple(x/scale for x in row) for row in inverse_scaled)  # type: ignore[return-value]

@dataclass(frozen=True)
class NewtonEulerAcceleration:
    """Centre-of-mass linear and world angular acceleration."""
    linear: Vec3
    angular: Vec3
    net_force: Vec3
    net_torque: Vec3


@dataclass(frozen=True)
class ContactWrench:
    """Resultant force and moment about a specified centre."""
    force: Vec3
    torque: Vec3


def contact_wrench(
    center_of_mass: Iterable[float],
    contacts: Iterable[tuple[Iterable[float], Iterable[float]]],
) -> ContactWrench:
    """Sum point forces and their moments; positions and forces are world-frame.

    A distributed segment traction must be integrated or discretized by the
    caller. This helper does not choose a contact-force distribution.
    """
    center = _v3(center_of_mass)
    total_force = (0.0, 0.0, 0.0)
    total_torque = (0.0, 0.0, 0.0)
    count = 0
    for position, force in contacts:
        arm = tuple(_v3(position)[i] - center[i] for i in range(3))
        f = _v3(force)
        moment = cross(arm, f)
        total_force = tuple(total_force[i] + f[i] for i in range(3))
        total_torque = tuple(total_torque[i] + moment[i] for i in range(3))
        count += 1
    if count == 0:
        raise ValueError("at least one contact force is required")
    return ContactWrench(total_force, total_torque)


def sticking_contact_residual(
    center_velocity: Iterable[float],
    angular_velocity_world: Iterable[float],
    center_of_mass: Iterable[float],
    contact_position: Iterable[float],
) -> Vec3:
    """Velocity of a material contact point; ideal sticking requires zero."""
    velocity = _v3(center_velocity)
    omega = _v3(angular_velocity_world)
    center = _v3(center_of_mass)
    point = _v3(contact_position)
    arm = tuple(point[i] - center[i] for i in range(3))
    rotational = cross(omega, arm)
    return tuple(velocity[i] + rotational[i] for i in range(3))  # type: ignore[return-value]


def newton_euler_acceleration(
    mass: float,
    inertia_body: Iterable[Iterable[float]],
    rotation_body_to_world: Iterable[Iterable[float]],
    angular_velocity_world: Iterable[float],
    applied_force_world: Iterable[float],
    applied_torque_world: Iterable[float] = (0.0, 0.0, 0.0),
    gravity_world: Iterable[float] = (0.0, 0.0, -9.81),
) -> NewtonEulerAcceleration:
    """Evaluate Newton–Euler accelerations from a supplied external wrench.

    The body inertia is constant in body coordinates and is about the centre
    of mass. The orientation matrix maps body coordinates to world coordinates.
    Contact reactions, friction and impacts must be supplied by a separate
    contact solver; this function does not infer them.
    """
    mass = float(mass)
    if not isfinite(mass) or mass <= 0.0:
        raise ValueError("mass must be finite and positive")
    inertia = _matrix3(inertia_body)
    inverse_body = _inverse_spd(inertia)
    rotation = _rotation3(rotation_body_to_world, 1e-8)
    omega = _v3(angular_velocity_world)
    applied_force = _v3(applied_force_world)
    applied_torque = _v3(applied_torque_world)
    gravity = _v3(gravity_world)

    inertia_world = _matmul(_matmul(rotation, inertia), transpose(rotation))
    inverse_world = _matmul(_matmul(rotation, inverse_body), transpose(rotation))
    weight = tuple(mass*x for x in gravity)
    net_force = tuple(applied_force[i] + weight[i] for i in range(3))
    angular_momentum = mat_vec(inertia_world, omega)
    gyroscopic = cross(omega, angular_momentum)
    angular_rhs = tuple(applied_torque[i] - gyroscopic[i] for i in range(3))
    return NewtonEulerAcceleration(
        tuple(x/mass for x in net_force),  # type: ignore[arg-type]
        mat_vec(inverse_world, angular_rhs),
        net_force, applied_torque,
    )


def _validate_oloid_reduced_state(theta: float, mass: float, radius: float) -> tuple[float, float, float]:
    from math import pi
    theta, mass, radius = float(theta), float(mass), float(radius)
    if not all(isfinite(x) for x in (theta, mass, radius)):
        raise ValueError("theta, mass and radius must be finite")
    if mass <= 0.0 or radius <= 0.0:
        raise ValueError("mass and radius must be positive")
    limit = 2.0 * pi / 3.0
    if not -limit < theta < limit:
        raise ValueError("reduced dynamics require -2pi/3 < theta < 2pi/3")
    return theta, mass, radius


def oloid_two_lamina_inertia_tensor(total_mass: float, radius: float) -> Mat3:
    """Inertia of two equal-mass, uniform, zero-thickness circular laminae.

    The disk planes are x-y and y-z, their centres are (0,-R/2,0) and
    (0,+R/2,0), and their common centre of mass is the origin. This is a
    specified thin-disk assembly model, not the inertia of a homogeneous
    solid convex hull.
    """
    mass, radius = float(total_mass), float(radius)
    if not isfinite(mass) or not isfinite(radius) or mass <= 0.0 or radius <= 0.0:
        raise ValueError("total mass and radius must be finite and positive")
    scale = mass * radius * radius
    return (
        (5.0*scale/8.0, 0.0, 0.0),
        (0.0, scale/4.0, 0.0),
        (0.0, 0.0, 5.0*scale/8.0),
    )


def oloid_reduced_mass_coefficient(theta: float, total_mass: float, radius: float) -> float:
    """Generalized inertia A(theta) for the ideal two-contact thin-lamina model."""
    from math import cos
    theta, mass, radius = _validate_oloid_reduced_state(theta, total_mass, radius)
    c = cos(theta)
    numerator = (2.0 + 2.0*c - c*c) * (5.0*c*c + 12.0*c + 12.0)
    denominator = 32.0 * (1.0+c)**2 * (1.0+2.0*c)
    return mass * radius * radius * numerator / denominator


def oloid_reduced_mass_derivative(theta: float, total_mass: float, radius: float) -> float:
    """Analytic derivative dA/dtheta for oloid_reduced_mass_coefficient."""
    from math import cos, sin
    theta, mass, radius = _validate_oloid_reduced_state(theta, total_mass, radius)
    c = cos(theta)
    polynomial = 5*c**5 + 20*c**4 + 37*c**3 + 77*c**2 + 74*c + 24
    denominator = 16.0 * (1.0+c)**3 * (1.0+2.0*c)**2
    return mass * radius * radius * sin(theta) * polynomial / denominator


def oloid_reduced_potential_energy(
    theta: float, total_mass: float, radius: float, gravity: float = 9.81
) -> float:
    """Gravitational potential for the normalized Kuleshov support plane."""
    from math import cos
    theta, mass, radius = _validate_oloid_reduced_state(theta, total_mass, radius)
    gravity = float(gravity)
    if not isfinite(gravity) or gravity < 0.0:
        raise ValueError("gravity must be finite and nonnegative")
    return mass * gravity * radius * (2.0 + cos(theta)) / (4.0 * __import__("math").cos(theta/2.0))


def oloid_reduced_acceleration(
    theta: float, theta_rate: float, total_mass: float, radius: float,
    gravity: float = 9.81,
) -> float:
    """Evaluate theta_ddot from the one-degree-of-freedom Lagrange equation."""
    from math import isfinite, sin
    theta, mass, radius = _validate_oloid_reduced_state(theta, total_mass, radius)
    theta_rate = float(theta_rate)
    gravity = float(gravity)
    if not isfinite(theta_rate) or not isfinite(gravity) or gravity < 0.0:
        raise ValueError("theta_rate must be finite and gravity nonnegative")
    inertia = oloid_reduced_mass_coefficient(theta, mass, radius)
    inertia_prime = oloid_reduced_mass_derivative(theta, mass, radius)
    potential_prime = -mass * gravity * radius * cos(theta) * sin(theta/2.0) / (4.0 * (1.0 + cos(theta)))
    return -(0.5*inertia_prime*theta_rate*theta_rate + potential_prime) / inertia


@dataclass(frozen=True)
class OloidReducedTrajectory:
    """Fixed-step RK4 samples for the ideal one-coordinate model."""
    time: tuple[float, ...]
    theta: tuple[float, ...]
    theta_rate: tuple[float, ...]
    energy: tuple[float, ...]


def integrate_oloid_reduced(
    theta0: float, theta_rate0: float, total_mass: float, radius: float,
    duration: float, steps: int, gravity: float = 9.81,
) -> OloidReducedTrajectory:
    """Integrate the reduced Lagrange equation with classical fixed-step RK4.

    This is a numerical integrator for the stated thin-lamina model only.
    It is not symplectic and does not preserve energy exactly; refinement
    should reduce the energy error for smooth trajectories away from endpoints.
    """
    from math import isfinite
    theta, mass, radius = _validate_oloid_reduced_state(theta0, total_mass, radius)
    rate = float(theta_rate0)
    duration, gravity = float(duration), float(gravity)
    if not isfinite(rate) or not isfinite(duration) or duration <= 0.0:
        raise ValueError("initial rate and duration must be finite; duration must be positive")
    if not isfinite(gravity) or gravity < 0.0:
        raise ValueError("gravity must be finite and nonnegative")
    if isinstance(steps, bool) or not isinstance(steps, int) or steps <= 0:
        raise ValueError("steps must be a positive integer")

    dt = duration / steps
    times = [0.0]
    angles = [theta]
    rates = [rate]
    energies = [oloid_reduced_potential_energy(theta, mass, radius, gravity)
                + 0.5*oloid_reduced_mass_coefficient(theta, mass, radius)*rate*rate]

    def rhs(q: float, q_rate: float) -> tuple[float, float]:
        return q_rate, oloid_reduced_acceleration(q, q_rate, mass, radius, gravity)

    for index in range(steps):
        k1q, k1v = rhs(theta, rate)
        k2q, k2v = rhs(theta + 0.5*dt*k1q, rate + 0.5*dt*k1v)
        k3q, k3v = rhs(theta + 0.5*dt*k2q, rate + 0.5*dt*k2v)
        k4q, k4v = rhs(theta + dt*k3q, rate + dt*k3v)
        theta += dt*(k1q + 2*k2q + 2*k3q + k4q)/6.0
        rate += dt*(k1v + 2*k2v + 2*k3v + k4v)/6.0
        time = (index+1)*dt
        energy = (
            oloid_reduced_potential_energy(theta, mass, radius, gravity)
            + 0.5*oloid_reduced_mass_coefficient(theta, mass, radius)*rate*rate
        )
        times.append(time)
        angles.append(theta)
        rates.append(rate)
        energies.append(energy)

    return OloidReducedTrajectory(tuple(times), tuple(angles), tuple(rates), tuple(energies))



def _oloid_complete_elliptic_ke() -> tuple[float, float]:
    """Complete elliptic K and E at parameter m=3/4 via the AGM."""
    from math import pi, sqrt
    parameter = 0.75
    a, b = 1.0, sqrt(1.0-parameter)
    coefficients = [sqrt(parameter)]
    for _ in range(32):
        c = 0.5*(a-b)
        next_a = 0.5*(a+b)
        next_b = sqrt(a*b)
        coefficients.append(c)
        a, b = next_a, next_b
        if abs(a-b) <= 2.0e-16*a:
            break
    else:
        raise ArithmeticError("elliptic AGM did not converge")
    first = pi/(2.0*a)
    correction = sum((2.0**(index-1))*value*value
                     for index, value in enumerate(coefficients))
    second = first*(1.0-correction)
    return first, second


def oloid_homogeneous_solid_inertia_tensor(total_mass: float, radius: float) -> Mat3:
    """Centroidal inertia of a uniform-density solid convex-hull oloid.

    Body axes follow Kuleshov et al.: e2 joins the generating-circle centres;
    e1 and e3 are the two perpendicular transverse principal axes. The
    dimensionless moments are derived from Huisman (2026), arXiv:2603.15145.
    The mass is the mass of the solid convex hull, not the two generating disks.
    """
    mass, radius = float(total_mass), float(radius)
    if not isfinite(mass) or not isfinite(radius) or mass <= 0.0 or radius <= 0.0:
        raise ValueError("total mass and radius must be finite and positive")
    from math import sqrt
    k, e = _oloid_complete_elliptic_ke()
    i_parallel_density = (32.0*e/45.0 - 2.0*k/45.0)
    i_transverse_density = (71.0*e/45.0 - 19.0*k/90.0)
    volume_density = (2.0*k/3.0 + 4.0*e/3.0)
    i_parallel = i_parallel_density/volume_density
    i_transverse = i_transverse_density/volume_density
    scale = mass*radius*radius
    return (
        (i_transverse*scale, 0.0, 0.0),
        (0.0, i_parallel*scale, 0.0),
        (0.0, 0.0, i_transverse*scale),
    )


def oloid_solid_reduced_mass_coefficient(theta: float, total_mass: float, radius: float) -> float:
    """Generalized inertia for a homogeneous solid convex-hull oloid."""
    from math import cos
    theta, mass, radius = _validate_oloid_reduced_state(theta, total_mass, radius)
    inertia = oloid_homogeneous_solid_inertia_tensor(mass, radius)
    jp = inertia[0][0]/(mass*radius*radius)
    jpar = inertia[1][1]/(mass*radius*radius)
    c = cos(theta)
    numerator = (
        4*jp*c**4 - 4*jpar*c**4 + c**4
        + 8*jp*c**3 - 8*jpar*c**3 - 2*c**3
        - 12*jpar*c**2 - 8*c**2 - 16*jp*c - 8*jpar*c
        - 12*c - 8*jp - 4*jpar - 6
    )
    denominator = 16.0*(1.0+c)**2*(1.0+2.0*c)
    return -mass*radius*radius*numerator/denominator


def oloid_solid_reduced_mass_derivative(theta: float, total_mass: float, radius: float) -> float:
    """Analytic derivative of the homogeneous-solid generalized inertia."""
    from math import cos, sin
    theta, mass, radius = _validate_oloid_reduced_state(theta, total_mass, radius)
    inertia = oloid_homogeneous_solid_inertia_tensor(mass, radius)
    jp = inertia[0][0]/(mass*radius*radius)
    jpar = inertia[1][1]/(mass*radius*radius)
    c = cos(theta)
    polynomial = (
        (4*jp-4*jpar+1)*c**5
        + (16*jp-16*jpar+4)*c**4
        + (28*jp-16*jpar+5)*c**3
        + (44*jp-8*jpar+13)*c**2
        + (32*jp+4*jpar+16)*c
        + 8*jp+4*jpar+6
    )
    return mass*radius*radius*sin(theta)*polynomial / (
        8.0*(1.0+c)**3*(1.0+2.0*c)**2
    )


def oloid_solid_reduced_acceleration(
    theta: float, theta_rate: float, total_mass: float, radius: float,
    gravity: float = 9.81,
) -> float:
    """Gravity-driven theta acceleration for the homogeneous-solid oloid."""
    from math import isfinite, sin
    theta, mass, radius = _validate_oloid_reduced_state(theta, total_mass, radius)
    theta_rate, gravity = float(theta_rate), float(gravity)
    if not isfinite(theta_rate) or not isfinite(gravity) or gravity < 0.0:
        raise ValueError("theta_rate must be finite and gravity nonnegative")
    a = oloid_solid_reduced_mass_coefficient(theta, mass, radius)
    ap = oloid_solid_reduced_mass_derivative(theta, mass, radius)
    vp = -mass*gravity*radius*cos(theta)*sin(theta/2.0)/(4.0*(1.0+cos(theta)))
    return -(0.5*ap*theta_rate*theta_rate+vp)/a


def integrate_oloid_solid_reduced(
    theta0: float, theta_rate0: float, total_mass: float, radius: float,
    duration: float, steps: int, gravity: float = 9.81,
) -> OloidReducedTrajectory:
    """Fixed-step RK4 integration for the homogeneous-solid reduced model."""
    from math import isfinite
    theta, mass, radius = _validate_oloid_reduced_state(theta0, total_mass, radius)
    rate, duration, gravity = float(theta_rate0), float(duration), float(gravity)
    if not isfinite(rate) or not isfinite(duration) or duration <= 0.0:
        raise ValueError("initial rate and duration must be finite; duration must be positive")
    if not isfinite(gravity) or gravity < 0.0:
        raise ValueError("gravity must be finite and nonnegative")
    if isinstance(steps, bool) or not isinstance(steps, int) or steps <= 0:
        raise ValueError("steps must be a positive integer")
    dt = duration/steps
    times, angles, rates, energies = [0.0], [theta], [rate], []
    def energy(q: float, q_rate: float) -> float:
        return (0.5*oloid_solid_reduced_mass_coefficient(q, mass, radius)*q_rate*q_rate
                + oloid_reduced_potential_energy(q, mass, radius, gravity))
    energies.append(energy(theta, rate))
    def rhs(q: float, q_rate: float) -> tuple[float, float]:
        return q_rate, oloid_solid_reduced_acceleration(q, q_rate, mass, radius, gravity)
    for index in range(steps):
        k1q,k1v=rhs(theta,rate)
        k2q,k2v=rhs(theta+dt*k1q/2,rate+dt*k1v/2)
        k3q,k3v=rhs(theta+dt*k2q/2,rate+dt*k2v/2)
        k4q,k4v=rhs(theta+dt*k3q,rate+dt*k3v)
        theta += dt*(k1q+2*k2q+2*k3q+k4q)/6
        rate += dt*(k1v+2*k2v+2*k3v+k4v)/6
        times.append((index+1)*dt)
        angles.append(theta)
        rates.append(rate)
        energies.append(energy(theta,rate))
    return OloidReducedTrajectory(tuple(times),tuple(angles),tuple(rates),tuple(energies))
