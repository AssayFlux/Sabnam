"""Newton–Euler baseline for a rigid body with explicitly supplied wrenches.

This module is a general mechanics layer, not a complete oloid contact solver.
All vectors and angular velocities are expressed in the world frame; the
inertia tensor is supplied in body coordinates about the centre of mass.
"""
from __future__ import annotations

from dataclasses import dataclass
from math import isfinite, sqrt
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
    """Invert an SPD 3x3 matrix by scaled Cholesky factorization.

    Symmetry is checked relative to the matrix scale. Positive Cholesky pivots
    are tested against zero, not an arbitrary absolute conditioning threshold:
    valid anisotropic tensors are accepted whenever their positive definiteness
    is resolvable in binary64. Extremely ill-conditioned inputs can still lose
    positive definiteness to floating-point rounding and are rejected.
    """
    scale = max(abs(value) for row in a for value in row)
    if not isfinite(scale) or scale == 0.0:
        raise ValueError("inertia tensor must be finite and positive definite")
    if any(abs(a[i][j] - a[j][i]) / scale > tol
           for i in range(3) for j in range(3)):
        raise ValueError("inertia tensor must be symmetric")
    b = tuple(tuple(value / scale for value in row) for row in a)

    # Lower-triangular Cholesky factor L with b = L L^T.
    l00_sq = b[0][0]
    if not isfinite(l00_sq) or l00_sq <= 0.0:
        raise ValueError("inertia tensor must be positive definite")
    l00 = sqrt(l00_sq)
    l10, l20 = b[1][0] / l00, b[2][0] / l00
    l11_sq = b[1][1] - l10*l10
    if not isfinite(l11_sq) or l11_sq <= 0.0:
        raise ValueError("inertia tensor must be positive definite")
    l11 = sqrt(l11_sq)
    l21 = (b[2][1] - l20*l10) / l11
    l22_sq = b[2][2] - l20*l20 - l21*l21
    if not isfinite(l22_sq) or l22_sq <= 0.0:
        raise ValueError("inertia tensor must be positive definite")
    l22 = sqrt(l22_sq)
    lower = ((l00, 0.0, 0.0), (l10, l11, 0.0), (l20, l21, l22))

    # Solve L y = e_j and L^T x = y for each inverse column.
    columns = []
    for j in range(3):
        rhs = tuple(1.0 if i == j else 0.0 for i in range(3))
        y = (
            rhs[0] / lower[0][0],
            (rhs[1] - lower[1][0]*(rhs[0]/lower[0][0])) / lower[1][1],
            (rhs[2] - lower[2][0]*(rhs[0]/lower[0][0])
             - lower[2][1]*((rhs[1] - lower[1][0]*(rhs[0]/lower[0][0])) / lower[1][1])) / lower[2][2],
        )
        x2 = y[2] / lower[2][2]
        x1 = (y[1] - lower[2][1]*x2) / lower[1][1]
        x0 = (y[0] - lower[1][0]*x1 - lower[2][0]*x2) / lower[0][0]
        columns.append((x0, x1, x2))
    inverse_scaled = tuple(tuple(columns[j][i] for j in range(3)) for i in range(3))
    result = tuple(tuple(value / scale for value in row) for row in inverse_scaled)
    if not all(isfinite(value) for row in result for value in row):
        raise ValueError("inertia inverse is not representable at binary64 precision")
    return result  # type: ignore[return-value]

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
    return mass * gravity * radius * (2.0 + cos(theta)) / (4.0 * cos(theta/2.0))


def oloid_reduced_acceleration(
    theta: float, theta_rate: float, total_mass: float, radius: float,
    gravity: float = 9.81,
) -> float:
    """Evaluate theta_ddot from the one-degree-of-freedom Lagrange equation."""
    from math import isfinite, sin, cos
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
    from math import isfinite, sin, cos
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



@dataclass(frozen=True)
class OloidContactReaction:
    """Two-point reaction split and Coulomb demand for a reduced rolling state."""
    force_a_body: Vec3
    force_b_body: Vec3
    normal_a: float
    normal_b: float
    friction_a_body: Vec3
    friction_b_body: Vec3
    minimum_friction_coefficient: float
    wrench_compatibility_residual: float
    self_stress_parameter: float
    required_force_body: Vec3
    required_torque_body: Vec3


