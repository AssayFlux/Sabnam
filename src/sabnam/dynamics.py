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
    """Invert a symmetric positive-definite 3x3 matrix."""
    if any(abs(a[i][j] - a[j][i]) > tol for i in range(3) for j in range(3)):
        raise ValueError("inertia tensor must be symmetric")
    a00, a01, a02 = a[0]
    a10, a11, a12 = a[1]
    a20, a21, a22 = a[2]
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
    return tuple(tuple(x/det for x in row) for row in (
        (c00, c10, c20), (c01, c11, c21), (c02, c12, c22)
    ))  # type: ignore[return-value]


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
