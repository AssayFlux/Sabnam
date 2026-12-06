"""Adaptive and convergence-controlled integration for compliant contact.

The adaptive integrator uses RK4 step doubling. It is an error-controlled
integrator for the regularized ODE, not an event-driven rigid-impact method.
"""
from __future__ import annotations

from dataclasses import dataclass
from math import acos, isfinite, log, sqrt
from typing import Iterable

from .compliant_contact import (
    ContactParameters, RigidBodyState, SolverFrame, Trajectory, _add, _combine,
    _contact_forces, _rhs, _scale, _state_add, _energies, _validate_planes,
    _qnormalize,
)
from .dynamics import _inverse_spd, _matrix3
from .geometry import Vec3, _v3


@dataclass(frozen=True)
class AdaptiveStatistics:
    accepted_steps: int
    rejected_steps: int
    smallest_step: float
    largest_step: float
    maximum_scaled_error: float


@dataclass(frozen=True)
class AdaptiveTrajectory:
    trajectory: Trajectory
    statistics: AdaptiveStatistics


@dataclass(frozen=True)
class RefinementResult:
    steps: int
    doubled_steps: int
    quadrupled_steps: int
    coarse_to_fine_error: float
    fine_to_reference_error: float
    estimated_order: float


def _rk4_step(state, h, mass, inertia, inverse, points, planes, params, gravity):
    args = (mass, inertia, inverse, points, planes, params, gravity)
    k1 = _rhs(state, *args)
    k2 = _rhs(_state_add(state, k1, h / 2), *args)
    k3 = _rhs(_state_add(state, k2, h / 2), *args)
    k4 = _rhs(_state_add(state, k3, h), *args)
    return _combine(state, (k1, k2, k3, k4), (1/6, 1/3, 1/3, 1/6), h)


def _quaternion_distance(a, b) -> float:
    """Geodesic SO(3) distance; q and -q represent the same orientation."""
    qa, qb = _qnormalize(a), _qnormalize(b)
    cosine = abs(sum(x*y for x, y in zip(qa, qb)))
    cosine = min(1.0, max(0.0, cosine))
    return 2.0 * acos(cosine)


def _scaled_error(coarse: RigidBodyState, fine: RigidBodyState,
                  atol: float, rtol: float) -> float:
    """Scaled embedded error using a rotation-invariant quaternion metric."""
    pairs = (
        (coarse.position, fine.position),
        (coarse.linear_velocity, fine.linear_velocity),
        (coarse.angular_velocity_body, fine.angular_velocity_body),
    )
    worst = 0.0
    for a, b in pairs:
        for x, y in zip(a, b):
            scale = atol + rtol * max(abs(x), abs(y))
            worst = max(worst, abs(x-y) / scale)
    angle = _quaternion_distance(coarse.orientation, fine.orientation)
    rotation_scale = atol + rtol * max(1.0, angle)
    worst = max(worst, angle / rotation_scale)
    # Step doubling for a fourth-order method: divide the difference by 15.
    return worst / 15.0


