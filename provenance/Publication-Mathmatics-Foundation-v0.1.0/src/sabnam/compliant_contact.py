"""Regularized 3-D rigid-body contact with finite sampled contact sites.

This is a compliant penalty model, not a rigid unilateral Coulomb/impulse
solver. Quaternions are scalar-first; positions, velocities and plane data are
world-frame; angular velocity and inertia are body-frame.
"""
from __future__ import annotations

from dataclasses import dataclass
from math import isfinite, sqrt
from typing import Iterable, Sequence

from .dynamics import _inverse_spd, _matrix3
from .geometry import Vec3, _v3, cross, dot, mat_vec


Quat = tuple[float, float, float, float]
Mat3 = tuple[Vec3, Vec3, Vec3]
Plane = tuple[Vec3, float]


def _qnorm(q: Quat) -> float:
    return sqrt(sum(x*x for x in q))


def _qnormalize(q: Iterable[float]) -> Quat:
    a = tuple(float(x) for x in q)
    if len(a) != 4 or not all(isfinite(x) for x in a):
        raise ValueError("orientation must be a finite scalar-first quaternion")
    n = _qnorm(a)  # type: ignore[arg-type]
    if n <= 1e-14:
        raise ValueError("orientation quaternion must be nonzero")
    return tuple(x/n for x in a)  # type: ignore[return-value]


def _qmul(a: Quat, b: Quat) -> Quat:
    aw, ax, ay, az = a
    bw, bx, by, bz = b
    return (
        aw*bw-ax*bx-ay*by-az*bz,
        aw*bx+ax*bw+ay*bz-az*by,
        aw*by-ax*bz+ay*bw+az*bx,
        aw*bz+ax*by-ay*bx+az*bw,
    )


def _rotate(q: Quat, v: Vec3) -> Vec3:
    # Rotation matrix action, stable for normalized q.
    w, x, y, z = q
    return (
        (1-2*(y*y+z*z))*v[0] + 2*(x*y-z*w)*v[1] + 2*(x*z+y*w)*v[2],
        2*(x*y+z*w)*v[0] + (1-2*(x*x+z*z))*v[1] + 2*(y*z-x*w)*v[2],
        2*(x*z-y*w)*v[0] + 2*(y*z+x*w)*v[1] + (1-2*(x*x+y*y))*v[2],
    )


def _transpose_rotate(q: Quat, v: Vec3) -> Vec3:
    return _rotate((q[0], -q[1], -q[2], -q[3]), v)


def _add(a: Vec3, b: Vec3) -> Vec3:
    return (a[0]+b[0], a[1]+b[1], a[2]+b[2])


def _scale(a: Vec3, s: float) -> Vec3:
    return (s*a[0], s*a[1], s*a[2])


def _validate_planes(planes: Iterable[tuple[Iterable[float], float]]) -> tuple[Plane, ...]:
    result = []
    for normal, offset in planes:
        n = _v3(normal)
        length = sqrt(dot(n, n))
        d = float(offset)
        if length <= 1e-14 or not isfinite(d):
            raise ValueError("each plane needs a finite offset and nonzero normal")
        result.append((_scale(n, 1.0/length), d/length))
    if not result:
        raise ValueError("at least one support plane is required")
    return tuple(result)


@dataclass(frozen=True)
class ContactParameters:
    normal_stiffness: float
    normal_damping: float
    friction_coefficient: float
    slip_regularization_speed: float
    penetration_regularization_length: float

    def __post_init__(self) -> None:
        vals = (self.normal_stiffness, self.normal_damping,
                self.friction_coefficient, self.slip_regularization_speed,
                self.penetration_regularization_length)
        if not all(isfinite(float(x)) for x in vals):
            raise ValueError("contact parameters must be finite")
        if self.normal_stiffness <= 0 or self.normal_damping < 0:
            raise ValueError("stiffness must be positive and damping nonnegative")
        if (self.friction_coefficient < 0 or self.slip_regularization_speed <= 0
                or self.penetration_regularization_length <= 0):
            raise ValueError("friction and regularization scales must be nonnegative/positive")