def oloid_two_contact_reactions(
    theta: float, theta_rate: float, total_mass: float, radius: float,
    gravity: float = 9.81, mass_model: str = "solid",
) -> OloidContactReaction:
    """Recover ideal two-contact reactions for a reduced one-coordinate state.

    The force split is selected by minimizing the larger Coulomb ratio at the
    two contacts over the one-dimensional internal self-stress. This is an
    instantaneous rigid-body feasibility diagnostic, not an impact solver.
    The caller must still compare minimum_friction_coefficient with the
    material's measured static-friction coefficient.
    """
    from math import cos, sin, sqrt
    theta, mass, radius = _validate_oloid_reduced_state(theta,total_mass,radius)
    theta_rate, gravity = float(theta_rate), float(gravity)
    if not isfinite(theta_rate) or not isfinite(gravity) or gravity < 0.0:
        raise ValueError("theta_rate must be finite and gravity nonnegative")
    if mass_model not in ("solid", "thin_lamina"):
        raise ValueError("mass_model must be 'solid' or 'thin_lamina'")
    if mass_model == "solid":
        inertia = oloid_homogeneous_solid_inertia_tensor(mass,radius)
        theta_acc = oloid_solid_reduced_acceleration(theta,theta_rate,mass,radius,gravity)
    else:
        inertia = oloid_two_lamina_inertia_tensor(mass,radius)
        theta_acc = oloid_reduced_acceleration(theta,theta_rate,mass,radius,gravity)

    c, s = cos(theta), sin(theta)
    q = sqrt(1.0+2.0*c)
    d = (
        -radius*s,
        radius*(1.0+c+c*c)/(1.0+c),
        -radius*q/(1.0+c),
    )
    d_norm = sqrt(dot(d,d))
    dhat = tuple(x/d_norm for x in d)
    dhat_prime = (
        -c/sqrt(3.0),
        -s*c*(c+2.0)/(sqrt(3.0)*(1.0+c)**2),
        -s*c/(sqrt(3.0)*q*(1.0+c)**2),
    )
    kappa = sqrt(3.0)/(2.0*q)
    kappa_prime = sqrt(3.0)*s/(2.0*q**3)
    omega_per_rate = tuple(kappa*x for x in dhat)
    omega = tuple(theta_rate*x for x in omega_per_rate)
    alpha = tuple(
        (kappa_prime*dhat[i]+kappa*dhat_prime[i])*theta_rate**2
        + omega_per_rate[i]*theta_acc for i in range(3)
    )
    r_a = (radius*s,-radius*(0.5+c),0.0)
    r_b = (0.0,radius*(0.5-c/(1.0+c)),-radius*q/(1.0+c))
    r_a_prime = (radius*c,radius*s,0.0)
    v_com = tuple(-x for x in cross(omega,r_a))
    a_com = tuple(
        -cross(alpha,r_a)[i]
        -cross(omega,tuple(theta_rate*x for x in r_a_prime))[i]
        +cross(omega,v_com)[i]
        for i in range(3)
    )
    normal = tuple(x/(2.0*cos(theta/2.0)) for x in (-s,c,q))
    contact_force = tuple(mass*(a_com[i]+gravity*normal[i]) for i in range(3))
    angular_momentum = mat_vec(inertia,omega)
    contact_torque = tuple(
        mat_vec(inertia,alpha)[i]+cross(omega,angular_momentum)[i]
        for i in range(3)
    )
    b = tuple(
        cross(r_b,contact_force)[i]-contact_torque[i] for i in range(3)
    )
    compatibility = dot(d,b)
    f_a_0 = tuple(-x/dot(d,d) for x in cross(d,b))
    f_b_0 = tuple(contact_force[i]-f_a_0[i] for i in range(3))
    normal_a, normal_b = dot(f_a_0,normal), dot(f_b_0,normal)
    if normal_a <= 0.0 or normal_b <= 0.0:
        return OloidContactReaction(
            f_a_0,f_b_0,normal_a,normal_b,
            tuple(f_a_0[i]-normal_a*normal[i] for i in range(3)),
            tuple(f_b_0[i]-normal_b*normal[i] for i in range(3)),
            float("inf"),compatibility,0.0,contact_force,contact_torque,
        )
    tangent_a = tuple(f_a_0[i]-normal_a*normal[i] for i in range(3))
    tangent_b = tuple(f_b_0[i]-normal_b*normal[i] for i in range(3))
    parallel_b = dot(tangent_b,dhat)
    lo, hi = min(0.0,parallel_b), max(0.0,parallel_b)
    def demand(lam: float) -> float:
        fa = tuple(tangent_a[i]+lam*dhat[i] for i in range(3))
        fb = tuple(tangent_b[i]-lam*dhat[i] for i in range(3))
        return max(sqrt(dot(fa,fa))/normal_a,sqrt(dot(fb,fb))/normal_b)
    for _ in range(96):
        left = (2.0*lo+hi)/3.0
        right = (lo+2.0*hi)/3.0
        if demand(left) <= demand(right):
            hi = right
        else:
            lo = left
    lam = 0.5*(lo+hi)
    force_a = tuple(f_a_0[i]+lam*dhat[i] for i in range(3))
    force_b = tuple(f_b_0[i]-lam*dhat[i] for i in range(3))
    friction_a = tuple(force_a[i]-normal_a*normal[i] for i in range(3))
    friction_b = tuple(force_b[i]-normal_b*normal[i] for i in range(3))
    mu = max(sqrt(dot(friction_a,friction_a))/normal_a,
             sqrt(dot(friction_b,friction_b))/normal_b)
    return OloidContactReaction(
        force_a,force_b,normal_a,normal_b,friction_a,friction_b,
        mu,compatibility,lam,contact_force,contact_torque,
    )



Quat = tuple[float, float, float, float]


def _quat_normalize(q: Iterable[float]) -> Quat:
    from math import sqrt
    values = tuple(float(x) for x in q)
    if len(values) != 4 or not all(isfinite(x) for x in values):
        raise ValueError("a finite quaternion is required")
    norm = sqrt(sum(x*x for x in values))
    if norm <= 1e-15:
        raise ValueError("quaternion norm must be nonzero")
    return tuple(x/norm for x in values)  # type: ignore[return-value]


def _quat_multiply(a: Quat, b: Quat) -> Quat:
    aw,ax,ay,az=a
    bw,bx,by,bz=b
    return (
        aw*bw-ax*bx-ay*by-az*bz,
        aw*bx+ax*bw+ay*bz-az*by,
        aw*by-ax*bz+ay*bw+az*bx,
        aw*bz+ax*by-ay*bx+az*bw,
    )


def _quat_rotate(q: Quat, vector: Vec3) -> Vec3:
    q = _quat_normalize(q)
    pure = (0.0,vector[0],vector[1],vector[2])
    conjugate = (q[0],-q[1],-q[2],-q[3])
    rotated = _quat_multiply(_quat_multiply(q,pure),conjugate)
    return (rotated[1],rotated[2],rotated[3])


def _oloid_support_normal(theta: float) -> Vec3:
    from math import cos, sin, sqrt
    q = sqrt(1.0+2.0*cos(theta))
    return tuple(x/(2.0*cos(theta/2.0)) for x in (-sin(theta),cos(theta),q))  # type: ignore[return-value]


def _oloid_initial_orientation(theta: float) -> Quat:
    """Minimal rotation mapping the body support normal to world +z."""
    from math import sqrt
    n = _oloid_support_normal(theta)
    denominator = sqrt(2.0*(1.0+n[2]))
    return _quat_normalize((1.0+n[2],n[1],-n[0],0.0))


