import math
import pytest

from sabnam.geometry import contact_geometry, mat_vec, norm
from sabnam.rolling import classify_oloid_contact_face, oloid_rolling_constraint


def _matmul(a, b):
    bt = tuple(zip(*b))
    return tuple(tuple(sum(x*y for x, y in zip(row, col)) for col in bt) for row in a)


def _rz(angle):
    c, s = math.cos(angle), math.sin(angle)
    return ((c, -s, 0.0), (s, c, 0.0), (0.0, 0.0, 1.0))


def _ry(angle):
    c, s = math.cos(angle), math.sin(angle)
    return ((c, 0.0, s), (0.0, 1.0, 0.0), (-s, 0.0, c))


def _contact_translation(rotation, normal=(0.0, 0.0, 1.0)):
    gap = contact_geometry(rotation, (0.0, 0.0, 0.0), normal).gap
    nn = norm(normal)
    return tuple(-gap*x/nn for x in normal)


def test_world_rotation_covariance_of_segment_contact_path_law():
    rotation = _ry(-math.pi/4)
    translation = _contact_translation(rotation)
    face = classify_oloid_contact_face(rotation, translation)
    assert face.kind == "segment"
    b0, b1 = face.body_generators
    d_body = tuple(b1[i]-b0[i] for i in range(3))
    d_world = mat_vec(rotation, d_body)
    omega = tuple(2.0*x/norm(d_world) for x in d_world)
    base = oloid_rolling_constraint(omega, rotation, translation)

    world_rotation = _matmul(_rz(0.73), _ry(0.41))
    rotated_pose = _matmul(world_rotation, rotation)
    rotated_translation = mat_vec(world_rotation, translation)
    rotated_normal = mat_vec(world_rotation, (0.0, 0.0, 1.0))
    rotated_omega = mat_vec(world_rotation, omega)
    transformed = oloid_rolling_constraint(
        rotated_omega, rotated_pose, rotated_translation,
        plane_normal=rotated_normal,
    )

    assert transformed.contact_face.kind == base.contact_face.kind
    assert transformed.spatial_linear_velocity == pytest.approx(
        mat_vec(world_rotation, base.spatial_linear_velocity), abs=2e-8
    )
    assert transformed.translation_derivative == pytest.approx(
        mat_vec(world_rotation, base.translation_derivative), abs=2e-8
    )
    actual_rotation_derivative = tuple(
        value for row in transformed.rotation_derivative for value in row
    )
    expected_rotation_derivative = tuple(
        value for row in _matmul(world_rotation, base.rotation_derivative) for value in row
    )
    assert actual_rotation_derivative == pytest.approx(
        expected_rotation_derivative, abs=2e-8
    )


def test_point_and_segment_modes_are_separated_by_support_tie():
    point_rotation = ((1.0, 0.0, 0.0), (0.0, 1.0, 0.0), (0.0, 0.0, 1.0))
    point_translation = _contact_translation(point_rotation)
    point_face = classify_oloid_contact_face(point_rotation, point_translation)
    assert point_face.kind == "point"

    tie_rotation = _ry(-math.pi/4)
    tie_translation = _contact_translation(tie_rotation)
    tie_face = classify_oloid_contact_face(tie_rotation, tie_translation)
    assert tie_face.kind == "segment"
    assert tie_face.segment_length == pytest.approx(math.sqrt(3.0), abs=2e-10)


def test_segment_transition_compatibility_requires_tangent_twist():
    rotation = _ry(-math.pi/4)
    translation = _contact_translation(rotation)
    face = classify_oloid_contact_face(rotation, translation)
    b0, b1 = face.body_generators
    direction = mat_vec(rotation, tuple(b1[i]-b0[i] for i in range(3)))
    admissible = tuple(x/norm(direction) for x in direction)
    result = oloid_rolling_constraint(admissible, rotation, translation)
    assert result.contact_face.kind == "segment"
    with pytest.raises(ValueError, match="incompatible"):
        oloid_rolling_constraint((0.0, 1.0, 0.0), rotation, translation)
