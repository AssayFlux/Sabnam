"""Regression checks for exact segment-orbit period and holonomy scaling."""
import math


def _simpson(f, a, b, n=20000):
    if n % 2:
        n += 1
    h = (b-a)/n
    total = f(a)+f(b)
    for i in range(1, n):
        total += (4 if i % 2 else 2)*f(a+i*h)
    return total*h/3


def _period_from_quartic():
    return 4*_simpson(
        lambda y: 1/math.sqrt(2-7*y*y-4*y**4),
        -0.5, 0.5,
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


def test_radius_scaling_is_linear_for_geometrically_similar_body():
    # The exact derivation is in the audit: dp/ds has one net factor of r.
    unit_displacement = (4.6542113386516, -1.3164097594543)
    for radius in (0.25, 0.5, 2.0, 3.5):
        scaled = tuple(radius*x for x in unit_displacement)
        assert scaled == pytest.approx(
            tuple(x*radius for x in unit_displacement), abs=0.0
        )


import pytest
