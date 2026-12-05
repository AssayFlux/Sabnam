import math
import pytest
from sabnam.rolling import classify_oloid_contact_face, oloid_rolling_constraint, oloid_contact_parameterization, oloid_contact_trajectories
from sabnam.geometry import contact_geometry, cross, norm, mat_vec

IDENTITY = ((1.,0.,0.), (0.,1.,0.), (0.,0.,1.))

def _ry(theta):
    c, s = math.cos(theta), math.sin(theta)
    return ((c,0.,s),(0.,1.,0.),(-s,0.,c))

def _contact_translation(rotation):
    gap = contact_geometry(rotation, (0.,0.,0.)).gap
    return (0.,0.,-gap)

def test_point_contact_mode_and_constraint():
    face = classify_oloid_contact_face(IDENTITY, (0.,0.,1.))
    assert face.kind == "point"
    result = oloid_rolling_constraint((0.,0.,2.), IDENTITY, (0.,0.,1.))
    assert result.spatial_linear_velocity == pytest.approx((1.,0.,0.))
    assert result.translation_derivative == pytest.approx((1.,0.,0.))

def test_segment_contact_face_is_two_generators():
    rotation = _ry(-math.pi/4)
    p = _contact_translation(rotation)
    face = classify_oloid_contact_face(rotation, p)
    assert face.kind == "segment"
    assert len(face.body_generators) == 2
    assert face.segment_length == pytest.approx(math.sqrt(3.))

def test_segment_length_is_sqrt_three_for_nonzero_qy_tie():
    # R_x(pi/6)^T e_z = (0, 1/2, sqrt(3)/2), so r2-r1=q_y
    # with q_y != 0; this checks more than the symmetric q_y=0 case.
    angle = math.pi/6
    c, s = math.cos(angle), math.sin(angle)
    rotation = ((1.,0.,0.), (0.,c,-s), (0.,s,c))
    p = _contact_translation(rotation)
    face = classify_oloid_contact_face(rotation, p)
    assert face.kind == "segment"
    assert face.segment_length == pytest.approx(math.sqrt(3.))

def test_segment_contact_requires_rate_parallel_to_segment():
    rotation = _ry(-math.pi/4)
    p = _contact_translation(rotation)
    face = classify_oloid_contact_face(rotation, p)
    b0, b1 = face.body_generators
    d = mat_vec(rotation, tuple(b1[i]-b0[i] for i in range(3)))
    omega = tuple(3.*x/norm(d) for x in d)
    result = oloid_rolling_constraint(omega, rotation, p)
    assert result.contact_face.kind == "segment"
    assert norm(cross(omega, d)) == pytest.approx(0., abs=1e-8)

def test_segment_contact_rejects_incompatible_rate():
    rotation = _ry(-math.pi/4)
    p = _contact_translation(rotation)
    with pytest.raises(ValueError, match="incompatible"):
        oloid_rolling_constraint((0.,1.,0.), rotation, p)

def test_nonzero_plane_support_direction_never_exposes_whole_circle():
    # With q along z, C1 has a constant support value, but C2 has a
    # strictly smaller value. Thus the exposed face is a point, not C1.
    rotation = _ry(math.pi)
    p = _contact_translation(rotation)
    face = classify_oloid_contact_face(rotation, p)
    assert face.kind == "point"
    assert not face.degenerate

def test_classifier_rejects_noncontact_pose():
    with pytest.raises(ValueError, match="not in contact"):
        classify_oloid_contact_face(IDENTITY, (0.,0.,2.))


@pytest.mark.parametrize("theta", [-2*math.pi/3, -1.1, -0.4, 0.0, 0.7, 1.2, 2*math.pi/3])
def test_published_contact_parameterization_has_constant_separation(theta):
    result = oloid_contact_parameterization(theta)
    assert result.separation == pytest.approx(math.sqrt(3.), abs=1e-10)
    assert -1e-12 <= result.psi <= 2*math.pi/3 + 1e-12

def test_published_contact_parameterization_scales_with_radius():
    result = oloid_contact_parameterization(0.3, radius=2.5)
    assert result.separation == pytest.approx(2.5*math.sqrt(3.))

def test_published_contact_parameterization_rejects_invalid_domain():
    with pytest.raises(ValueError):
        oloid_contact_parameterization(math.pi)
    with pytest.raises(ValueError):
        oloid_contact_parameterization(0., radius=0.)


@pytest.mark.parametrize("theta", [-2.0, -1.2, -0.5, 0.0, 0.5, 1.2, 2.0])
def test_published_ground_contact_trajectories_keep_contact_points_apart_by_sqrt_three(theta):
    result = oloid_contact_trajectories(theta)
    assert result.separation == pytest.approx(math.sqrt(3.), abs=1e-9)
    assert math.dist(result.point_a, result.point_b) == pytest.approx(math.sqrt(3.), abs=1e-9)

def test_published_ground_contact_trajectories_scale_with_radius():
    result = oloid_contact_trajectories(0.4, radius=3.0)
    assert result.separation == pytest.approx(3.0*math.sqrt(3.), abs=1e-9)

def test_published_ground_contact_trajectories_reject_endpoints_and_out_of_range():
    with pytest.raises(ValueError):
        oloid_contact_trajectories(2*math.pi/3)
    with pytest.raises(ValueError):
        oloid_contact_trajectories(-math.pi)


def test_segment_twist_is_tangent_angular_and_normal_linear():
    rotation = _ry(-math.pi/4)
    translation = _contact_translation(rotation)
    face = classify_oloid_contact_face(rotation, translation)
    b0, b1 = face.body_generators
    world0 = tuple(mat_vec(rotation, b0)[i] + translation[i] for i in range(3))
    world1 = tuple(mat_vec(rotation, b1)[i] + translation[i] for i in range(3))
    d = tuple(world1[i]-world0[i] for i in range(3))
    omega = tuple(v/norm(d) for v in d)
    result = oloid_rolling_constraint(omega, rotation, translation)
    # For the horizontal support plane, omega is horizontal and v is vertical.
    assert omega[2] == pytest.approx(0.0, abs=1e-8)
    assert result.spatial_linear_velocity[0] == pytest.approx(0.0, abs=1e-8)
    assert result.spatial_linear_velocity[1] == pytest.approx(0.0, abs=1e-8)
