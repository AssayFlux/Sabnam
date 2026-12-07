from fractions import Fraction
from math import atan
import pytest

from sabnam.rolling_holonomy import point_contact_connection_coefficients
from sabnam.rolling_path_words import (
    ExactScalar,
    EulerState,
    coordinate_edge_displacement,
    coordinate_path_preimages,
    enumerate_coordinate_path_endpoints,
    orientation_quaternion,
    path_endpoint,
)


def _angle(parameter: Fraction) -> float:
    return 2.0 * atan(float(parameter))


def _numeric_edge_integral(
    start: EulerState, axis: int, target: Fraction, steps: int = 20000
) -> tuple[float, float]:
    initial = _angle(start[axis])
    final = _angle(target)
    delta = (final - initial) / steps
    total = [0.0, 0.0]
    for index in range(steps):
        coordinates = [_angle(value) for value in start]
        coordinates[axis] = initial + (index + 0.5) * delta
        coefficients = point_contact_connection_coefficients(*coordinates)
        component = coefficients[axis]
        total[0] += component[0] * delta
        total[1] += component[1] * delta
    return total[0], total[1]


@pytest.mark.parametrize("axis", [0, 1, 2])
def test_exact_coordinate_edge_integral_matches_independent_midpoint_quadrature(axis):
    start = (Fraction(1, 2000), Fraction(-1, 3000), Fraction(1, 4000))
    target = Fraction(1, 5000) if axis != 1 else Fraction(-1, 6000)
    exact = coordinate_edge_displacement(start, axis, target)
    numeric = _numeric_edge_integral(start, axis, target)
    assert abs(exact.x.evaluate() - numeric[0]) < 2e-9
    assert abs(exact.y.evaluate() - numeric[1]) < 2e-9


def test_closed_ac_rectangle_matches_curvature_holonomy_exactly():
    ta = Fraction(1, 1000)
    tc = Fraction(1, 2000)
    endpoint = path_endpoint(
        (Fraction(0), Fraction(0), Fraction(0)),
        ((0, ta), (2, tc), (0, Fraction(0)), (2, Fraction(0))),
    )
    sin_c = 2 * tc / (1 + tc * tc)
    cos_c = (1 - tc * tc) / (1 + tc * tc)
    expected_x = ExactScalar(Fraction(0), ((ta, -sin_c),))
    expected_y = ExactScalar(Fraction(0), ((ta, -(1 - cos_c)),))
    assert endpoint.horizontal_translation.x == expected_x
    assert endpoint.horizontal_translation.y == expected_y
    assert endpoint.orientation == (Fraction(1), Fraction(0), Fraction(0), Fraction(0))
    assert endpoint.contact_height == 1


def test_reversing_a_coordinate_edge_cancels_its_exact_displacement():
    start = (Fraction(1, 3000), Fraction(-1, 4000), Fraction(1, 5000))
    target = Fraction(-1, 6000)
    endpoint = path_endpoint(start, ((0, target), (0, start[0])))
    assert endpoint.horizontal_translation.x == ExactScalar()
    assert endpoint.horizontal_translation.y == ExactScalar()
    assert endpoint.orientation == orientation_quaternion(start)


def test_finite_path_endpoint_has_deterministic_bit_encoding_and_preimages():
    zero = Fraction(0)
    ta, tb, tc = Fraction(1, 1000), Fraction(-1, 1200), Fraction(1, 1500)
    alphabet = ((0, ta), (1, tb), (2, tc), (0, zero), (1, zero), (2, zero))
    secret = (alphabet[0], alphabet[2], alphabet[1])
    target = path_endpoint((zero, zero, zero), secret)
    assert target.canonical_bytes() == target.canonical_bytes()
    assert secret in coordinate_path_preimages(
        (zero, zero, zero), alphabet, len(secret), target
    )
    enumerated = enumerate_coordinate_path_endpoints(
        (zero, zero, zero), alphabet, len(secret)
    )
    assert target.formal_key() in enumerated


def test_orientation_quaternion_is_exact_unit_quaternion():
    state = (Fraction(1, 1000), Fraction(-1, 2000), Fraction(1, 3000))
    q = orientation_quaternion(state)
    assert sum(value * value for value in q) == 1
