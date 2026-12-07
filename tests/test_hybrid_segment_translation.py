"""Regression checks for exact segment-orbit period and holonomy scaling."""
import math

import pytest


def _simpson(f, a, b, n=20000):
    if n % 2:
        n += 1
    h = (b-a)/n
    total = f(a)+f(b)
    for i in range(1, n):
        total += (4 if i % 2 else 2)*f(a+i*h)
    return total*h/3


def _period_from_quartic():
    # Substitute y = sin(theta)/2 before quadrature to remove endpoint
    # square-root singularities in the original y-integral.
    return 4*_simpson(
        lambda theta: 1/math.sqrt(8+math.sin(theta)**2),
        -math.pi/2, math.pi/2,
    )


def _period_from_elliptic_integral_parameter():
    # K(-1/8) integral definition; P = 2 sqrt(2) K(-1/8).
    k = _simpson(
        lambda theta: 1/math.sqrt(1+math.sin(theta)**2/8),
        0, math.pi/2,
    )
    return 2*math.sqrt(2)*k


def test_quartic_period_equals_complete_elliptic_form():
    assert _period_from_quartic() == pytest.approx(
        _period_from_elliptic_integral_parameter(), abs=2e-12
    )


def test_period_matches_reference_value():
    assert _period_from_elliptic_integral_parameter() == pytest.approx(
        4.313031294999288, abs=2e-12
    )


def test_translation_rate_has_exact_linear_radius_factor():
    # For similar bodies d(r)=r*d1 and b(r)=r*b1.
    # With normalized time ds/dt=kappa*r, dp/ds=-r R(d1 x b1).
    d1 = (0.7, -1.2, 0.4)
    b1 = (-0.3, 0.8, 1.1)
    rotation = (
        (0.0, -1.0, 0.0),
        (1.0, 0.0, 0.0),
        (0.0, 0.0, 1.0),
    )

    def cross(a, b):
        return (
            a[1]*b[2]-a[2]*b[1],
            a[2]*b[0]-a[0]*b[2],
            a[0]*b[1]-a[1]*b[0],
        )

    def rotate(v):
        return tuple(sum(rotation[i][j]*v[j] for j in range(3))
                     for i in range(3))

    unit = tuple(-v for v in rotate(cross(d1, b1)))
    for radius in (0.25, 0.5, 2.0, 3.5):
        d_r = tuple(radius*v for v in d1)
        b_r = tuple(radius*v for v in b1)
        physical_rate = tuple(-v for v in rotate(cross(d_r, b_r)))
        normalized_rate = tuple(v/radius for v in physical_rate)
        assert normalized_rate == pytest.approx(
            tuple(radius*v for v in unit), abs=2e-15
        )
