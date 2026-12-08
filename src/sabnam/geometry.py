"""Analytic support/contact geometry for the standard oloid convex hull.

Body circles:
 C1: x² + (y + 1/2)² = 1, z = 0
 C2: x = 0, (y - 1/2)² + z² = 1
 B = conv(C1 union C2)

This module computes support minimizers and no-slip residuals; it is not a
rolling dynamics integrator.
"""
from __future__ import annotations
from dataclasses import dataclass
from math import hypot, isfinite, sqrt
from typing import Iterable

Vec3 = tuple[float, float, float]

def _v3(v: Iterable[float]) -> Vec3:
    q = tuple(float(x) for x in v)
    if len(q) != 3 or not all(isfinite(x) for x in q):
        raise ValueError("a finite 3-vector is required")
    return q  # type: ignore[return-value]

def dot(a: Vec3, b: Vec3) -> float:
    return sum(x*y for x, y in zip(a, b))

def cross(a: Vec3, b: Vec3) -> Vec3:
    return (a[1]*b[2]-a[2]*b[1], a[2]*b[0]-a[0]*b[2],
            a[0]*b[1]-a[1]*b[0])

def norm(a: Vec3) -> float:
    return sqrt(dot(a, a))

def mat_vec(r: tuple[Vec3, Vec3, Vec3], v: Vec3) -> Vec3:
    return tuple(dot(row, v) for row in r)  # type: ignore[return-value]

def transpose(r: tuple[Vec3, Vec3, Vec3]) -> tuple[Vec3, Vec3, Vec3]:
    return tuple(tuple(r[i][j] for i in range(3)) for j in range(3))  # type: ignore[return-value]

@dataclass(frozen=True)
class CircleMinimum:
    value: float
    point: Vec3 | None
    whole_circle: bool

@dataclass(frozen=True)
class OloidSupport:
    minimum: float
    minimizers: tuple[Vec3, ...]
    active_circles: tuple[int, ...]
    degenerate: bool

@dataclass(frozen=True)
class ContactGeometry:
    gap: float
    in_contact: bool
    support: OloidSupport

@dataclass(frozen=True)
class RollingKinematics:
    angular_velocity: Vec3
    spatial_linear_velocity: Vec3
    rotation_derivative: tuple[Vec3, Vec3, Vec3]
    translation_derivative: Vec3
    world_contact_generators: tuple[Vec3, ...]

def _circle_minimum(q: Vec3, which: int, tol: float) -> CircleMinimum:
    if which == 1:
        center = (0.0, -0.5, 0.0)
        rho = hypot(q[0], q[1])
        if rho <= tol:
            return CircleMinimum(dot(q, center), None, True)
        point = (-q[0]/rho, -0.5-q[1]/rho, 0.0)
    else:
        center = (0.0, 0.5, 0.0)
        rho = hypot(q[1], q[2])
        if rho <= tol:
            return CircleMinimum(dot(q, center), None, True)
        point = (0.0, 0.5-q[1]/rho, -q[2]/rho)
    return CircleMinimum(dot(q, point), point, False)

def oloid_support_minimum(direction_body: Iterable[float], *, tol: float = 1e-12) -> OloidSupport:
    """Return min(q dot b) over B and its finite generator minimizers.

    ``tol`` is relative to ``||q||`` so positive rescaling of the direction
    preserves the exposed face. If a projected direction vanishes relative
    to that scale, the corresponding whole circle minimizes; this degeneracy
    is explicitly reported.
    """
    q = _v3(direction_body)
    if not isfinite(tol) or tol <= 0:
        raise ValueError("tol must be finite and positive")
    # Support values and projected radii are homogeneous of degree one in q.
    # Treat tol as a relative directional tolerance so rescaling q cannot
    # change which circle or generator is exposed.
    support_tol = tol * hypot(*q)
    c1, c2 = _circle_minimum(q, 1, support_tol), _circle_minimum(q, 2, support_tol)
    minimum = min(c1.value, c2.value)
    active, points, degenerate = [], [], False
    if abs(c1.value-minimum) <= support_tol:
        active.append(1)
        if c1.whole_circle:
            degenerate = True
        elif c1.point is not None:
            points.append(c1.point)
    if abs(c2.value-minimum) <= support_tol:
        active.append(2)
        if c2.whole_circle:
            degenerate = True
        elif c2.point is not None:
            points.append(c2.point)
    return OloidSupport(minimum, tuple(points), tuple(active), degenerate)

def _rotation3(rotation: Iterable[Iterable[float]], tol: float) -> tuple[Vec3, Vec3, Vec3]:
    rows = tuple(_v3(row) for row in rotation)
    if len(rows) != 3:
        raise ValueError("rotation must be a 3x3 matrix")
    for i in range(3):
        for j in range(3):
            target = 1.0 if i == j else 0.0
            if abs(dot(rows[i], rows[j])-target) > tol:
                raise ValueError("rotation matrix must be orthonormal")
    det = dot(rows[0], cross(rows[1], rows[2]))
    if abs(det-1.0) > tol:
        raise ValueError("rotation matrix must have determinant +1")
    return rows  # type: ignore[return-value]

