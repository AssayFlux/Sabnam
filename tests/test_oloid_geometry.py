import pytest
from sabnam.geometry import (contact_geometry, no_slip_linear_velocity, no_slip_residual, oloid_support_minimum)

IDENTITY = ((1.,0.,0.), (0.,1.,0.), (0.,0.,1.))

def test_support_is_homogeneous_for_positive_scaling():
    q = (0.3,-0.7,1.2)
    a, b = oloid_support_minimum(q), oloid_support_minimum(tuple(4*x for x in q))
    assert b.minimum == pytest.approx(4*a.minimum)

def test_origin_in_body_implies_support_minimum_nonpositive():
    assert oloid_support_minimum((1.,0.,0.)).minimum <= 1e-12

def test_identity_pose_contact_gap():
    # The minimum z-coordinate of the standard oloid is -1.
    result = contact_geometry(IDENTITY, (0.,0.,1.))
    assert result.gap == pytest.approx(0.)
    assert result.in_contact

def test_translation_changes_gap_linearly():
    a = contact_geometry(IDENTITY, (0.,0.,1.))
    b = contact_geometry(IDENTITY, (0.,0.,2.))
    assert b.gap-a.gap == pytest.approx(1.)

def test_no_slip_residual():
    assert no_slip_residual((0,0,2), (0,-2,0), (1,0,0)) == pytest.approx((0,0,0))

def test_support_degeneracy_is_reported():
    assert oloid_support_minimum((0.,0.,0.)).degenerate

def test_single_contact_solves_translation_for_no_slip():
    v = no_slip_linear_velocity((0,0,2), ((1,0,0),))
    assert v == pytest.approx((0,-2,0))

def test_multiple_contacts_reject_incompatible_twist():
    with pytest.raises(ValueError):
        no_slip_linear_velocity((0,0,1), ((1,0,0), (0,1,0)))

def test_contact_geometry_rejects_non_rotation_matrix():
    bad = ((2.,0.,0.), (0.,1.,0.), (0.,0.,1.))
    with pytest.raises(ValueError):
        contact_geometry(bad, (0.,0.,1.))

def test_oloid_contact_pose_derives_no_slip_translation():
    from sabnam.geometry import oloid_no_slip_linear_velocity
    velocity = oloid_no_slip_linear_velocity(
        (0,0,2), IDENTITY, (0,0,1)
    )
    assert velocity == pytest.approx((1,0,0))

def test_oloid_no_slip_requires_actual_contact():
    from sabnam.geometry import oloid_no_slip_linear_velocity
    with pytest.raises(ValueError):
        oloid_no_slip_linear_velocity((0,0,1), IDENTITY, (0,0,3))

def test_oloid_rolling_kinematics_enforces_contact_velocity():
    from sabnam.geometry import oloid_rolling_kinematics
    result = oloid_rolling_kinematics((0,0,2), IDENTITY, (0,0,1))
    assert result.spatial_linear_velocity == pytest.approx((1,0,0))
    assert result.translation_derivative == pytest.approx((1,0,0))
    x = result.world_contact_generators[0]
    assert no_slip_residual(result.angular_velocity,
                            result.spatial_linear_velocity, x) == pytest.approx((0,0,0))

def test_oloid_rolling_kinematics_rejects_noncontact_pose():
    from sabnam.geometry import oloid_rolling_kinematics
    with pytest.raises(ValueError):
        oloid_rolling_kinematics((0,0,1), IDENTITY, (0,0,2))



def test_published_contact_parameterization_has_constant_segment_length():
    import math
    from sabnam.rolling import oloid_contact_parameterization
    for theta in (-2.0,-1.0,-0.2,0.0,0.7,1.8,2.0):
        value=oloid_contact_parameterization(theta,0.37)
        assert value.separation == pytest.approx(math.sqrt(3)*0.37,rel=2e-12)
        delta=tuple(value.contact_2[i]-value.contact_1[i] for i in range(3))
        assert math.sqrt(sum(x*x for x in delta)) == pytest.approx(value.separation)


def test_published_ground_contact_curves_match_their_analytic_relations():
    import math
    from sabnam.rolling import oloid_contact_trajectories
    radius=0.37
    for theta in (-1.8,-1.1,-0.4,0.2,0.9,1.6):
        h=2e-6
        center=oloid_contact_trajectories(theta,radius)
        before=oloid_contact_trajectories(theta-h,radius)
        after=oloid_contact_trajectories(theta+h,radius)
        da=tuple((after.point_a[i]-before.point_a[i])/(2*h) for i in range(2))
        half=theta/2
        root=math.sqrt(1+2*math.cos(theta))
        a1=math.asin(2*math.sin(half)/math.sqrt(3))
        a2=math.asin(math.sin(half)/(math.sqrt(3)*math.cos(half)))
        alpha=2*a1-a2
        gamma=math.atan2(root,math.sin(half))
        assert da == pytest.approx((radius*math.cos(alpha),radius*math.sin(alpha)),rel=2e-7,abs=2e-8)
        expected_delta=(math.sqrt(3)*radius*math.cos(alpha+gamma),
                        math.sqrt(3)*radius*math.sin(alpha+gamma))
        observed_delta=(center.point_b[0]-center.point_a[0],
                        center.point_b[1]-center.point_a[1])
        assert observed_delta == pytest.approx(expected_delta,rel=2e-12,abs=2e-12)
        assert center.separation == pytest.approx(math.sqrt(3)*radius,rel=2e-12)


