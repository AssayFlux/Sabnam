"""Independent checks for the one-dimensional oloid segment-contact stratum."""
import math

import pytest

from sabnam.algebra import I2
from sabnam.transport import compose_lifts, su2_from_rotation_vector, transport_matrix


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


def _delta_gradient(q):
    x, y, z = q
    a = math.hypot(x, y)
    b = math.hypot(y, z)
    return (-x/a, y/b-y/a-1.0, z/b)


def test_support_discriminator_gradient_equals_negative_segment_direction_on_tie():
    for sx, sz in ((1, 1), (1, -1), (-1, 1), (-1, -1)):
        for y in (-0.43, -0.19, 0.0, 0.24, 0.45):
            q, a, b = _tie_point(y, sx, sz)
            d = _segment_direction(q, a, b)
            grad = _delta_gradient(q)
            assert grad == pytest.approx(tuple(-v for v in d), abs=4e-14)
            assert sum(grad[i]*q[i] for i in range(3)) == pytest.approx(
                0.0, abs=5e-14
            )


def test_exact_directional_derivative_of_support_discriminator():
    eps = 1e-7
    for sx, sz in ((1, 1), (1, -1), (-1, 1), (-1, -1)):
        for y in (-0.38, -0.11, 0.16, 0.42):
            q, a, b = _tie_point(y, sx, sz)
            d = _segment_direction(q, a, b)
            for w in ((0.7, -0.2, 0.4), d, tuple(-2.0*v for v in d)):
                qdot = tuple(-v for v in _cross(w, q))
                qp = tuple(q[i]+eps*qdot[i] for i in range(3))
                qm = tuple(q[i]-eps*qdot[i] for i in range(3))
                numerical = (_delta(qp)-_delta(qm))/(2.0*eps)
                predicted = sum(
                    _delta_gradient(q)[i]*qdot[i] for i in range(3)
                )
                assert numerical == pytest.approx(predicted, abs=2e-7)
            # Every segment-compatible twist is tangent to the tie curve.
            qdot_segment = tuple(-v for v in _cross(d, q))
            assert sum(_delta_gradient(q)[i]*qdot_segment[i]
                       for i in range(3)) == pytest.approx(0.0, abs=2e-14)


def test_transverse_point_mode_twist_cannot_be_c1_matched_to_segment_mode():
    q, a, b = _tie_point(0.23, 1, -1)
    d = _segment_direction(q, a, b)
    # q x d is tangent to S^2 and transverse to the tie curve.
    transverse = _cross(q, d)
    qdot = tuple(-v for v in _cross(transverse, q))
    derivative = sum(_delta_gradient(q)[i]*qdot[i] for i in range(3))
    assert abs(derivative) == pytest.approx(3.0, abs=2e-13)
    # A C1 segment-side continuation requires body angular velocity parallel d,
    # for which the derivative is zero; the transverse point-side limit fails.
    segment_qdot = tuple(-v for v in _cross(d, q))
    segment_derivative = sum(
        _delta_gradient(q)[i]*segment_qdot[i] for i in range(3)
    )
    assert segment_derivative == pytest.approx(0.0, abs=2e-14)


def test_second_order_grazing_control_selects_either_point_side():
    q, a, b = _tie_point(0.23, 1, -1)
    d = _segment_direction(q, a, b)
    kappa = 0.4
    w0 = tuple(kappa*v for v in d)
    transverse = _cross(q, d)
    eps = 1e-4
    lam = 20.0

    def second_order_delta(lam_value):
        wdot = tuple(lam_value*v for v in transverse)
        qdot = tuple(-v for v in _cross(w0, q))
        w_cross_qdot = _cross(w0, qdot)
        wdot_cross_q = _cross(wdot, q)
        qddot = tuple(-wdot_cross_q[i]-w_cross_qdot[i] for i in range(3))
        trial = tuple(
            q[i]+eps*qdot[i]+0.5*eps*eps*qddot[i] for i in range(3)
        )
        length = math.sqrt(sum(v*v for v in trial))
        trial = tuple(v/length for v in trial)
        return 2.0*_delta(trial)/(eps*eps)

    positive_side = second_order_delta(lam)
    negative_side = second_order_delta(-lam)
    assert positive_side > 0.0
    assert negative_side < 0.0
    # The coefficient of wdot along q x d in Delta_ddot is |q x d|^2 = 3.
    assert positive_side-negative_side == pytest.approx(6.0*lam, abs=2e-3)