def contact_geometry(
    rotation: tuple[Vec3, Vec3, Vec3], translation: Iterable[float],
    plane_normal: Iterable[float] = (0.0, 0.0, 1.0), *, tol: float = 1e-9
) -> ContactGeometry:
    """Signed support gap for plane n dot x=0; R maps body to world."""
    rotation = _rotation3(rotation, tol)
    p, n = _v3(translation), _v3(plane_normal)
    nn = norm(n)
    if nn <= tol:
        raise ValueError("plane normal must be nonzero")
    n = tuple(x/nn for x in n)  # type: ignore[assignment]
    q = mat_vec(transpose(rotation), n)
    support = oloid_support_minimum(q, tol=tol)
    gap = dot(n, p) + support.minimum
    return ContactGeometry(gap, abs(gap) <= tol, support)

def no_slip_residual(
    angular_velocity: Iterable[float], linear_velocity: Iterable[float],
    world_contact_point: Iterable[float]
) -> Vec3:
    """Return v + omega cross x; ideal no-slip requires the zero vector."""
    w, v, x = _v3(angular_velocity), _v3(linear_velocity), _v3(world_contact_point)
    wx = cross(w, x)
    return (v[0]+wx[0], v[1]+wx[1], v[2]+wx[2])


def no_slip_linear_velocity(
    angular_velocity: Iterable[float],
    world_contact_points: Iterable[Iterable[float]],
    *, tol: float = 1e-9,
) -> Vec3:
    """Solve v=-omega×x for a finite contact-point set.

    A single contact point always determines the translational velocity.
    Multiple simultaneous contacts are compatible only when the same v
    satisfies every pointwise no-slip equation.
    """
    omega = _v3(angular_velocity)
    points = tuple(_v3(point) for point in world_contact_points)
    if not points:
        raise ValueError("at least one contact point is required")
    first = cross(omega, points[0])
    velocity = (-first[0], -first[1], -first[2])
    for point in points[1:]:
        residual = no_slip_residual(omega, velocity, point)
        if norm(residual) > tol:
            raise ValueError("contact set is incompatible with pure no-slip motion")
    return velocity


def world_contact_generators(
    rotation: tuple[Vec3, Vec3, Vec3], translation: Iterable[float],
    support: OloidSupport,
) -> tuple[Vec3, ...]:
    """Map finite support generators from body coordinates into world space."""
    r = _rotation3(rotation, 1e-8)
    p = _v3(translation)
    return tuple(
        tuple(dot(r[i], b)+p[i] for i in range(3))  # type: ignore[misc]
        for b in support.minimizers
    )  # type: ignore[return-value]


def oloid_no_slip_linear_velocity(
    angular_velocity: Iterable[float],
    rotation: tuple[Vec3, Vec3, Vec3],
    translation: Iterable[float],
    plane_normal: Iterable[float] = (0.0, 0.0, 1.0),
    *, tol: float = 1e-8,
) -> Vec3:
    """Find translation velocity compatible with all finite active contacts.

    Raises if the pose is not in contact, the support face is degenerate
    (a whole generating circle), or simultaneous no-slip constraints conflict.
    If two active circle generators define a straight support segment, checking
    both endpoints also checks the full segment because the residual is affine.
    """
    geometry = contact_geometry(rotation, translation, plane_normal, tol=tol)
    if not geometry.in_contact:
        raise ValueError("the oloid pose is not in contact with the plane")
    if geometry.support.degenerate or not geometry.support.minimizers:
        raise ValueError("degenerate contact face requires a full contact-set model")
    points = world_contact_generators(rotation, translation, geometry.support)
    return no_slip_linear_velocity(angular_velocity, points, tol=tol)


def oloid_rolling_kinematics(
    angular_velocity: Iterable[float],
    rotation: tuple[Vec3, Vec3, Vec3],
    translation: Iterable[float],
    plane_normal: Iterable[float] = (0.0, 0.0, 1.0),
    *, tol: float = 1e-8,
) -> RollingKinematics:
    """Return instantaneous no-slip pose derivative for a prescribed omega.

    This is a kinematic constraint evaluation, not a dynamical law: the
    angular velocity is supplied by the caller. Degenerate contact faces are
    rejected until their complete contact sets are parameterized.
    """
    omega = _v3(angular_velocity)
    r = _rotation3(rotation, tol)
    p = _v3(translation)
    geometry = contact_geometry(r, p, plane_normal, tol=tol)
    if not geometry.in_contact:
        raise ValueError("the oloid pose is not in contact with the plane")
    if geometry.support.degenerate or not geometry.support.minimizers:
        raise ValueError("degenerate contact face requires a full contact-set model")
    points = world_contact_generators(r, p, geometry.support)
    spatial_v = no_slip_linear_velocity(omega, points, tol=tol)
    wx, wy, wz = omega
    omega_hat = ((0.0, -wz, wy), (wz, 0.0, -wx), (-wy, wx, 0.0))
    rdot = tuple(
        tuple(sum(omega_hat[i][k]*r[k][j] for k in range(3))
              for j in range(3))
        for i in range(3)
    )
    op = cross(omega, p)
    pdot = tuple(op[i]+spatial_v[i] for i in range(3))
    return RollingKinematics(
        omega, spatial_v, rdot, pdot, points
    )
