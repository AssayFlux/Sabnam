"""Independent oracle checks for the local point-contact rolling connection.

The oracle reconstructs the Euler-chart spatial angular generators and applies
no-slip directly to the support point. It does not call the closed-form
coefficient expressions to produce its expected values.
"""
import math
from fractions import Fraction

import pytest

from sabnam.rolling_holonomy import (
    point_contact_connection_coefficients,
    point_contact_curvature_ac,
    point_contact_rectangle_holonomy,
    rational_point_contact_rectangle_holonomy,
    point_contact_support_point,
    flat_point_contact_subchart_potential,
)
from sabnam.rolling_path_words import (
    coordinate_edge_displacement,
    path_endpoint,
    finite_path_endpoint,
    FINITE_ENDPOINT_SCALE,
)


def _dot(a, b):
    return sum(x * y for x, y in zip(a, b))


def _cross(a, b):
    return (
        a[1] * b[2] - a[2] * b[1],
        a[2] * b[0] - a[0] * b[2],
        a[0] * b[1] - a[1] * b[0],
    )


def _matvec(m, v):
    return tuple(_dot(row, v) for row in m)


def _rotation(a, b, c):
    ca, sa = math.cos(a), math.sin(a)
    cb, sb = math.cos(b), math.sin(b)
    cc, sc = math.cos(c), math.sin(c)
    rx = ((1., 0., 0.), (0., ca, -sa), (0., sa, ca))
    ry = ((cb, 0., sb), (0., 1., 0.), (-sb, 0., cb))
    rz = ((cc, -sc, 0.), (sc, cc, 0.), (0., 0., 1.))

    def mm(x, y):
        return tuple(tuple(sum(x[i][k] * y[k][j] for k in range(3))
                           for j in range(3)) for i in range(3))

    return mm(mm(rz, ry), rx)


def _transpose(m):
    return tuple(tuple(m[j][i] for j in range(3)) for i in range(3))


def _independent_no_slip_coefficients(a, b, c):
    """Compute -omega_i cross (R b*) using Euler generators."""
    r = _rotation(a, b, c)
    body_point = point_contact_support_point(a, b)
    world_point = _matvec(r, body_point)

    # For R=Rz(c) Ry(b) Rx(a), these are vee((partial_i R) R^T).
    omega_a = (
        math.cos(c) * math.cos(b),
        math.sin(c) * math.cos(b),
        -math.sin(b),
    )
    omega_b = (-math.sin(c), math.cos(c), 0.)
    omega_c = (0., 0., 1.)

    result = []
    for omega in (omega_a, omega_b, omega_c):
        velocity = _cross(omega, world_point)
        result.append((-velocity[0], -velocity[1]))
    return tuple(result)


def _potential(a, b, c):
    # Unit-radius potential derived by integrating A_b and A_c.
    return (
        0.5 * ((2. - math.sin(a)) * math.sin(b) * math.cos(c)
               + math.cos(a) * math.sin(c)),
        0.5 * ((2. - math.sin(a)) * math.sin(b) * math.sin(c)
               - math.cos(a) * math.cos(c)),
    )


def _central_partial(function, args, index, h=1e-6):
    plus = list(args)
    minus = list(args)
    plus[index] += h
    minus[index] -= h
    fp, fm = function(*plus), function(*minus)
    return tuple((x - y) / (2. * h) for x, y in zip(fp, fm))


@pytest.mark.parametrize("a,b,c", [
    (0., 0., 0.), (0.04, -0.06, 0.3), (-0.08, 0.07, -1.1),
    (0.099, -0.099, 2.2), (-0.03, 0.02, 5.7),
])
def test_coefficients_match_direct_spatial_twist_and_no_slip(a, b, c):
    expected = _independent_no_slip_coefficients(a, b, c)
    actual = point_contact_connection_coefficients(a, b, c)
    flatten = lambda values: tuple(component for row in values for component in row)
    assert flatten(actual) == pytest.approx(flatten(expected), abs=2e-12)


@pytest.mark.parametrize("a,b,c", [
    (0.02, -0.03, 0.4), (-0.07, 0.06, -0.8), (0.09, -0.09, 2.1),
])
def test_support_point_is_strictly_on_circle_two_in_the_chart(a, b, c):
    r = _rotation(a, b, c)
    q = _matvec(_transpose(r), (0., 0., 1.))
    rho1 = math.hypot(q[0], q[1])
    rho2 = math.hypot(q[1], q[2])
    m1 = -0.5 * q[1] - rho1
    m2 = 0.5 * q[1] - rho2
    assert m2 < m1
    point = point_contact_support_point(a, b)
    assert point == pytest.approx((0., 0.5 - math.sin(a), -math.cos(a)))


@pytest.mark.parametrize("a,b,c", [
    (0.03, -0.02, 0.7), (-0.06, 0.05, -1.2), (0.08, -0.07, 2.4),
])
def test_gauge_decomposition_by_independent_potential_derivatives(a, b, c):
    coeffs = point_contact_connection_coefficients(a, b, c)
    args = (a, b, c)
    da = _central_partial(_potential, args, 0)
    db = _central_partial(_potential, args, 1)
    dc = _central_partial(_potential, args, 2)
    residual_a = (coeffs[0][0] - da[0], coeffs[0][1] - da[1])
    expected_gauge = (math.sin(c), -math.cos(c))
    assert residual_a == pytest.approx(expected_gauge, abs=2e-9)
    assert coeffs[1] == pytest.approx(db, abs=2e-9)
    assert coeffs[2] == pytest.approx(dc, abs=2e-9)