def _rotation_about_axis(axis, angle):
    length = math.sqrt(sum(v*v for v in axis))
    x, y, z = (v/length for v in axis)
    c, s = math.cos(angle), math.sin(angle)
    k = ((0.0, -z, y), (z, 0.0, -x), (-y, x, 0.0))
    k2 = tuple(
        tuple(sum(k[i][m]*k[m][j] for m in range(3)) for j in range(3))
        for i in range(3)
    )
    return tuple(
        tuple((1.0 if i == j else 0.0) + s*k[i][j] + (1.0-c)*k2[i][j]
              for j in range(3))
        for i in range(3)
    )


def test_point_mode_two_pi_spin_loop_has_identity_pose_and_negative_spinor_lift():
    # q is strictly in the C1 point-support region: Delta = 1/2 - sqrt(3)/2 < 0.
    q = (math.sqrt(3.0)/2.0, 0.0, 0.5)
    assert _delta(q) < 0.0
    a = math.hypot(q[0], q[1])
    b1 = (-q[0]/a, -0.5-q[1]/a, 0.0)
    n = q
    steps = 4000
    dtheta = 2.0*math.pi/steps
    displacement = [0.0, 0.0, 0.0]
    for j in range(steps):
        theta = (j+0.5)*dtheta
        rotation = _rotation_about_axis(n, theta)
        rb = tuple(sum(rotation[i][k]*b1[k] for k in range(3))
                   for i in range(3))
        velocity_per_angle = _cross(n, rb)
        for i in range(3):
            displacement[i] -= velocity_per_angle[i]*dtheta

    assert displacement == pytest.approx((0.0, 0.0, 0.0), abs=2e-12)
    final_rotation = _rotation_about_axis(n, 2.0*math.pi)
    flattened_rotation = tuple(value for row in final_rotation for value in row)
    assert flattened_rotation == pytest.approx(
        (1.0, 0.0, 0.0, 0.0, 1.0, 0.0, 0.0, 0.0, 1.0),
        abs=2e-15,
    )
    # Fundamental SU(2) lift of a 2*pi rotation is -1, although SO(3) is identity.
    spinor_end = (math.cos(math.pi), *(math.sin(math.pi)*v for v in n))
    assert spinor_end == pytest.approx((-1.0, 0.0, 0.0, 0.0), abs=2e-15)


def test_existing_su2_lift_retains_sign_but_adjoint_transport_erases_it():
    axis = (math.sqrt(3.0)/2.0, 0.0, 0.5)
    lift = su2_from_rotation_vector(tuple(2.0*math.pi*v for v in axis))
    negative_identity = ((-1.0+0.0j, 0.0j), (0.0j, -1.0+0.0j))
    assert all(
        abs(lift[i][j]-negative_identity[i][j]) < 2e-15
        for i in range(2) for j in range(2)
    )
    composed = compose_lifts(lift)
    assert all(
        abs(composed[i][j]-negative_identity[i][j]) < 2e-15
        for i in range(2) for j in range(2)
    )
    observable = ((1.0+2.0j, 0.5-0.3j), (-0.7j, 2.0-1.0j))
    via_negative = transport_matrix(observable, lift)
    via_positive = transport_matrix(observable, I2)
    assert all(
        abs(via_negative[i][j]-via_positive[i][j]) < 2e-14
        for i in range(2) for j in range(2)
    )