@dataclass(frozen=True)
class OloidPoseTrajectory:
    """Three-dimensional pose reconstructed from the reduced rolling branch."""
    time: tuple[float, ...]
    theta: tuple[float, ...]
    theta_rate: tuple[float, ...]
    position_world: tuple[Vec3, ...]
    orientation_body_to_world: tuple[Quat, ...]
    com_velocity_world: tuple[Vec3, ...]
    angular_velocity_body: tuple[Vec3, ...]
    energy: tuple[float, ...]
    normal_reactions: tuple[tuple[float,float], ...]
    minimum_friction_coefficient: tuple[float, ...]


def integrate_oloid_pose(
    theta0: float, theta_rate0: float, total_mass: float, radius: float,
    duration: float, steps: int, gravity: float = 9.81,
    mass_model: str = "solid",
) -> OloidPoseTrajectory:
    """Integrate the full 3D pose along the ideal one-coordinate two-contact branch.

    The scalar dynamics use the selected mass model. Quaternion and COM
    translation are reconstructed from the exact reduced body twist. The
    integrator does not model contact-mode changes, impacts, rolling resistance
    or a finite contact patch; reaction/friction diagnostics are recorded at
    every sample.
    """
    from math import cos, isfinite, sin, sqrt
    theta, mass, radius = _validate_oloid_reduced_state(theta0,total_mass,radius)
    rate, duration, gravity = float(theta_rate0), float(duration), float(gravity)
    if not isfinite(rate) or not isfinite(duration) or duration <= 0.0:
        raise ValueError("initial rate and duration must be finite; duration must be positive")
    if not isfinite(gravity) or gravity < 0.0:
        raise ValueError("gravity must be finite and nonnegative")
    if isinstance(steps,bool) or not isinstance(steps,int) or steps<=0:
        raise ValueError("steps must be a positive integer")
    if mass_model not in ("solid","thin_lamina"):
        raise ValueError("mass_model must be 'solid' or 'thin_lamina'")

    def scalar_acc(q: float, q_rate: float) -> float:
        if mass_model=="solid":
            return oloid_solid_reduced_acceleration(q,q_rate,mass,radius,gravity)
        return oloid_reduced_acceleration(q,q_rate,mass,radius,gravity)

    def kinetic_coefficient(q: float) -> float:
        if mass_model=="solid":
            return oloid_solid_reduced_mass_coefficient(q,mass,radius)
        return oloid_reduced_mass_coefficient(q,mass,radius)

    initial_q = _oloid_initial_orientation(theta)
    initial_h = radius*(2.0+cos(theta))/(4.0*cos(theta/2.0))
    # State layout: theta, theta_rate, quaternion(wxyz), COM position(xyz).
    state = (theta,rate,*initial_q,0.0,0.0,initial_h)
    dt=duration/steps
    times=[]; angles=[]; rates=[]; positions=[]; orientations=[]
    velocities=[]; angular_velocities=[]; energies=[]; normals=[]; mus=[]

    def derivative(y: tuple[float,...]) -> tuple[float,...]:
        qtheta,qrate=y[0],y[1]
        quat=_quat_normalize(y[2:6])
        c,s=cos(qtheta),sin(qtheta)
        root=sqrt(1.0+2.0*c)
        d=(-s,(1.0+c+c*c)/(1.0+c),-root/(1.0+c))
        dnorm=sqrt(dot(d,d))
        dhat=tuple(x/dnorm for x in d)
        omega=tuple(sqrt(3.0)/(2.0*root)*qrate*x for x in dhat)
        r_a=(radius*s,-radius*(0.5+c),0.0)
        v_body=tuple(-x for x in cross(omega,r_a))
        qdot=tuple(0.5*x for x in _quat_multiply(quat,(0.0,*omega)))
        v_world=_quat_rotate(quat,v_body)
        return (qrate,scalar_acc(qtheta,qrate),*qdot,*v_world)

    def advance(y: tuple[float,...], k: tuple[float,...], factor: float) -> tuple[float,...]:
        return tuple(y[i]+factor*k[i] for i in range(len(y)))

    def record(t: float, y: tuple[float,...]) -> None:
        qtheta,qrate=y[0],y[1]
        quat=_quat_normalize(y[2:6])
        c,s=cos(qtheta),sin(qtheta)
        root=sqrt(1.0+2.0*c)
        d=(-s,(1.0+c+c*c)/(1.0+c),-root/(1.0+c))
        dhat=tuple(x/sqrt(dot(d,d)) for x in d)
        omega=tuple(sqrt(3.0)/(2.0*root)*qrate*x for x in dhat)
        r_a=(radius*s,-radius*(0.5+c),0.0)
        v_body=tuple(-x for x in cross(omega,r_a))
        v_world=_quat_rotate(quat,v_body)
        reaction=oloid_two_contact_reactions(
            qtheta,qrate,mass,radius,gravity,mass_model
        )
        energy=0.5*kinetic_coefficient(qtheta)*qrate*qrate
        energy+=oloid_reduced_potential_energy(qtheta,mass,radius,gravity)
        times.append(t); angles.append(qtheta); rates.append(qrate)
        positions.append(tuple(y[6:9]))
        orientations.append(quat); velocities.append(v_world)
        angular_velocities.append(omega); energies.append(energy)
        normals.append((reaction.normal_a,reaction.normal_b))
        mus.append(reaction.minimum_friction_coefficient)

    record(0.0,state)
    for index in range(steps):
        k1=derivative(state)
        k2=derivative(advance(state,k1,dt/2.0))
        k3=derivative(advance(state,k2,dt/2.0))
        k4=derivative(advance(state,k3,dt))
        state=tuple(state[i]+dt*(k1[i]+2*k2[i]+2*k3[i]+k4[i])/6.0
                    for i in range(len(state)))
        state=(*state[:2],*_quat_normalize(state[2:6]),*state[6:9])
        _validate_oloid_reduced_state(state[0],mass,radius)
        record((index+1)*dt,state)
    return OloidPoseTrajectory(
        tuple(times),tuple(angles),tuple(rates),tuple(positions),
        tuple(orientations),tuple(velocities),tuple(angular_velocities),
        tuple(energies),tuple(normals),tuple(mus),
    )