@pytest.mark.parametrize("c", [-2.1, -0.4, 0., 0.9, 2.7])
def test_curvature_sign_matches_independent_finite_difference(c):
    h = 1e-6
    plus = point_contact_connection_coefficients(h, 0., c)
    minus = point_contact_connection_coefficients(-h, 0., c)
    d_a_ac = tuple((plus[2][i] - minus[2][i]) / (2*h) for i in range(2))
    at_c_plus = point_contact_connection_coefficients(0., 0., c+h)
    at_c_minus = point_contact_connection_coefficients(0., 0., c-h)
    d_c_aa = tuple((at_c_plus[0][i] - at_c_minus[0][i]) / (2*h)
                   for i in range(2))
    curvature = tuple(d_a_ac[i] - d_c_aa[i] for i in range(2))
    assert point_contact_curvature_ac(c) == pytest.approx(
        (-math.cos(c), -math.sin(c)), abs=1e-14
    )
    assert curvature == pytest.approx(point_contact_curvature_ac(c), abs=2e-9)


@pytest.mark.parametrize("epsilon,delta", [(0.04, 0.03), (0.08, 0.07)])
def test_rectangle_holonomy_matches_exact_boundary_integral(epsilon, delta):
    # The exact one-form part dPhi cancels around a closed loop. The remaining
    # integral is K(c) da on the two a-edges, giving this expression.
    expected = (-epsilon * math.sin(delta),
                -epsilon * (1. - math.cos(delta)))
    assert point_contact_rectangle_holonomy(epsilon, delta) == pytest.approx(
        expected, abs=1e-15
    )


def test_rational_rectangle_holonomy_is_exact_tan_half_angle_form():
    epsilon = Fraction(1, 20)
    t = Fraction(1, 200)
    result = rational_point_contact_rectangle_holonomy(epsilon, t)
    denominator = 1 + t*t
    assert result == (
        -2 * epsilon * t / denominator,
        -2 * epsilon * t*t / denominator,
    )



def _simpson_coordinate_edge(start, axis, target_parameter, intervals=4000):
    """Independent numerical line integral of the direct no-slip oracle."""
    angles = [2. * math.atan(float(value)) for value in start]
    target = 2. * math.atan(float(target_parameter))
    left, right = angles[axis], target
    step = (right - left) / intervals
    total = [0., 0.]
    for index in range(intervals + 1):
        state = list(angles)
        state[axis] = left + index * step
        coeff = _independent_no_slip_coefficients(*state)[axis]
        weight = 1 if index in (0, intervals) else (4 if index % 2 else 2)
        total[0] += weight * coeff[0]
        total[1] += weight * coeff[1]
    return tuple(value * step / 3. for value in total)


@pytest.mark.parametrize("axis", [0, 1, 2])
def test_exact_coordinate_edge_integral_matches_independent_quadrature(axis):
    start = (Fraction(1, 300), Fraction(-1, 400), Fraction(1, 500))
    target = (Fraction(1, 250), Fraction(-1, 350), Fraction(1, 450))[axis]
    exact = coordinate_edge_displacement(start, axis, target)
    numerical = _simpson_coordinate_edge(start, axis, target)
    assert exact.x.evaluate() == pytest.approx(numerical[0], abs=2e-12)
    assert exact.y.evaluate() == pytest.approx(numerical[1], abs=2e-12)


def test_finite_endpoint_translation_tracks_exact_symbolic_path_within_one_unit():
    start = (Fraction(1, 500), Fraction(-1, 600), Fraction(1, 700))
    controls = (
        (0, Fraction(1, 250)),
        (1, Fraction(-1, 350)),
        (2, Fraction(1, 450)),
        (0, Fraction(1, 275)),
    )
    exact = path_endpoint(start, controls)
    finite = finite_path_endpoint(start, controls)
    exact_xy = (exact.horizontal_translation.x.evaluate(),
                exact.horizontal_translation.y.evaluate())
    finite_xy = tuple(value / FINITE_ENDPOINT_SCALE
                      for value in finite.horizontal_translation_q)
    # The documented Taylor remainder is < half a fixed-point unit, followed
    # by nearest/ties-to-even rounding (< another half unit).
    assert finite_xy == pytest.approx(exact_xy, abs=1e-15)



def test_flat_a_zero_subchart_potential_is_same_potential_up_to_constant():
    tb, tc = Fraction(1, 300), Fraction(-1, 500)
    b = 2. * math.atan(float(tb))
    c = 2. * math.atan(float(tc))
    full = _potential(0., b, c)
    flat = flat_point_contact_subchart_potential(tb, tc)
    assert float(flat[0]) == pytest.approx(full[0], abs=1e-15)
    # The flat-subchart helper fixes Phi_y(0,0,0)=0; the full Phi differs
    # from that normalization only by the constant 1/2.
    assert float(flat[1]) == pytest.approx(full[1] + 0.5, abs=1e-15)
