"""Independent checks for the one-dimensional oloid segment-contact stratum."""
import math

import pytest


def _tie_point(y, sx, sz):
    root = math.sqrt(2.0 + y*y)
    a = (root - y) / 2.0
    b = (root + y) / 2.0
    x = sx * math.sqrt(max(0.0, a*a - y*y))
    z = sz * math.sqrt(max(0.0, b*b - y*y))
    return (x, y, z), a, b


def _cross(a, b):
    return (
        a[1]*b[2] - a[2]*b[1],
        a[2]*b[0] - a[0]*b[2],
        a[0]*b[1] - a[1]*b[0],
    )


def _delta(q):
    x, y, z = q
    rho1 = math.hypot(x, y)
    rho2 = math.hypot(y, z)
    m1 = -0.5*y - rho1
    m2 = 0.5*y - rho2
    return m1 - m2


def _segment_direction(q, a, b):
    x, y, z = q
    # Difference b_2-b_1 of the two active circle minimizers.
    return (x/a, 1.0 + 2.0*y*y, -z/b)


@pytest.mark.parametrize("sx,sz", [(1,1), (1,-1), (-1,1), (-1,-1)])
@pytest.mark.parametrize("y", [-0.49, -0.3, -0.1, 0.0, 0.17, 0.39, 0.49])
def test_exact_tie_parametrization_and_constant_segment_length(sx, sz, y):
    q, a, b = _tie_point(y, sx, sz)
    assert sum(v*v for v in q) == pytest.approx(1.0, abs=2e-14)
    assert _delta(q) == pytest.approx(0.0, abs=2e-14)
    d = _segment_direction(q, a, b)
    assert math.sqrt(sum(v*v for v in d)) == pytest.approx(
        math.sqrt(3.0), abs=2e-13
    )


@pytest.mark.parametrize("sx,sz", [(1,1), (1,-1), (-1,1), (-1,-1)])
@pytest.mark.parametrize("y", [-0.42, -0.21, 0.0, 0.23, 0.41])
def test_segment_twist_vector_field_is_tangent_to_tie_curve(sx, sz, y):
    q, a, b = _tie_point(y, sx, sz)
    d = _segment_direction(q, a, b)
    # Unit scalar along the world segment gives qdot = -d x q.
    qdot = tuple(-v for v in _cross(d, q))

    eps = 2e-7
    qp, _, _ = _tie_point(y + eps, sx, sz)
    qm, _, _ = _tie_point(y - eps, sx, sz)
    dq_dy = tuple((qp[i] - qm[i])/(2.0*eps) for i in range(3))
    ydot = qdot[1]
    predicted = tuple(dq_dy[i]*ydot for i in range(3))
    assert qdot == pytest.approx(predicted, abs=2e-8)
    assert _delta(tuple(q[i] + eps*qdot[i] for i in range(3))) == pytest.approx(
        0.0, abs=2e-12
    )


@pytest.mark.parametrize("y", [-0.47, -0.31, -0.12, 0.0, 0.19, 0.36, 0.46])
def test_segment_stratum_scalar_speed_has_quartic_first_integral(y):
    q, a, b = _tie_point(y, 1, 1)
    d = _segment_direction(q, a, b)
    ydot = -_cross(d, q)[1]
    polynomial = 2.0 - 7.0*y*y - 4.0*y**4
    assert ydot*ydot == pytest.approx(polynomial, abs=3e-13)
    assert polynomial > 0.0



@pytest.mark.parametrize("sx,sz", [(1,1), (1,-1), (-1,1), (-1,-1)])
@pytest.mark.parametrize("y", [-0.45, -0.2, 0.0, 0.25, 0.44])
def test_segment_body_angular_velocity_is_horizontal_to_support_direction(sx, sz, y):
    q, a, b = _tie_point(y, sx, sz)
    d = _segment_direction(q, a, b)
    assert sum(d[i]*q[i] for i in range(3)) == pytest.approx(0.0, abs=3e-14)



@pytest.mark.parametrize("q", [
    (1.0, 0.0, 0.0),
    (0.3, -0.4, math.sqrt(0.75)),
    (-0.2, 0.7, math.sqrt(0.47)),
])
def test_proper_half_turn_exchanges_the_two_support_branches(q):
    x, y, z = q
    transformed = (z, -y, x)  # rotation by pi about (1,0,1)
    assert _delta(transformed) == pytest.approx(-_delta(q), abs=3e-14)
    assert (transformed[2], -transformed[1], transformed[0]) == pytest.approx(q)



@pytest.mark.parametrize("sx,sz", [(1,1), (1,-1), (-1,1), (-1,-1)])
@pytest.mark.parametrize("y", [-0.43, -0.18, 0.0, 0.27, 0.46])
def test_exact_horizontal_translation_integrand(sx, sz, y):
    q, a, b = _tie_point(y, sx, sz)
    x, _, z = q
    b1 = (-x/a, -0.5-y/a, 0.0)
    d = _segment_direction(q, a, b)
    h = -0.5*math.sqrt(2.0+y*y)
    assert sum(q[i]*b1[i] for i in range(3)) == pytest.approx(h, abs=3e-14)
    d_cross_b1 = _cross(d, b1)
    projected = tuple(
        d_cross_b1[i] - sum(q[j]*d_cross_b1[j] for j in range(3))*q[i]
        for i in range(3)
    )
    expected = tuple(h*v for v in _cross(d, q))
    assert projected == pytest.approx(expected, abs=4e-14)