def oloid_endpoint_regularized_metric(
    chi: float, total_mass: float, radius: float, mass_model: str = "solid",
) -> float:
    """Finite metric factor ds/dchi for the endpoint-regularized chart.

    The chart is sin(theta/2)=(sqrt(3)/2) sin(chi), now continued for
    every real chi. The physical reduced parameter theta reverses direction
    at chi=(2k+1)pi/2 while the signed support-normal component changes sign.
    The positive metric is ds/dchi=sqrt(A(theta))*abs(dtheta/dchi), with
    its analytic finite endpoint value used where dtheta/dchi=0.
    """
    from math import asin, cos, isfinite, sin, sqrt
    mass, radius = float(total_mass), float(radius)
    chi = float(chi)
    if not isfinite(mass) or not isfinite(radius) or not isfinite(chi):
        raise ValueError("chi, mass and radius must be finite")
    if mass <= 0.0 or radius <= 0.0:
        raise ValueError("mass and radius must be positive")
    # chi is an extended chart coordinate; all real values are admissible.
    if mass_model not in ("solid","thin_lamina"):
        raise ValueError("mass_model must be 'solid' or 'thin_lamina'")
    a = sqrt(3.0)/2.0
    sine, cosine = sin(chi), cos(chi)
    theta = 2.0*asin(a*sine)
    if abs(cosine) <= 1e-12:
        if mass_model=="solid":
            inertia=oloid_homogeneous_solid_inertia_tensor(mass,radius)
        else:
            inertia=oloid_two_lamina_inertia_tensor(mass,radius)
        jp=inertia[0][0]/(mass*radius*radius)
        jpar=inertia[1][1]/(mass*radius*radius)
        return sqrt(mass)*radius*sqrt(3.0*(4.0*jp+12.0*jpar+9.0))/4.0
    theta_prime = 2.0*a*cosine/sqrt(1.0-a*a*sine*sine)
    if mass_model=="solid":
        coefficient=oloid_solid_reduced_mass_coefficient(theta,mass,radius)
    else:
        coefficient=oloid_reduced_mass_coefficient(theta,mass,radius)
    return sqrt(coefficient)*abs(theta_prime)


def oloid_endpoint_regularized_rhs(
    chi: float, arc_speed: float, total_mass: float, radius: float,
    gravity: float = 9.81, mass_model: str = "solid",
) -> tuple[float,float]:
    """Return (chi_dot, arc_speed_dot) in the finite endpoint chart.

    arc_speed is ds/dt for ds/dtheta=sqrt(A(theta)). This first-order form
    avoids differentiating the singular generalized inertia. It is regular
    at every chi, including across the signed support-normal continuation.
    This is a reduced-Lagrangian continuation on the same two-contact branch,
    not a point-contact mode switch or a unilateral impact law.
    """
    from math import asin, cos, isfinite, sin, sqrt
    chi, arc_speed = float(chi), float(arc_speed)
    mass, radius, gravity = float(total_mass), float(radius), float(gravity)
    if not all(isfinite(x) for x in (chi,arc_speed,mass,radius,gravity)):
        raise ValueError("all regularized state and physical parameters must be finite")
    if mass<=0.0 or radius<=0.0 or gravity<0.0:
        raise ValueError("mass and radius must be positive and gravity nonnegative")
    # The signed chart is defined for every real chi.
    a=sqrt(3.0)/2.0
    theta=2.0*asin(a*sin(chi))
    theta_prime=2.0*a*cos(chi)/sqrt(1.0-a*a*sin(chi)**2)
    metric=oloid_endpoint_regularized_metric(chi,mass,radius,mass_model)
    potential_prime=-mass*gravity*radius*cos(theta)*sin(theta/2.0)/(4.0*(1.0+cos(theta)))
    return arc_speed/metric, -potential_prime*theta_prime/metric


@dataclass(frozen=True)
class OloidExtendedContactFrame:
    """Signed contact geometry on the extended two-segment support branch."""
    chi: float
    theta: float
    theta_chi: float
    body_contact_a: Vec3
    body_contact_b: Vec3
    body_support_normal: Vec3
    body_contact_axis: Vec3


def oloid_extended_contact_frame(chi: float, radius: float = 1.0) -> OloidExtendedContactFrame:
    """Evaluate the signed support/contact frame for any real chart coordinate.

    The chart is sin(theta/2)=(sqrt(3)/2)sin(chi). Its signed third support
    component is sqrt(3)cos(chi), not the nonnegative square root used on the
    original open theta branch. This makes the two-contact geometry continuous
    through chi=(2k+1)pi/2. It is a kinematic branch continuation, not by itself
    a proof of unilateral force feasibility or an impact/contact-mode law.
    """
    from math import asin, cos, isfinite, sin, sqrt
    chi, radius = float(chi), float(radius)
    if not isfinite(chi) or not isfinite(radius) or radius <= 0.0:
        raise ValueError("chi must be finite and radius must be finite and positive")
    a = sqrt(3.0)/2.0
    denominator = sqrt(1.0-a*a*sin(chi)**2)
    theta = 2.0*asin(a*sin(chi))
    theta_chi = 2.0*a*cos(chi)/denominator
    c, s = cos(theta), sin(theta)
    signed_root = sqrt(3.0)*cos(chi)
    contact_a = (radius*s, -radius*(0.5+c), 0.0)
    contact_b = (
        0.0,
        radius*(0.5-c/(1.0+c)),
        -radius*signed_root/(1.0+c),
    )
    normal = (
        -s/(2.0*denominator),
        c/(2.0*denominator),
        signed_root/(2.0*denominator),
    )
    delta = tuple(contact_b[i]-contact_a[i] for i in range(3))
    delta_norm = sqrt(dot(delta,delta))
    if abs(delta_norm-sqrt(3.0)*radius) > 2e-10*max(1.0,radius):
        raise ArithmeticError("extended contact segment lost its invariant length")
    axis = tuple(value/delta_norm for value in delta)
    return OloidExtendedContactFrame(
        chi,theta,theta_chi,contact_a,contact_b,normal,axis
    )


