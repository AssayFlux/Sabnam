"""Exact algebraic checks for the full-hybrid homotopy construction."""
import math

import pytest

from sabnam.rolling_holonomy import point_contact_rectangle_holonomy


def _dot(a, b):
    return sum(x * y for x, y in zip(a, b))


def _norm(a):
    return math.sqrt(_dot(a, a))


def _stereographic_inverse(x, m):
    norm2 = _dot(x, x)
    den = norm2 + 1.0
    return tuple((2.0 * x[i] + (norm2 - 1.0) * m[i]) / den
                 for i in range(4))


def _contraction(s, t):
    e0 = (1.0, 0.0, 0.0, 0.0)
    m = (0.0, 1.0, 0.0, 0.0)
    q = (math.cos(2.0 * math.pi * t), 0.0, 0.0,
         math.sin(2.0 * math.pi * t))
    x = tuple((1.0 - s) * q[i] + s * e0[i] for i in range(4))
    return _stereographic_inverse(x, m)


@pytest.mark.parametrize("s", [0.0, 0.1, 0.25, 0.5, 0.9, 1.0])
@pytest.mark.parametrize("t", [0.0, 0.125, 0.25, 0.5, 0.75, 0.875, 1.0])
def test_based_stereographic_four_pi_contraction_is_unit_and_endpoint_fixed(s, t):
    q = _contraction(s, t)
    assert _norm(q) == pytest.approx(1.0, abs=3e-15)
    if t in (0.0, 1.0):
        assert q == pytest.approx((1.0, 0.0, 0.0, 0.0), abs=3e-15)
    if s == 1.0:
        assert q == pytest.approx((1.0, 0.0, 0.0, 0.0), abs=3e-15)


@pytest.mark.parametrize("epsilon", [0.01, 0.025, 0.04, 0.049])
def test_two_exact_point_mode_rectangle_holonomies_span_translation_plane(epsilon):
    u0 = (0.0, -1.0)
    u1 = (math.sin(epsilon), -math.cos(epsilon))
    u2 = (math.sin(2.0 * epsilon), -math.cos(2.0 * epsilon))
    v1 = (u0[0] - u1[0], u0[1] - u1[1])
    v2 = (u0[0] - u2[0], u0[1] - u2[1])
    determinant = v1[0] * v2[1] - v2[0] * v1[1]
    expected = 2.0 * math.sin(epsilon) * (1.0 - math.cos(epsilon))
    assert determinant == pytest.approx(expected, rel=2e-12, abs=1e-18)
    assert determinant > 0.0


@pytest.mark.parametrize("alpha,delta", [
    (0.03, 0.04), (0.07, 0.08), (-0.05, 0.06), (0.001, 0.02)
])
def test_rectangle_holonomy_exact_vector_formula(alpha, delta):
    expected = (-alpha * math.sin(delta),
                alpha * (math.cos(delta) - 1.0))
    if alpha > 0.0:
        actual = point_contact_rectangle_holonomy(alpha, delta)
    else:
        forward = point_contact_rectangle_holonomy(-alpha, delta)
        actual = (-forward[0], -forward[1])
    assert actual == pytest.approx(expected, abs=2e-16)


def test_branch_exchange_is_a_proper_half_turn_and_maps_base_to_strict_opposite_mode():
    S = ((0.0, 0.0, 1.0),
         (0.0, -1.0, 0.0),
         (1.0, 0.0, 0.0))
    det = (
        S[0][0] * (S[1][1] * S[2][2] - S[1][2] * S[2][1])
        - S[0][1] * (S[1][0] * S[2][2] - S[1][2] * S[2][0])
        + S[0][2] * (S[1][0] * S[2][1] - S[1][1] * S[2][0])
    )
    assert det == pytest.approx(1.0)
    q = (1.0, 0.0, 0.0)
    Sq = tuple(sum(S[i][j] * q[j] for j in range(3)) for i in range(3))
    assert Sq == pytest.approx((0.0, 0.0, 1.0))

    def delta(q):
        x, y, z = q
        A = math.hypot(x, y)
        B = math.hypot(y, z)
        return B - A - y

    assert delta(q) == pytest.approx(-1.0)
    assert delta(Sq) == pytest.approx(1.0)


def test_translation_correction_coefficients_solve_exact_two_dimensional_linear_system():
    epsilon = 0.04
    u0 = (0.0, -1.0)
    u1 = (math.sin(epsilon), -math.cos(epsilon))
    u2 = (math.sin(2.0 * epsilon), -math.cos(2.0 * epsilon))
    v1 = (u0[0] - u1[0], u0[1] - u1[1])
    v2 = (u0[0] - u2[0], u0[1] - u2[1])
    det = v1[0] * v2[1] - v2[0] * v1[1]
    target = (1.234, -0.456)
    alpha = (target[0] * v2[1] - target[1] * v2[0]) / det
    beta = (v1[0] * target[1] - v1[1] * target[0]) / det
    reconstructed = (alpha * v1[0] + beta * v2[0],
                     alpha * v1[1] + beta * v2[1])
    assert reconstructed == pytest.approx(target, abs=2e-12)


@pytest.mark.parametrize("a", [-0.099, -0.05, 0.0, 0.05, 0.099])
def test_signed_rectangle_stays_in_strict_transformed_point_mode(a):
    # In the transformed chart R=Rz(c)Rx(a), q=(0,sin(a),cos(a)).
    # Delta=1-|sin(a)|-sin(a), which stays strictly positive for |a|<0.1.
    delta = 1.0 - abs(math.sin(a)) - math.sin(a)
    assert delta > 0.0


def test_transversal_point_switch_has_the_predicted_translation_velocity_corner():
    # At q=(1/sqrt(2),0,1/sqrt(2)), both circle minimizers are active.
    # For unit radius, b1=(-1,-1/2,0), b2=(0,1/2,-1), so d=(1,1,-1).
    # A common angular velocity not parallel to d gives distinct one-sided
    # point no-slip translation derivatives; the pose itself remains continuous.
    root = math.sqrt(0.5)
    q = (root, 0.0, root)
    A = math.hypot(q[0], q[1])
    B = math.hypot(q[1], q[2])
    assert B - A - q[1] == pytest.approx(0.0, abs=1e-15)
    b1 = (-q[0] / A, -0.5 - q[1] / A, 0.0)
    b2 = (0.0, 0.5 - q[1] / B, -q[2] / B)
    d = tuple(b2[i] - b1[i] for i in range(3))
    w = q
    cross = (
        w[1] * d[2] - w[2] * d[1],
        w[2] * d[0] - w[0] * d[2],
        w[0] * d[1] - w[1] * d[0],
    )
    assert math.sqrt(sum(x*x for x in cross)) == pytest.approx(math.sqrt(3.0))
