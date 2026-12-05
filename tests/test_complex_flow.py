import cmath
import math

import pytest

from sabnam import complex_rotation, inverse_complex_rotation


def test_rotation_matches_closed_form():
    z = 3 + 4j
    omega = 2.0
    t = 0.25
    assert complex_rotation(z, omega, t) == pytest.approx(
        z * cmath.exp(1j * omega * t)
    )


def test_rotation_preserves_magnitude():
    z = 3 + 4j
    result = complex_rotation(z, 1.7, 2.3)
    assert abs(result) == pytest.approx(abs(z))


def test_inverse_recovers_initial_value():
    z = -2.5 + 0.75j
    evolved = complex_rotation(z, 3.2, 1.1)
    recovered = inverse_complex_rotation(evolved, 3.2, 1.1)
    assert recovered == pytest.approx(z)


def test_negative_time_is_backward_flow():
    z = 1.2 - 0.8j
    forward = complex_rotation(z, 0.9, 4.0)
    backward = complex_rotation(forward, 0.9, -4.0)
    assert backward == pytest.approx(z)


def test_non_finite_parameters_are_rejected():
    with pytest.raises(ValueError):
        complex_rotation(1 + 1j, math.inf, 1.0)