@dataclass(frozen=True)
class RigidBodyState:
    position: Vec3
    orientation: Quat
    linear_velocity: Vec3
    angular_velocity_body: Vec3


@dataclass(frozen=True)
class ContactSample:
    plane_index: int
    body_point: Vec3
    gap: float
    normal_speed: float
    tangential_speed: float
    normal_force: float
    force_world: Vec3


@dataclass(frozen=True)
class SolverFrame:
    time: float
    state: RigidBodyState
    contacts: tuple[ContactSample, ...]
    kinetic_energy: float
    penalty_energy: float


@dataclass(frozen=True)
class Trajectory:
    frames: tuple[SolverFrame, ...]


def _contact_forces(
    state: RigidBodyState,
    body_points: tuple[Vec3, ...],
    planes: tuple[Plane, ...],
    params: ContactParameters,
) -> tuple[tuple[ContactSample, ...], Vec3, Vec3, float]:
    total_force = (0.0, 0.0, 0.0)
    total_torque_body = (0.0, 0.0, 0.0)
    samples: list[ContactSample] = []
    penalty_energy = 0.0
    q = state.orientation
    for plane_index, (normal, offset) in enumerate(planes):
        for b in body_points:
            rb = _rotate(q, b)
            point = _add(state.position, rb)
            gap = dot(normal, point) - offset
            velocity = _add(state.linear_velocity, _rotate(q, cross(state.angular_velocity_body, b)))
            vn = dot(normal, velocity)
            vt = _add(velocity, _scale(normal, -vn))
            vt_norm = sqrt(dot(vt, vt))
            penetration = max(-gap, 0.0)
            # Continuous, locally-Lipschitz Kelvin-Voigt normal law.
            activation = penetration / (penetration + params.penetration_regularization_length)
            fn = params.normal_stiffness*penetration
            fn += params.normal_damping*activation*max(-vn, 0.0)
            # Smooth Coulomb-like regularization: no set-valued static branch.
            ft = _scale(vt, -params.friction_coefficient*fn /
                        sqrt(vt_norm*vt_norm + params.slip_regularization_speed**2))
            force = _add(_scale(normal, fn), ft)
            total_force = _add(total_force, force)
            force_body = _transpose_rotate(q, force)
            total_torque_body = _add(total_torque_body, cross(b, force_body))
            penalty_energy += 0.5*params.normal_stiffness*penetration**2
            samples.append(ContactSample(
                plane_index, b, gap, vn, vt_norm, fn, force
            ))
    return tuple(samples), total_force, total_torque_body, penalty_energy


def _rhs(
    state: RigidBodyState,
    mass: float,
    inertia: Mat3,
    inverse_inertia: Mat3,
    body_points: tuple[Vec3, ...],
    planes: tuple[Plane, ...],
    params: ContactParameters,
    gravity: Vec3,
) -> tuple[Vec3, Quat, Vec3, Vec3]:
    _, contact_force, contact_torque, _ = _contact_forces(
        state, body_points, planes, params
    )
    force = _add(contact_force, _scale(gravity, mass))
    linear_acc = _scale(force, 1.0/mass)
    omega = state.angular_velocity_body
    angular_momentum = mat_vec(inertia, omega)
    gyro = cross(omega, angular_momentum)
    angular_rhs = _add(contact_torque, _scale(gyro, -1.0))
    angular_acc = mat_vec(inverse_inertia, angular_rhs)
    qdot_raw = _qmul(state.orientation, (0.0, *omega))
    qdot = _scale4(qdot_raw, 0.5)
    return state.linear_velocity, qdot, linear_acc, angular_acc


def _scale4(a: Quat, s: float) -> Quat:
    return (a[0]*s, a[1]*s, a[2]*s, a[3]*s)


def _state_add(
    y: RigidBodyState,
    k: tuple[Vec3, Quat, Vec3, Vec3],
    h: float,
) -> RigidBodyState:
    return RigidBodyState(
        _add(y.position, _scale(k[0], h)),
        _qnormalize(tuple(y.orientation[i] + h*k[1][i] for i in range(4))),
        _add(y.linear_velocity, _scale(k[2], h)),
        _add(y.angular_velocity_body, _scale(k[3], h)),
    )