def integrate_compliant_contacts_adaptive(
    initial_state: RigidBodyState,
    *,
    mass: float,
    inertia_body: Iterable[Iterable[float]],
    body_contact_points: Iterable[Iterable[float]],
    support_planes: Iterable[tuple[Iterable[float], float]],
    parameters: ContactParameters,
    duration: float,
    absolute_tolerance: float = 1e-9,
    relative_tolerance: float = 1e-7,
    initial_step: float | None = None,
    minimum_step: float = 1e-12,
    maximum_step: float | None = None,
    maximum_steps: int = 1_000_000,
    gravity_world: Iterable[float] = (0.0, 0.0, -9.81),
) -> AdaptiveTrajectory:
    """Integrate the regularized contact ODE with RK4 step-doubling control.

    Returned frames occur at accepted adaptive time nodes. Translation and
    velocity use componentwise absolute/relative scaling; orientation error
    uses the sign-invariant SO(3) geodesic angle. ``maximum_scaled_error`` is
    the maximum trial error over accepted and rejected attempts. This method
    does not detect rigid impacts because this compliant model has no reset map.
    """
    mass, duration = float(mass), float(duration)
    atol, rtol = float(absolute_tolerance), float(relative_tolerance)
    hmin = float(minimum_step)
    hmax = float(maximum_step) if maximum_step is not None else max(duration, hmin)
    if not isfinite(mass) or mass <= 0 or not isfinite(duration) or duration < 0:
        raise ValueError("mass must be positive and duration nonnegative")
    if not isfinite(atol) or not isfinite(rtol) or atol <= 0 or rtol <= 0:
        raise ValueError("absolute and relative tolerances must be finite and positive")
    if not isfinite(hmin) or hmin <= 0 or not isfinite(hmax) or hmax < hmin:
        raise ValueError("step bounds must be finite, positive and ordered")
    if isinstance(maximum_steps, bool) or int(maximum_steps) != maximum_steps or maximum_steps < 1:
        raise ValueError("maximum_steps must be a positive integer")

    inertia = _matrix3(inertia_body)
    inverse = _inverse_spd(inertia)
    points = tuple(_v3(p) for p in body_contact_points)
    if not points:
        raise ValueError("at least one body contact sample is required")
    planes = _validate_planes(support_planes)
    gravity = _v3(gravity_world)
    state = RigidBodyState(
        _v3(initial_state.position), tuple(initial_state.orientation),
        _v3(initial_state.linear_velocity), _v3(initial_state.angular_velocity_body),
    )
    # Normalize and validate the quaternion through the public model's state path.
    state = RigidBodyState(state.position, _qnormalize(state.orientation),
                           state.linear_velocity, state.angular_velocity_body)

    def make_frame(t, s):
        samples, _, _, pe = _contact_forces(s, points, planes, parameters)
        return SolverFrame(t, s, samples, _energies(s, mass, inertia, gravity, samples, pe), pe)

    frames = [make_frame(0.0, state)]
    if duration == 0:
        return AdaptiveTrajectory(Trajectory(tuple(frames)),
                                  AdaptiveStatistics(0, 0, 0.0, 0.0, 0.0))
    h = float(initial_step) if initial_step is not None else min(duration / 20.0, hmax)
    if not isfinite(h) or h <= 0:
        raise ValueError("initial_step must be finite and positive")
    h = min(max(h, hmin), hmax, duration)
    t = 0.0
    accepted = rejected = 0
    smallest = float("inf")
    largest = 0.0
    max_error = 0.0
    while t < duration:
        if accepted + rejected >= maximum_steps:
            raise RuntimeError("adaptive integrator exceeded maximum_steps")
        h = min(h, duration - t, hmax)
        if h < hmin and duration - t > hmin:
            raise RuntimeError("required step fell below minimum_step")
        full = _rk4_step(state, h, mass, inertia, inverse, points, planes, parameters, gravity)
        half = _rk4_step(state, h/2, mass, inertia, inverse, points, planes, parameters, gravity)
        fine = _rk4_step(half, h/2, mass, inertia, inverse, points, planes, parameters, gravity)
        error = _scaled_error(full, fine, atol, rtol)
        max_error = max(max_error, error)
        if error <= 1.0:
            state = fine
            t_next = t + h
            t = duration if duration - t_next <= 8 * 2.220446049250313e-16 * max(1.0, duration) else t_next
            accepted += 1
            smallest = min(smallest, h)
            largest = max(largest, h)
            frames.append(make_frame(t, state))
        else:
            rejected += 1
            # Do not retry an unresolved trial forever at the minimum step.
            # A final remainder shorter than hmin is also non-reducible.
            if h <= hmin * (1.0 + 8.0 * 2.220446049250313e-16):
                raise RuntimeError(
                    "adaptive error tolerance cannot be met at minimum_step "
                    f"(scaled error={error:.6g}, minimum_step={hmin:.6g})"
                )
        if error == 0:
            factor = 2.0
        else:
            factor = min(2.0, max(0.2, 0.9 * error ** (-0.2)))
        h = min(hmax, max(hmin, h * factor))
    stats = AdaptiveStatistics(accepted, rejected, smallest, largest, max_error)
    return AdaptiveTrajectory(Trajectory(tuple(frames)), stats)


def _final_state_error(a: RigidBodyState, b: RigidBodyState) -> float:
    """Mixed Euclidean/rotation-invariant final-state discrepancy."""
    components = (
        (a.position, b.position),
        (a.linear_velocity, b.linear_velocity),
        (a.angular_velocity_body, b.angular_velocity_body),
    )
    euclidean = sum((x-y)**2 for aa, bb in components for x, y in zip(aa, bb))
    angle = _quaternion_distance(a.orientation, b.orientation)
    return sqrt(euclidean + angle*angle)


def compliant_contact_refinement_study(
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
) -> RefinementResult:
    """Compare N, 2N and 4N RK4 solutions at the common final time.

    The reported order is log2(E_N,2N / E_2N,4N), when both errors are
    positive. It is a diagnostic, not a proof of convergence.
    """
    if isinstance(steps, bool) or int(steps) != steps or steps < 1:
        raise ValueError("steps must be a positive integer")
    # Materialize iterables once so all three refinements use identical data.
    inertia_data = tuple(tuple(float(x) for x in row) for row in inertia_body)
    point_data = tuple(tuple(float(x) for x in point) for point in body_contact_points)
    plane_data = tuple((tuple(float(x) for x in normal), float(offset))
                       for normal, offset in support_planes)
    gravity_data = tuple(float(x) for x in gravity_world)
    common = dict(
        mass=mass, inertia_body=inertia_data,
        body_contact_points=point_data, support_planes=plane_data,
        parameters=parameters, duration=duration, gravity_world=gravity_data,
    )
    from .compliant_contact import integrate_compliant_contacts
    coarse = integrate_compliant_contacts(initial_state, steps=int(steps), **common)
    fine = integrate_compliant_contacts(initial_state, steps=2*int(steps), **common)
    reference = integrate_compliant_contacts(initial_state, steps=4*int(steps), **common)
    e1 = _final_state_error(coarse.frames[-1].state, fine.frames[-1].state)
    e2 = _final_state_error(fine.frames[-1].state, reference.frames[-1].state)
    order = float("nan") if e1 == 0 or e2 == 0 else log(e1/e2, 2)
    return RefinementResult(int(steps), 2*int(steps), 4*int(steps), e1, e2, order)