@pytest.mark.parametrize("scale", [1e-15, 1.0, 1e15])
def test_support_face_classification_is_invariant_under_direction_scaling(scale):
    # q=e_x exposes a point on the first generating circle. An absolute
    # tolerance incorrectly classified the same direction as a two-circle
    # tie when its magnitude was below the default 1e-12 threshold.
    q = (scale, 0.0, 0.0)
    result = oloid_support_minimum(q)
    assert result.active_circles == (1,)
    assert not result.degenerate
    assert len(result.minimizers) == 1
    assert result.minimizers[0] == pytest.approx((-1.0, -0.5, 0.0))
    assert result.minimum == pytest.approx(-scale)


def test_support_face_degeneracy_is_scale_invariant_for_zero_projection():
    for scale in (1e-15, 1.0, 1e15):
        result = oloid_support_minimum((0.0, 0.0, scale))
        assert result.active_circles == (2,)
        assert not result.degenerate
        assert len(result.minimizers) == 1
        assert result.minimum == pytest.approx(-scale)


def test_rolling_kinematics_is_covariant_under_rigid_world_frame_changes():
    import math
    import random
    from sabnam.geometry import cross, mat_vec, oloid_rolling_kinematics

    def axis_rotation(axis, angle):
        length = math.sqrt(sum(x*x for x in axis))
        x, y, z = (value/length for value in axis)
        c, s, one_c = math.cos(angle), math.sin(angle), 1.0-math.cos(angle)
        return (
            (c+x*x*one_c, x*y*one_c-z*s, x*z*one_c+y*s),
            (y*x*one_c+z*s, c+y*y*one_c, y*z*one_c-x*s),
            (z*x*one_c-y*s, z*y*one_c+x*s, c+z*z*one_c),
        )

    def transpose(matrix):
        return tuple(tuple(matrix[j][i] for j in range(3)) for i in range(3))

    def matmul(left, right):
        right_t = transpose(right)
        return tuple(
            tuple(sum(left[i][k]*right_t[j][k] for k in range(3))
                  for j in range(3))
            for i in range(3)
        )

    rng = random.Random(20261208)
    p = (0.0, 0.0, 1.0)
    for _ in range(30):
        q = axis_rotation(
            (rng.uniform(-1, 1), rng.uniform(-1, 1), rng.uniform(-1, 1)),
            rng.uniform(-math.pi, math.pi),
        )
        normal = mat_vec(q, (0.0, 0.0, 1.0))
        raw_shift = (rng.uniform(-1, 1), rng.uniform(-1, 1), rng.uniform(-1, 1))
        normal_component = sum(raw_shift[i]*normal[i] for i in range(3))
        shift = tuple(raw_shift[i]-normal_component*normal[i] for i in range(3))
        omega = (rng.uniform(-2, 2), rng.uniform(-2, 2), rng.uniform(-2, 2))
        base = oloid_rolling_kinematics(omega, IDENTITY, p)
        omega_world = mat_vec(q, omega)
        shifted_position = tuple(mat_vec(q, p)[i]+shift[i] for i in range(3))
        transformed = oloid_rolling_kinematics(
            omega_world, q, shifted_position, normal
        )

        expected_spatial_v = tuple(
            mat_vec(q, base.spatial_linear_velocity)[i]
            - cross(omega_world, shift)[i] for i in range(3)
        )
        expected_translation_rate = mat_vec(q, base.translation_derivative)
        expected_rotation_rate = matmul(q, base.rotation_derivative)
        assert transformed.spatial_linear_velocity == pytest.approx(
            expected_spatial_v, abs=2e-9
        )
        assert transformed.translation_derivative == pytest.approx(
            expected_translation_rate, abs=2e-9
        )
        for actual_row, expected_row in zip(
            transformed.rotation_derivative, expected_rotation_rate
        ):
            assert actual_row == pytest.approx(expected_row, abs=2e-9)
        for actual, original in zip(
            transformed.world_contact_generators, base.world_contact_generators
        ):
            expected = tuple(mat_vec(q, original)[i]+shift[i] for i in range(3))
            assert actual == pytest.approx(expected, abs=2e-9)
