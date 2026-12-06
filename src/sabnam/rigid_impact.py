"""Rigid frictionless simultaneous-impact resolver for a finite contact set.

The solver uses a perfectly inelastic/restitution Newton normal law and an
enumerated active-set solution of the associated finite-dimensional LCP.
It does not include frictional impulses, persistent contact or event detection.
"""
from __future__ import annotations

from dataclasses import dataclass
from itertools import combinations
from math import isfinite, sqrt
from typing import Iterable

from .compliant_contact import RigidBodyState, _rotate, _transpose_rotate
from .dynamics import _inverse_spd, _matrix3
from .geometry import Vec3, _v3, cross, dot, mat_vec


@dataclass(frozen=True)
class ImpactContact:
    body_point: Vec3
    normal_world: Vec3


@dataclass(frozen=True)
class ImpactResult:
    state_before: RigidBodyState
    state_after: RigidBodyState
    normal_impulses: tuple[float, ...]
    preimpact_normal_speeds: tuple[float, ...]
    postimpact_normal_speeds: tuple[float, ...]
    kinetic_energy_before: float
    kinetic_energy_after: float
    active_contacts: tuple[int, ...]


def _solve_linear(a, b):
    """Solve a small dense system with scale-relative pivot rejection."""
    n = len(b)
    matrix_scale = max((abs(float(x)) for row in a for x in row), default=0.0)
    if not isfinite(matrix_scale) or matrix_scale == 0.0:
        raise ArithmeticError("singular active-set Delassus matrix")
    aug = [[float(x) / matrix_scale for x in a[i]] +
           [float(b[i]) / matrix_scale] for i in range(n)]
    pivot_floor = 64.0 * 2.220446049250313e-16 * max(1, n)
    for col in range(n):
        pivot = max(range(col, n), key=lambda row: abs(aug[row][col]))
        if abs(aug[pivot][col]) <= pivot_floor:
            raise ArithmeticError("singular or numerically rank-deficient active-set matrix")
        aug[col], aug[pivot] = aug[pivot], aug[col]
        diagonal = aug[col][col]
        aug[col] = [x / diagonal for x in aug[col]]
        for row in range(n):
            if row == col:
                continue
            factor = aug[row][col]
            if factor:
                aug[row] = [x - factor*y for x, y in zip(aug[row], aug[col])]
    result = tuple(aug[i][-1] for i in range(n))
    if not all(isfinite(x) for x in result):
        raise ArithmeticError("non-finite active-set solution")
    return result


def _world_inertia(q, inertia_body):
    columns = tuple(_rotate(q, axis) for axis in ((1.,0.,0.),(0.,1.,0.),(0.,0.,1.)))
    r = tuple(tuple(columns[j][i] for j in range(3)) for i in range(3))
    temp = tuple(tuple(sum(r[i][k]*inertia_body[k][j] for k in range(3))
                       for j in range(3)) for i in range(3))
    return tuple(tuple(sum(temp[i][k]*r[j][k] for k in range(3))
                       for j in range(3)) for i in range(3))


def _energy(state, mass, inertia_body):
    linear = 0.5 * mass * dot(state.linear_velocity, state.linear_velocity)
    angular = 0.5 * dot(state.angular_velocity_body,
                        mat_vec(inertia_body, state.angular_velocity_body))
    return linear + angular