def _combine(
    y: RigidBodyState,
    ks: Sequence[tuple[Vec3, Quat, Vec3, Vec3]],
    weights: Sequence[float],
    h: float,
) -> RigidBodyState:
    def sum3(index: int) -> Vec3:
        out = (0.0, 0.0, 0.0)
        for k, w in zip(ks, weights):
            out = _add(out, _scale(k[index], w))
        return _scale(out, h)
    qsum = (0.0, 0.0, 0.0, 0.0)
    for k, w in zip(ks, weights):
        qsum = tuple(qsum[i] + w*k[1][i] for i in range(4))  # type: ignore[assignment]
    return RigidBodyState(
        _add(y.position, sum3(0)),
        _qnormalize(tuple(y.orientation[i] + h*qsum[i] for i in range(4))),
        _add(y.linear_velocity, sum3(2)),
        _add(y.angular_velocity_body, sum3(3)),
    )


def _energies(
    state: RigidBodyState, mass: float, inertia: Mat3, gravity: Vec3,
    contacts: tuple[ContactSample, ...], penalty_energy: float,
) -> float:
    del contacts
    translational = 0.5*mass*dot(state.linear_velocity, state.linear_velocity)
    angular = 0.5*dot(state.angular_velocity_body, mat_vec(inertia, state.angular_velocity_body))
    return translational + angular + penalty_energy - mass*dot(gravity, state.position)


def integrate_compliant_contacts(
    initial_state: RigidBodyState,
    *,
    mass: float,
    inertia_body: Iterable[Iterable[float]],
    body_contact_points: Iterable[Iterable[float]],
    support_planes: Iterable[tuple[Iterable[float], float]],
    parameters: ContactParameters,
    duration: float,
    steps: int,
    gravity_world: Iterable[float] = (0.0, 0.0, -9.81),
) -> Trajectory:
    """Integrate a 3-D rigid body with finite sampled compliant contact sites.

    Plane convention: n dot x >= offset is the admissible half-space.
    Contact force is a penalty/damping force; no impulsive reset is applied.
    The tangential regularization approximates sliding friction and has no
    exact static-friction set-valued branch. Multiple samples are summed.
    """
    mass, duration = float(mass), float(duration)
    if not isfinite(mass) or mass <= 0 or not isfinite(duration) or duration < 0:
        raise ValueError("mass must be positive and duration nonnegative")
    if isinstance(steps, bool) or int(steps) != steps or steps < 1:
        raise ValueError("steps must be a positive integer")
    inertia = _matrix3(inertia_body)
    inverse = _inverse_spd(inertia)
    points = tuple(_v3(p) for p in body_contact_points)
    if not points:
        raise ValueError("at least one body contact sample is required")
    planes = _validate_planes(support_planes)
    gravity = _v3(gravity_world)
    state = RigidBodyState(
        _v3(initial_state.position), _qnormalize(initial_state.orientation),
        _v3(initial_state.linear_velocity), _v3(initial_state.angular_velocity_body),
    )
    dt = duration/int(steps)
    frames: list[SolverFrame] = []

    def frame(t: float, s: RigidBodyState) -> SolverFrame:
        samples, _, _, pe = _contact_forces(s, points, planes, parameters)
        return SolverFrame(t, s, samples, _energies(s, mass, inertia, gravity, samples, pe), pe)

    frames.append(frame(0.0, state))
    for index in range(int(steps)):
        k1 = _rhs(state, mass, inertia, inverse, points, planes, parameters, gravity)
        k2s = _state_add(state, k1, dt/2)
        k2 = _rhs(k2s, mass, inertia, inverse, points, planes, parameters, gravity)
        k3s = _state_add(state, k2, dt/2)
        k3 = _rhs(k3s, mass, inertia, inverse, points, planes, parameters, gravity)
        k4s = _state_add(state, k3, dt)
        k4 = _rhs(k4s, mass, inertia, inverse, points, planes, parameters, gravity)
        state = _combine(state, (k1, k2, k3, k4), (1/6, 1/3, 1/3, 1/6), dt)
        frames.append(frame((index+1)*dt, state))
    return Trajectory(tuple(frames))
