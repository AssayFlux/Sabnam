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