def oloid_extended_angular_velocity_body(
    chi: float, chi_rate: float,
) -> Vec3:
    """Body angular velocity induced by the signed contact-axis chart.

    This is the finite chi-coordinate form of
    omega = sqrt(3)*theta_dot/(2*sqrt(1+2cos(theta))) * d_hat.
    The apparent endpoint singularity cancels analytically.
    """
    from math import cos, isfinite, sin, sqrt
    chi, chi_rate = float(chi), float(chi_rate)
    if not isfinite(chi) or not isfinite(chi_rate):
        raise ValueError("chi and chi_rate must be finite")
    frame = oloid_extended_contact_frame(chi)
    denominator = sqrt(1.0-0.75*sin(chi)**2)
    magnitude = sqrt(3.0)*chi_rate/(2.0*denominator)
    return tuple(magnitude*x for x in frame.body_contact_axis)


@dataclass(frozen=True)
class OloidExtendedReducedTrajectory:
    """RK4 samples across signed-chart endpoints on the reduced branch."""
    time: tuple[float, ...]
    chi: tuple[float, ...]
    theta: tuple[float, ...]
    arc_speed: tuple[float, ...]
    theta_rate: tuple[float, ...]
    energy: tuple[float, ...]


def integrate_oloid_extended_reduced(
    chi0: float, arc_speed0: float, total_mass: float, radius: float,
    duration: float, steps: int, gravity: float = 9.81,
    mass_model: str = "solid",
) -> OloidExtendedReducedTrajectory:
    """Integrate the regularized one-coordinate Lagrangian through chart edges.

    The extended coordinate chi is unrestricted. The physical theta coordinate
    reaches +/-2pi/3 and reverses while the signed contact geometry continues
    onto the other sheet. Energy is evaluated as 1/2*u^2+V(theta), where
    u=ds/dt. No contact impacts or changes to a point-contact mode are modeled.
    """
    from math import asin, cos, isfinite, sin, sqrt
    chi, speed = float(chi0), float(arc_speed0)
    mass, radius = float(total_mass), float(radius)
    duration, gravity = float(duration), float(gravity)
    if not all(isfinite(x) for x in (chi,speed,mass,radius,duration,gravity)):
        raise ValueError("all initial states and physical parameters must be finite")
    if mass <= 0.0 or radius <= 0.0 or duration <= 0.0 or gravity < 0.0:
        raise ValueError("mass, radius and duration must be positive; gravity nonnegative")
    if isinstance(steps,bool) or not isinstance(steps,int) or steps <= 0:
        raise ValueError("steps must be a positive integer")
    if mass_model not in ("solid","thin_lamina"):
        raise ValueError("mass_model must be 'solid' or 'thin_lamina'")
    dt = duration/steps
    times=[0.0]; chis=[chi]; speeds=[speed]; thetas=[]; theta_rates=[]; energies=[]
    def state_values(q: float, u: float) -> tuple[float,float,float]:
        a=sqrt(3.0)/2.0
        theta=2.0*asin(a*sin(q))
        theta_chi=2.0*a*cos(q)/sqrt(1.0-a*a*sin(q)**2)
        metric=oloid_endpoint_regularized_metric(q,mass,radius,mass_model)
        return theta,theta_chi*u/metric,metric
    def potential(theta: float) -> float:
        return mass*gravity*radius*(2.0+cos(theta))/(4.0*cos(theta/2.0))
    def energy(q: float,u: float) -> float:
        theta,_,_=state_values(q,u)
        return 0.5*u*u+potential(theta)
    def rhs(q: float,u: float) -> tuple[float,float]:
        return oloid_endpoint_regularized_rhs(q,u,mass,radius,gravity,mass_model)
    theta,rate,_=state_values(chi,speed)
    thetas.append(theta); theta_rates.append(rate); energies.append(energy(chi,speed))
    for index in range(steps):
        k1q,k1u=rhs(chi,speed)
        k2q,k2u=rhs(chi+dt*k1q/2,speed+dt*k1u/2)
        k3q,k3u=rhs(chi+dt*k2q/2,speed+dt*k2u/2)
        k4q,k4u=rhs(chi+dt*k3q,speed+dt*k3u)
        chi += dt*(k1q+2*k2q+2*k3q+k4q)/6
        speed += dt*(k1u+2*k2u+2*k3u+k4u)/6
        theta,rate,_=state_values(chi,speed)
        times.append((index+1)*dt); chis.append(chi); speeds.append(speed)
        thetas.append(theta); theta_rates.append(rate); energies.append(energy(chi,speed))
    return OloidExtendedReducedTrajectory(
        tuple(times),tuple(chis),tuple(thetas),tuple(speeds),
        tuple(theta_rates),tuple(energies)
    )


@dataclass(frozen=True)
class OloidExtendedPoseTrajectory:
    """3D pose and contact residuals across the signed two-contact chart."""
    time: tuple[float, ...]
    chi: tuple[float, ...]
    theta: tuple[float, ...]
    arc_speed: tuple[float, ...]
    theta_rate: tuple[float, ...]
    position_world: tuple[Vec3, ...]
    orientation_body_to_world: tuple[Quat, ...]
    com_velocity_world: tuple[Vec3, ...]
    angular_velocity_body: tuple[Vec3, ...]
    contact_gaps: tuple[tuple[float,float], ...]
    contact_velocity_residuals: tuple[tuple[Vec3,Vec3], ...]
    normal_reactions: tuple[tuple[float,float], ...]
    minimum_friction_coefficient: tuple[float, ...]
    energy: tuple[float, ...]