def test_spinor_lift_composition_has_no_reset_at_piecewise_path_boundaries():
    # Q is an arbitrary finite sequence of noncommuting spatial rotations.
    q_steps = ((0.37, 0.0, 0.0), (0.0, -0.21, 0.0), (0.0, 0.0, 0.44))
    axis = (math.sqrt(3.0)/2.0, 0.0, 0.5)
    full_spin = tuple(2.0*math.pi*v for v in axis)
    chronological = (
        *q_steps,
        full_spin,                         # point-mode 2*pi loop P
        *tuple(tuple(-v for v in step) for step in reversed(q_steps)),
    )
    # The return path is Q^{-1}; switching boundaries introduce no reset.
    lifted = compose_lifts(
        *(su2_from_rotation_vector(step) for step in chronological)
    )
    negative_identity = ((-1.0+0.0j, 0.0j), (0.0j, -1.0+0.0j))
    assert all(
        abs(lifted[i][j]-negative_identity[i][j]) < 3e-14
        for i in range(2) for j in range(2)
    )


def test_su2_lift_of_two_pi_loop_is_invariant_under_time_partition():
    axis = (0.2, -0.3, math.sqrt(0.87))
    for pieces in (1, 2, 3, 7, 16, 101):
        increments = tuple(
            tuple((2.0*math.pi/pieces)*v for v in axis)
            for _ in range(pieces)
        )
        lifted = compose_lifts(
            *(su2_from_rotation_vector(step) for step in increments)
        )
        assert lifted[0][0].real == pytest.approx(-1.0, abs=2e-13)
        assert lifted[1][1].real == pytest.approx(-1.0, abs=2e-13)
        assert abs(lifted[0][1]) < 2e-13
        assert abs(lifted[1][0]) < 2e-13

def test_strict_point_mode_integer_fiber_winding_exceeds_spinor_parity():
    # Set the world plane normal equal to q*, with initial R=I, so q=R^T n
    # stays fixed under rotations about n. The entire path is strict C1 point mode.
    q = (math.sqrt(3.0)/2.0, 0.0, 0.5)
    assert _delta(q) < 0.0
    axis = q
    a = math.hypot(q[0], q[1])
    support_point = (-q[0]/a, -0.5-q[1]/a, 0.0)
    identity_rotation = (1.0, 0.0, 0.0, 0.0, 1.0, 0.0, 0.0, 0.0, 1.0)
    identity = ((1.0+0.0j, 0.0j), (0.0j, 1.0+0.0j))
    negative_identity = ((-1.0+0.0j, 0.0j), (0.0j, -1.0+0.0j))
    lifts = {}

    for turns in (1, 3, 5, 2, 4):
        lift = su2_from_rotation_vector(
            tuple(2.0*math.pi*turns*v for v in axis)
        )
        lifts[turns] = lift
        expected = negative_identity if turns % 2 else identity
        assert all(
            abs(lift[i][j]-expected[i][j]) < 2e-13
            for i in range(2) for j in range(2)
        )
        final_rotation = _rotation_about_axis(axis, 2.0*math.pi*turns)
        flattened = tuple(value for row in final_rotation for value in row)
        assert flattened == pytest.approx(identity_rotation, abs=2e-13)

        # Independently integrate the point no-slip translation law for k=1,3.
        if turns in (1, 3):
            steps = 4000
            dtheta = 2.0*math.pi/steps
            displacement = [0.0, 0.0, 0.0]
            for j in range(steps):
                theta = (j+0.5)*dtheta
                rotation = _rotation_about_axis(axis, turns*theta)
                rb = tuple(
                    sum(rotation[i][m]*support_point[m] for m in range(3))
                    for i in range(3)
                )
                velocity_per_angle = tuple(
                    -turns*v for v in _cross(axis, rb)
                )
                for i in range(3):
                    displacement[i] += velocity_per_angle[i]*dtheta
            assert displacement == pytest.approx((0.0, 0.0, 0.0), abs=3e-12)

    # k=1 and k=3 are endpoint- and spinor-identical, but have distinct
    # integer winding in the strict point-mode SO(2) fibre.
    assert all(
        abs(lifts[1][i][j]-lifts[3][i][j]) < 2e-13
        for i in range(2) for j in range(2)
    )

