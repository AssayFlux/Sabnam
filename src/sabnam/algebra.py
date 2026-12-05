"""Dependency-free 2x2 complex matrix algebra for SABNAM.

Floating-point reference code only; not suitable for secret-key operations.
"""
from __future__ import annotations
from math import isfinite, sqrt
from typing import Iterable, TypeAlias

Matrix2: TypeAlias = tuple[tuple[complex, complex], tuple[complex, complex]]
Vector3: TypeAlias = tuple[complex, complex, complex]

def _finite(z: complex) -> bool:
    return isfinite(z.real) and isfinite(z.imag)

def matrix2(rows: Iterable[Iterable[complex]]) -> Matrix2:
    data = tuple(tuple(complex(x) for x in row) for row in rows)
    if len(data) != 2 or any(len(row) != 2 for row in data):
        raise ValueError("a 2x2 matrix is required")
    if not all(_finite(x) for row in data for x in row):
        raise ValueError("matrix entries must be finite")
    return data  # type: ignore[return-value]

I2: Matrix2 = ((1+0j, 0j), (0j, 1+0j))
SIGMA_X: Matrix2 = ((0j, 1+0j), (1+0j, 0j))
SIGMA_Y: Matrix2 = ((0j, -1j), (1j, 0j))
SIGMA_Z: Matrix2 = ((1+0j, 0j), (0j, -1+0j))

def add(a: Matrix2, b: Matrix2) -> Matrix2:
    return matrix2([[a[i][j]+b[i][j] for j in range(2)] for i in range(2)])

def scale(c: complex, a: Matrix2) -> Matrix2:
    c = complex(c)
    if not _finite(c):
        raise ValueError("scale must be finite")
    return matrix2([[c*a[i][j] for j in range(2)] for i in range(2)])

def multiply(a: Matrix2, b: Matrix2) -> Matrix2:
    return matrix2([[sum(a[i][k]*b[k][j] for k in range(2))
                     for j in range(2)] for i in range(2)])

def dagger(a: Matrix2) -> Matrix2:
    return matrix2([[a[0][0].conjugate(), a[1][0].conjugate()],
                    [a[0][1].conjugate(), a[1][1].conjugate()]])

def trace(a: Matrix2) -> complex:
    return a[0][0] + a[1][1]

def determinant(a: Matrix2) -> complex:
    return a[0][0]*a[1][1] - a[0][1]*a[1][0]

def frobenius_norm(a: Matrix2) -> float:
    return sqrt(sum(abs(a[i][j])**2 for i in range(2) for j in range(2)))

def pauli_vector(w: Iterable[complex]) -> Matrix2:
    x, y, z = tuple(complex(v) for v in w)
    if not all(_finite(v) for v in (x, y, z)):
        raise ValueError("Pauli coordinates must be finite")
    return add(add(scale(x, SIGMA_X), scale(y, SIGMA_Y)), scale(z, SIGMA_Z))

def from_pauli(a: complex, w: Iterable[complex]) -> Matrix2:
    a = complex(a)
    if not _finite(a):
        raise ValueError("scalar coordinate must be finite")
    return add(scale(a, I2), pauli_vector(w))

def to_pauli(x: Matrix2) -> tuple[complex, Vector3]:
    a = trace(x)/2
    wx = (x[0][1]+x[1][0])/2
    wy = (x[1][0]-x[0][1])/(2j)
    wz = (x[0][0]-x[1][1])/2
    return a, (wx, wy, wz)

def commutator(a: Matrix2, b: Matrix2) -> Matrix2:
    return add(multiply(a, b), scale(-1, multiply(b, a)))

def is_unitary(u: Matrix2, *, tol: float = 1e-10) -> bool:
    p = multiply(dagger(u), u)
    return all(abs(p[i][j]-I2[i][j]) <= tol for i in range(2) for j in range(2))