def integrate_oloid_extended_pose(
    chi0: float, arc_speed0: float, total_mass: float, radius: float,
    duration: float, steps: int, gravity: float = 9.81,
    mass_model: str = "solid",
) -> OloidExtendedPoseTrajectory:
    """Reconstruct 3D pose through signed two-contact chart endpoints.

    This integrates the extended one-coordinate Lagrangian and reconstructs
    the rigid pose from its exact body twist. Both contact points are checked
    for zero height and zero material velocity at every recorded sample.
    The model assumes the same ideal two-point sticking branch on both signed
    sheets. It does not solve complementarity, impacts, frictional mode
    changes, or transitions to point contact.
    """
    from math import asin, cos, isfinite, sin, sqrt
    chi, speed = float(chi0), float(arc_speed0)
    mass, radius = float(total_mass), float(radius)
    duration, gravity = float(duration), float(gravity)
    if not all(isfinite(x) for x in (chi,speed,mass,radius,duration,gravity)):
        raise ValueError("all initial states and physical parameters must be finite")
    if mass <= 0.0 or radius <= 0.0 or duration <= 0.0 or gravity < 0.0:
        raise ValueError("mass, radius and duration must be positive; gravity nonnegative")
    if isinstance(steps,bool) or not isinstance(steps,int) or steps <= 0:
        raise ValueError("steps must be a positive integer")
    if mass_model not in ("solid","thin_lamina"):
        raise ValueError("mass_model must be 'solid' or 'thin_lamina'")

    frame0=oloid_extended_contact_frame(chi,radius)
    n=frame0.body_support_normal
    orientation0=_quat_normalize((1.0+n[2],n[1],-n[0],0.0))
    initial_height=radius*(2.0+cos(frame0.theta))/(4.0*cos(frame0.theta/2.0))
    # State: chi, ds/dt, body-to-world quaternion (wxyz), COM position.
    state=(chi,speed,*orientation0,0.0,0.0,initial_height)
    dt=duration/steps
    times=[]; chis=[]; thetas=[]; speeds=[]; theta_rates=[]
    positions=[]; orientations=[]; velocities=[]; angular_velocities=[]
    gaps=[]; residuals=[]; normal_reactions=[]; friction_demand=[]; energies=[]

    def kinematics(y: tuple[float,...]):
        qchi,u=y[0],y[1]
        metric=oloid_endpoint_regularized_metric(qchi,mass,radius,mass_model)
        chi_rate=u/metric
        frame=oloid_extended_contact_frame(qchi,radius)
        theta_rate=frame.theta_chi*chi_rate
        omega=oloid_extended_angular_velocity_body(qchi,chi_rate)
        v_body=tuple(-x for x in cross(omega,frame.body_contact_a))
        return frame,chi_rate,theta_rate,omega,v_body

    def derivative(y: tuple[float,...]) -> tuple[float,...]:
        frame,chi_rate,_,omega,v_body=kinematics(y)
        quat=_quat_normalize(y[2:6])
        qdot=tuple(0.5*x for x in _quat_multiply(quat,(0.0,*omega)))
        v_world=_quat_rotate(quat,v_body)
        _,speed_rate=oloid_endpoint_regularized_rhs(
            y[0],y[1],mass,radius,gravity,mass_model
        )
        return (chi_rate,speed_rate,*qdot,*v_world)

    def advance(y: tuple[float,...],k: tuple[float,...],factor: float):
        return tuple(y[i]+factor*k[i] for i in range(len(y)))

    def record(t: float,y: tuple[float,...]) -> None:
        frame,_,theta_rate,omega,v_body=kinematics(y)
        quat=_quat_normalize(y[2:6])
        position=tuple(y[6:9])
        v_world=_quat_rotate(quat,v_body)
        world_a=_quat_rotate(quat,frame.body_contact_a)
        world_b=_quat_rotate(quat,frame.body_contact_b)
        gap_a=position[2]+world_a[2]
        gap_b=position[2]+world_b[2]
        spin_a=_quat_rotate(quat,cross(omega,frame.body_contact_a))
        spin_b=_quat_rotate(quat,cross(omega,frame.body_contact_b))
        residual_a=tuple(v_world[i]+spin_a[i] for i in range(3))
        residual_b=tuple(v_world[i]+spin_b[i] for i in range(3))
        theta=frame.theta
        potential=mass*gravity*radius*(2.0+cos(theta))/(4.0*cos(theta/2.0))
        energy=0.5*y[1]*y[1]+potential
        times.append(t); chis.append(y[0]); thetas.append(theta)
        speeds.append(y[1]); theta_rates.append(theta_rate)
        positions.append(position); orientations.append(quat)
        velocities.append(v_world); angular_velocities.append(omega)
        gaps.append((gap_a,gap_b))
        residuals.append((residual_a,residual_b))
        reaction=oloid_extended_two_contact_reactions(
            y[0],y[1],mass,radius,gravity,mass_model
        )
        normal_reactions.append((reaction.normal_a,reaction.normal_b))
        friction_demand.append(reaction.minimum_friction_coefficient)
        energies.append(energy)

    record(0.0,state)
    for index in range(steps):
        k1=derivative(state)
        k2=derivative(advance(state,k1,dt/2.0))
        k3=derivative(advance(state,k2,dt/2.0))
        k4=derivative(advance(state,k3,dt))
        state=tuple(state[i]+dt*(k1[i]+2*k2[i]+2*k3[i]+k4[i])/6.0
                    for i in range(len(state)))
        state=(*state[:2],*_quat_normalize(state[2:6]),*state[6:9])
        record((index+1)*dt,state)

    return OloidExtendedPoseTrajectory(
        tuple(times),tuple(chis),tuple(thetas),tuple(speeds),tuple(theta_rates),
        tuple(positions),tuple(orientations),tuple(velocities),
        tuple(angular_velocities),tuple(gaps),tuple(residuals),
        tuple(normal_reactions),tuple(friction_demand),tuple(energies)
    )