def resolve_frictionless_simultaneous_impact(
    state: RigidBodyState,
    *,
    mass: float,
    inertia_body: Iterable[Iterable[float]],
    contacts: Iterable[ImpactContact],
    restitution: float = 0.0,
    tolerance: float = 1e-10,
) -> ImpactResult:
    """Resolve a finite simultaneous rigid-body impact using normal impulses.

    Each contact has a body-fixed point and an outward world normal. The
    restitution coefficient is Newton's scalar e in [0,1]. The LCP is solved
    by exhaustive active-set enumeration (at most 16 contacts), selecting the
    first feasible independent active set in lexicographic order. This
    deterministic convention handles redundant-contact non-uniqueness but is
    not a frictional or universally physical impact-selection principle.
    """
    mass, e, tol = float(mass), float(restitution), float(tolerance)
    if not isfinite(mass) or mass <= 0:
        raise ValueError("mass must be finite and positive")
    if not isfinite(e) or not 0 <= e <= 1:
        raise ValueError("restitution must lie in [0, 1]")
    if not isfinite(tol) or tol <= 0:
        raise ValueError("tolerance must be finite and positive")
    inertia = _matrix3(inertia_body)
    _inverse_spd(inertia)  # validate positive definiteness
    position = _v3(state.position)
    velocity_world = _v3(state.linear_velocity)
    omega_body = _v3(state.angular_velocity_body)
    q = tuple(float(x) for x in state.orientation)
    if len(q) != 4 or not all(isfinite(x) for x in q):
        raise ValueError("orientation must be a finite scalar-first quaternion")
    qnorm = sqrt(sum(x*x for x in q))
    if qnorm <= 1e-14:
        raise ValueError("orientation quaternion must be nonzero")
    q = tuple(x/qnorm for x in q)
    contact_list = tuple(contacts)
    points = tuple(_v3(c.body_point) for c in contact_list)
    normals = []
    for c in contact_list:
        n = _v3(c.normal_world)
        length = sqrt(dot(n, n))
        if length <= 1e-14:
            raise ValueError("impact normals must be nonzero")
        normals.append(tuple(x/length for x in n))
    if not points or len(points) != len(normals):
        raise ValueError("at least one impact contact is required")
    count = len(points)
    if count > 16:
        raise ValueError("active-set enumeration is limited to 16 simultaneous contacts")

    r_world = tuple(_rotate(q, b) for b in points)
    omega_world = _rotate(q, _v3(state.angular_velocity_body))
    inertia_world = _world_inertia(q, inertia)
    inverse_world = _inverse_spd(inertia_world)
    rows = []
    pre = []
    for r, n in zip(r_world, normals):
        angular_row = cross(r, n)
        rows.append(tuple(n) + tuple(angular_row))
        velocity_at_contact = tuple(velocity_world[i] +
                                    cross(omega_world, r)[i] for i in range(3))
        pre.append(dot(n, velocity_at_contact))

    def apply_inverse(row):
        linear = tuple(row[:3])
        angular = tuple(row[3:])
        il = tuple(x/mass for x in linear)
        ia = mat_vec(inverse_world, angular)
        return il + ia

    minv_rows = tuple(apply_inverse(row) for row in rows)
    W = tuple(tuple(sum(rows[i][k]*minv_rows[j][k] for k in range(6))
                    for j in range(count)) for i in range(count))
    qvec = tuple((1.0 + e)*x for x in pre)

    # Tolerances are relative to this problem's own speed and effective-mass
    # scales. A unit-sized floor would erase small-velocity/energy problems.
    speed_scale = max((-x for x in pre if x < 0.0), default=0.0)
    velocity_tol = tol * speed_scale
    inverse_effective_masses = tuple(W[i][i] for i in range(count) if W[i][i] > 0.0)
    if not inverse_effective_masses:
        raise RuntimeError("impact Delassus matrix has no positive effective mass")
    effective_mass_scale = max(1.0 / value for value in inverse_effective_masses)
    impulse_tol = tol * effective_mass_scale * speed_scale

    chosen = None
    chosen_active = ()
    for size in range(count + 1):
        for active in combinations(range(count), size):
            impulses = [0.0] * count
            if active:
                sub = tuple(tuple(W[i][j] for j in active) for i in active)
                rhs = tuple(-qvec[i] for i in active)
                try:
                    values = _solve_linear(sub, rhs)
                except ArithmeticError:
                    continue
                if any(x < -impulse_tol for x in values):
                    continue
                for i, value in zip(active, values):
                    impulses[i] = max(0.0, value)
            post = tuple(pre[i] + sum(W[i][j]*impulses[j] for j in range(count))
                         for i in range(count))
            lcp_residual = tuple(post[i] + e*pre[i] for i in range(count))
            if all(x >= -velocity_tol for x in lcp_residual) and all(
                impulses[i] <= impulse_tol or abs(lcp_residual[i]) <= 10*velocity_tol
                for i in range(count)
            ):
                chosen = tuple(impulses)
                chosen_active = active
                break
        if chosen is not None:
            break
    if chosen is None:
        raise RuntimeError("no feasible independent active set found for impact LCP")

    delta_generalized = tuple(sum(minv_rows[j][k]*chosen[j] for j in range(count))
                              for k in range(6))
    v_after = tuple(state.linear_velocity[i] + delta_generalized[i] for i in range(3))
    omega_after_world = tuple(omega_world[i] + delta_generalized[i+3] for i in range(3))
    omega_after_body = _transpose_rotate(q, omega_after_world)
    before = RigidBodyState(position, q, velocity_world, omega_body)
    after = RigidBodyState(before.position, q, v_after, omega_after_body)
    post_speeds = tuple(pre[i] + sum(W[i][j]*chosen[j] for j in range(count))
                        for i in range(count))
    ke_before = _energy(before, mass, inertia)
    ke_after = _energy(after, mass, inertia)
    energy_scale = max(ke_before, ke_after)
    energy_tolerance = 100.0 * tol * energy_scale
    if ke_after > ke_before + energy_tolerance:
        raise RuntimeError(
            "impact solution violates the expected non-increase of kinetic energy "
            f"(before={ke_before:.17g}, after={ke_after:.17g}, "
            f"relative tolerance={100.0*tol:.6g})"
        )
    return ImpactResult(before, after, chosen, tuple(pre), post_speeds,
                        ke_before, ke_after, chosen_active)
