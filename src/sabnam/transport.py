"""SU(2) lift and reversible Pauli-matrix transport reference model."""
from __future__ import annotations
from math import cos, isfinite, sin, sqrt
from typing import Iterable
from .algebra import I2, Matrix2, dagger, matrix2, multiply

def _vec3(v: Iterable[float]) -> tuple[float, float, float]:
    q = tuple(float(x) for x in v)
    if len(q) != 3 or not all(isfinite(x) for x in q):
        raise ValueError("a finite 3-vector is required")
    return q  # type: ignore[return-value]

def su2_from_rotation_vector(rotation_vector: Iterable[float]) -> Matrix2:
    """Compute exp(-i (r.sigma)/2) for a real rotation vector r."""
    x, y, z = _vec3(rotation_vector)
    theta = sqrt(x*x+y*y+z*z)
    if theta == 0:
        return I2
    half = theta/2
    f = -1j*sin(half)/theta
    return matrix2(((cos(half)+f*z, f*(x-1j*y)),
                    (f*(x+1j*y), cos(half)-f*z)))

def transport_matrix(x: Matrix2, u: Matrix2) -> Matrix2:
    """Apply X -> U X U dagger."""
    return multiply(multiply(u, x), dagger(u))

def inverse_transport_matrix(x: Matrix2, u: Matrix2) -> Matrix2:
    """Apply the exact inverse X -> U dagger X U."""
    return multiply(multiply(dagger(u), x), u)

def constant_angular_velocity_transport(
    x: Matrix2, angular_velocity: Iterable[float], elapsed: float
) -> Matrix2:
    """Transport along a constant spatial angular velocity for elapsed time."""
    t = float(elapsed)
    if not isfinite(t):
        raise ValueError("elapsed time must be finite")
    omega = _vec3(angular_velocity)
    u = su2_from_rotation_vector(tuple(t*q for q in omega))
    return transport_matrix(x, u)

def compose_lifts(*lifts: Matrix2) -> Matrix2:
    """Compose increments in chronological application order."""
    result = I2
    for u in lifts:
        result = multiply(u, result)
    return result