def _oloid_extended_metric_polynomial(c: float, mass_model: str) -> tuple[float,float]:
    """Return P(c), P'(c) in g=M R sqrt(-P)/(8 D^(3/2))."""
    if mass_model == "thin_lamina":
        return (
            2.5*c**4+c**3-11.0*c**2-24.0*c-12.0,
            10.0*c**3+3.0*c**2-22.0*c-24.0,
        )
    if mass_model != "solid":
        raise ValueError("mass_model must be 'solid' or 'thin_lamina'")
    inertia=oloid_homogeneous_solid_inertia_tensor(1.0,1.0)
    jp=inertia[0][0]
    jpar=inertia[1][1]
    p=(
        (4*jp-4*jpar+1)*c**4
        +(8*jp-8*jpar-2)*c**3
        -(12*jpar+8)*c**2
        -(16*jp+8*jpar+12)*c
        -8*jp-4*jpar-6
    )
    dp=(
        4*(4*jp-4*jpar+1)*c**3
        +3*(8*jp-8*jpar-2)*c**2
        -2*(12*jpar+8)*c
        -(16*jp+8*jpar+12)
    )
    return p,dp


def oloid_endpoint_regularized_metric_derivative(
    chi: float, total_mass: float, radius: float, mass_model: str = "solid",
) -> float:
    """Analytic derivative of the positive signed-chart metric g(chi)."""
    from math import asin, cos, isfinite, sin, sqrt
    chi,mass,radius=float(chi),float(total_mass),float(radius)
    if not all(isfinite(x) for x in (chi,mass,radius)) or mass<=0.0 or radius<=0.0:
        raise ValueError("chi must be finite; mass and radius must be finite and positive")
    a=sqrt(3.0)/2.0
    s,cchi=sin(chi),cos(chi)
    D=1.0-a*a*s*s
    theta=2.0*asin(a*s)
    c=cos(theta)
    p,dp=_oloid_extended_metric_polynomial(c,mass_model)
    if p>=0.0:
        raise ArithmeticError("reduced metric polynomial must be negative on the support branch")
    metric=sqrt(mass)*radius*sqrt(-p)/(8.0*D**1.5)
    cprime=-3.0*s*cchi
    return metric*cprime*(0.5*dp/p-0.75/D)


def oloid_extended_two_contact_reactions(
    chi: float, arc_speed: float, total_mass: float, radius: float,
    gravity: float = 9.81, mass_model: str = "solid",
) -> OloidContactReaction:
    """Compute instantaneous two-point reactions on the signed extended branch.

    Unlike oloid_two_contact_reactions, this formulation uses chi and its
    regular metric directly, so the angular velocity and acceleration remain
    finite at the former theta endpoints. It is still an instantaneous
    two-point Coulomb feasibility diagnostic, not a complementarity/impact
    integrator. A finite result does not prove global contact persistence.
    """
    from math import cos, isfinite, sin, sqrt
    chi,u,mass,radius,gravity=(
        float(chi),float(arc_speed),float(total_mass),float(radius),float(gravity)
    )
    if not all(isfinite(x) for x in (chi,u,mass,radius,gravity)):
        raise ValueError("all state and physical parameters must be finite")
    if mass<=0.0 or radius<=0.0 or gravity<0.0:
        raise ValueError("mass and radius must be positive; gravity nonnegative")
    if mass_model not in ("solid","thin_lamina"):
        raise ValueError("mass_model must be 'solid' or 'thin_lamina'")

    frame=oloid_extended_contact_frame(chi,radius)
    metric=oloid_endpoint_regularized_metric(chi,mass,radius,mass_model)
    metric_prime=oloid_endpoint_regularized_metric_derivative(
        chi,mass,radius,mass_model
    )
    chi_rate=u/metric
    _,u_rate=oloid_endpoint_regularized_rhs(
        chi,u,mass,radius,gravity,mass_model
    )
    chi_acc=u_rate/metric-(u*u*metric_prime)/(metric**3)

    a=sqrt(3.0)/2.0
    sine,cosine=sin(chi),cos(chi)
    D=1.0-a*a*sine*sine
    theta=frame.theta
    theta_chi=frame.theta_chi
    c,s=cos(theta),sin(theta)
    theta_chichi=(
        -2.0*a*sine/sqrt(D)
        +2.0*a**3*sine*cosine*cosine/(D**1.5)
    )

    # Differentiate the unit contact axis analytically with respect to chi.
    dhat=frame.body_contact_axis
    c_chi=-s*theta_chi
    dhat_chi=(
        -c*theta_chi/sqrt(3.0),
        c*(c+2.0)*c_chi/(sqrt(3.0)*(1.0+c)**2),
        sine/(1.0+c)+cosine*c_chi/(1.0+c)**2,
    )
    K=sqrt(3.0)/(2.0*sqrt(D))
    D_chi=-1.5*sine*cosine
    K_chi=-0.5*K*D_chi/D
    omega=tuple(K*chi_rate*x for x in dhat)
    alpha=tuple(
        (K_chi*chi_rate*chi_rate+K*chi_acc)*dhat[i]
        +K*chi_rate*chi_rate*dhat_chi[i]
        for i in range(3)
    )

    r_a=frame.body_contact_a
    r_b=frame.body_contact_b
    r_a_chi=(
        radius*c*theta_chi,
        radius*s*theta_chi,
        0.0,
    )
    v_com=tuple(-x for x in cross(omega,r_a))
    a_com=tuple(
        -cross(alpha,r_a)[i]
        -cross(omega,tuple(chi_rate*x for x in r_a_chi))[i]
        +cross(omega,v_com)[i]
        for i in range(3)
    )

    if mass_model=="solid":
        inertia=oloid_homogeneous_solid_inertia_tensor(mass,radius)
    else:
        inertia=oloid_two_lamina_inertia_tensor(mass,radius)
    contact_force=tuple(mass*(a_com[i]+gravity*frame.body_support_normal[i])
                        for i in range(3))
    angular_momentum=mat_vec(inertia,omega)
    contact_torque=tuple(
        mat_vec(inertia,alpha)[i]+cross(omega,angular_momentum)[i]
        for i in range(3)
    )

    d=tuple(r_b[i]-r_a[i] for i in range(3))
    b=tuple(cross(r_b,contact_force)[i]-contact_torque[i] for i in range(3))
    compatibility=dot(d,b)
    compatibility_scale=max(1.0,sqrt(dot(d,d))*sqrt(dot(b,b)))
    if abs(compatibility)>2e-7*compatibility_scale:
        raise ArithmeticError(
            "extended reduced state is incompatible with two point-contact wrenches"
        )
    d2=dot(d,d)
    f_a0=tuple(-x/d2 for x in cross(d,b))
    f_b0=tuple(contact_force[i]-f_a0[i] for i in range(3))
    normal=frame.body_support_normal
    normal_a,normal_b=dot(f_a0,normal),dot(f_b0,normal)
    if normal_a<=0.0 or normal_b<=0.0:
        return OloidContactReaction(
            f_a0,f_b0,normal_a,normal_b,
            tuple(f_a0[i]-normal_a*normal[i] for i in range(3)),
            tuple(f_b0[i]-normal_b*normal[i] for i in range(3)),
            float("inf"),compatibility,0.0,contact_force,contact_torque,
        )
    tangent_a=tuple(f_a0[i]-normal_a*normal[i] for i in range(3))
    tangent_b=tuple(f_b0[i]-normal_b*normal[i] for i in range(3))
    axis=frame.body_contact_axis
    parallel_b=dot(tangent_b,axis)
    lo,hi=min(0.0,parallel_b),max(0.0,parallel_b)
    def demand(lam: float) -> float:
        fa=tuple(tangent_a[i]+lam*axis[i] for i in range(3))
        fb=tuple(tangent_b[i]-lam*axis[i] for i in range(3))
        return max(sqrt(dot(fa,fa))/normal_a,sqrt(dot(fb,fb))/normal_b)
    for _ in range(100):
        left=(2.0*lo+hi)/3.0
        right=(lo+2.0*hi)/3.0
        if demand(left)<=demand(right):
            hi=right
        else:
            lo=left
    lam=0.5*(lo+hi)
    force_a=tuple(f_a0[i]+lam*axis[i] for i in range(3))
    force_b=tuple(f_b0[i]-lam*axis[i] for i in range(3))
    friction_a=tuple(force_a[i]-normal_a*normal[i] for i in range(3))
    friction_b=tuple(force_b[i]-normal_b*normal[i] for i in range(3))
    mu=max(sqrt(dot(friction_a,friction_a))/normal_a,
           sqrt(dot(friction_b,friction_b))/normal_b)
    return OloidContactReaction(
        force_a,force_b,normal_a,normal_b,friction_a,friction_b,
        mu,compatibility,lam,contact_force,contact_torque,
    )


def oloid_extended_contact_axis_turning_density(chi: float) -> float:
    """Return n_b·(d_hat × d_hat_chi) for the signed two-contact chart.

    This is the ground-plane angular turning density of the world contact
    axis along any no-slip pose lift. It is independent of mass, gravity and
    time parametrization. Its integral over one full 2pi chi cycle is zero.
    """
    from math import isfinite, sin
    chi=float(chi)
    if not isfinite(chi):
        raise ValueError("chi must be finite")
    sine=sin(chi)
    return 2.0*(3.0*sine*sine-2.0)/(3.0*sine*sine-4.0)


@dataclass(frozen=True)
class OloidUnilateralSpeedInterval:
    """Arc-speed interval for nonnegative endpoint normal reactions."""
    minimum_speed: float
    maximum_speed: float
    feasible: bool
    normal_per_gravity: tuple[float,float]
    normal_per_speed_squared: tuple[float,float]


def oloid_extended_unilateral_speed_interval(
    chi: float, total_mass: float, radius: float, gravity: float = 9.81,
    mass_model: str = "solid",
) -> OloidUnilateralSpeedInterval:
    """Find |ds/dt| values giving nonnegative two-contact normal reactions.

    At fixed chi the reduced Newton-Euler equations make each endpoint normal
    load affine in gravity and in arc_speed**2:
        N_i = gravity * A_i(chi) + arc_speed**2 * B_i(chi).
    The coefficients are evaluated from unit-gravity/rest and zero-gravity/
    unit-speed states. The returned interval is exact for this reduced model.
    It is only a unilateral-normal feasibility test; Coulomb friction and
    time-dependent contact persistence are separate conditions.
    """
    from math import inf, isfinite, sqrt
    chi,mass,radius,gravity=(
        float(chi),float(total_mass),float(radius),float(gravity)
    )
    if not all(isfinite(x) for x in (chi,mass,radius,gravity)):
        raise ValueError("chi and physical parameters must be finite")
    if mass<=0.0 or radius<=0.0 or gravity<0.0:
        raise ValueError("mass and radius must be positive; gravity nonnegative")
    if mass_model not in ("solid","thin_lamina"):
        raise ValueError("mass_model must be 'solid' or 'thin_lamina'")
    gravity_state=oloid_extended_two_contact_reactions(
        chi,0.0,mass,radius,gravity=1.0,mass_model=mass_model
    )
    speed_state=oloid_extended_two_contact_reactions(
        chi,1.0,mass,radius,gravity=0.0,mass_model=mass_model
    )
    a=(gravity_state.normal_a,gravity_state.normal_b)
    b=(speed_state.normal_a,speed_state.normal_b)
    lower,upper=0.0,inf
    feasible=True
    for ag,bg in zip(a,b):
        base=gravity*ag
        if abs(bg)<=1e-12:
            if base < -1e-10:
                feasible=False
                break
        elif bg>0.0:
            if base < 0.0:
                lower=max(lower,-base/bg)
        else:
            if base < -1e-10:
                feasible=False
                break
            upper=min(upper,max(0.0,base/(-bg)))
    if lower>upper+1e-10:
        feasible=False
    if not feasible:
        return OloidUnilateralSpeedInterval(
            inf,0.0,False,a,b
        )
    return OloidUnilateralSpeedInterval(
        sqrt(max(0.0,lower)),sqrt(max(0.0,upper)) if upper<inf else inf,
        True,a,b
    )
