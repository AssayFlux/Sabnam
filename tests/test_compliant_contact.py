import math
import pytest

from sabnam.compliant_contact import (
    ContactParameters, RigidBodyState, integrate_compliant_contacts,
)

IDENTITY_Q = (1.0, 0.0, 0.0, 0.0)
IDENTITY_I = ((1.0, 0.0, 0.0), (0.0, 1.0, 0.0), (0.0, 0.0, 1.0))
PARAMS = ContactParameters(
    normal_stiffness=1000.0,
    normal_damping=12.0,
    friction_coefficient=0.4,
    slip_regularization_speed=0.02,
    penetration_regularization_length=0.001,
)


def test_free_fall_when_contact_samples_are_separated():
    state = RigidBodyState((0, 0, 10), IDENTITY_Q, (0, 0, 0), (0, 0, 0))
    result = integrate_compliant_contacts(
        state, mass=1, inertia_body=IDENTITY_I,
        body_contact_points=[(0, 0, 0)],
        support_planes=[((0, 0, 1), 0)],
        parameters=PARAMS, duration=0.1, steps=100,
    )
    final = result.frames[-1].state
    assert final.position[2] == pytest.approx(10 - 0.5*9.81*0.1**2, abs=2e-6)
    assert final.linear_velocity[2] == pytest.approx(-0.981, abs=2e-6)
    assert result.frames[0].contacts[0].normal_force == 0


def test_penetration_generates_upward_restoring_force_and_bounded_state():
    state = RigidBodyState((0, 0, -0.01), IDENTITY_Q, (0, 0, 0), (0, 0, 0))
    result = integrate_compliant_contacts(
        state, mass=1, inertia_body=IDENTITY_I,
        body_contact_points=[(0, 0, 0)],
        support_planes=[((0, 0, 1), 0)],
        parameters=PARAMS, duration=0.1, steps=1000,
    )
    assert result.frames[0].contacts[0].normal_force > 0
    assert result.frames[0].contacts[0].force_world[2] > 0
    for frame in result.frames:
        assert all(math.isfinite(x) for x in frame.state.position)
        assert all(math.isfinite(x) for x in frame.state.linear_velocity)
        assert math.sqrt(sum(x*x for x in frame.state.orientation)) == pytest.approx(1, abs=1e-12)


def test_regularized_tangential_friction_opposes_sliding():
    state = RigidBodyState((0, 0, -0.01), IDENTITY_Q, (1, 0, 0), (0, 0, 0))
    result = integrate_compliant_contacts(
        state, mass=1, inertia_body=IDENTITY_I,
        body_contact_points=[(0, 0, 0)],
        support_planes=[((0, 0, 1), 0)],
        parameters=PARAMS, duration=0.001, steps=1,
        gravity_world=(0, 0, 0),
    )
    sample = result.frames[0].contacts[0]
    assert sample.normal_force > 0
    assert sample.force_world[0] < 0
    assert sample.normal_speed == pytest.approx(0)


def test_multiple_planes_and_contact_samples_are_summed():
    state = RigidBodyState((0, 0, -0.01), IDENTITY_Q, (0, 0, 0), (0, 0, 0))
    result = integrate_compliant_contacts(
        state, mass=2, inertia_body=IDENTITY_I,
        body_contact_points=[(-0.5, 0, 0), (0.5, 0, 0)],
        support_planes=[((0, 0, 1), 0), ((0, 0, 1), -0.1)],
        parameters=PARAMS, duration=0.002, steps=2,
    )
    assert len(result.frames[0].contacts) == 4
    assert sum(c.normal_force for c in result.frames[0].contacts) > 0


def test_rejects_invalid_geometry_and_parameters():
    with pytest.raises(ValueError):
        ContactParameters(0, 1, 0.3, 0.01, 0.001)
    with pytest.raises(ValueError):
        integrate_compliant_contacts(
            RigidBodyState((0, 0, 0), IDENTITY_Q, (0, 0, 0), (0, 0, 0)),
            mass=1, inertia_body=IDENTITY_I, body_contact_points=[],
            support_planes=[((0, 0, 1), 0)], parameters=PARAMS,
            duration=0.1, steps=10,
        )
    with pytest.raises(ValueError):
        integrate_compliant_contacts(
            RigidBodyState((0, 0, 0), IDENTITY_Q, (0, 0, 0), (0, 0, 0)),
            mass=1, inertia_body=IDENTITY_I, body_contact_points=[(0, 0, 0)],
            support_planes=[((0, 0, 0), 0)], parameters=PARAMS,
            duration=0.1, steps=10,
        )


def test_zero_penetration_grazing_and_zero_tangential_speed_are_finite():
    touching = RigidBodyState((0, 0, 0), IDENTITY_Q, (0, 0, -1), (0, 0, 0))
    result = integrate_compliant_contacts(
        touching, mass=1, inertia_body=IDENTITY_I,
        body_contact_points=[(0, 0, 0)],
        support_planes=[((0, 0, 1), 0)],
        parameters=PARAMS, duration=0, steps=1, gravity_world=(0, 0, 0),
    )
    sample = result.frames[0].contacts[0]
    assert sample.gap == 0
    assert sample.normal_speed == -1
    assert sample.normal_force == 0
    assert sample.force_world == pytest.approx((0, 0, 0))

    penetrating = RigidBodyState((0, 0, -0.01), IDENTITY_Q, (0, 0, -1), (0, 0, 0))
    result = integrate_compliant_contacts(
        penetrating, mass=1, inertia_body=IDENTITY_I,
        body_contact_points=[(0, 0, 0)],
        support_planes=[((0, 0, 1), 0)],
        parameters=PARAMS, duration=0, steps=1, gravity_world=(0, 0, 0),
    )
    sample = result.frames[0].contacts[0]
    assert sample.normal_force > 0
    assert sample.force_world[:2] == pytest.approx((0, 0), abs=0)
    assert all(math.isfinite(value) for value in sample.force_world)


def test_zero_damping_and_zero_friction_limits_are_admissible():
    parameters = ContactParameters(
        normal_stiffness=500.0,
        normal_damping=0.0,
        friction_coefficient=0.0,
        slip_regularization_speed=0.1,
        penetration_regularization_length=0.01,
    )
    state = RigidBodyState((0, 0, -0.02), IDENTITY_Q, (5, 0, -3), (0, 0, 0))
    result = integrate_compliant_contacts(
        state, mass=1, inertia_body=IDENTITY_I,
        body_contact_points=[(0, 0, 0)],
        support_planes=[((0, 0, 1), 0)],
        parameters=parameters, duration=0, steps=1, gravity_world=(0, 0, 0),
    )
    sample = result.frames[0].contacts[0]
    assert sample.normal_force == pytest.approx(10.0)
    assert sample.force_world == pytest.approx((0, 0, 10.0))


def test_duplicate_sample_plane_pairs_sum_penalty_energy_linearly():
    state = RigidBodyState((0, 0, -0.02), IDENTITY_Q, (0, 0, 0), (0, 0, 0))
    single = integrate_compliant_contacts(
        state, mass=1, inertia_body=IDENTITY_I,
        body_contact_points=[(0, 0, 0)],
        support_planes=[((0, 0, 1), 0)],
        parameters=PARAMS, duration=0, steps=1, gravity_world=(0, 0, 0),
    ).frames[0]
    duplicate = integrate_compliant_contacts(
        state, mass=1, inertia_body=IDENTITY_I,
        body_contact_points=[(0, 0, 0), (0, 0, 0)],
        support_planes=[((0, 0, 1), 0)],
        parameters=PARAMS, duration=0, steps=1, gravity_world=(0, 0, 0),
    ).frames[0]
    assert len(duplicate.contacts) == 2
    assert duplicate.penalty_energy == pytest.approx(2 * single.penalty_energy)


def test_large_finite_penetration_and_spin_keep_contact_force_finite():
    state = RigidBodyState(
        (0, 0, -1000.0), IDENTITY_Q, (0, 0, -1000.0), (0, 0, 1000.0)
    )
    result = integrate_compliant_contacts(
        state, mass=1, inertia_body=IDENTITY_I,
        body_contact_points=[(0.1, 0, 0)],
        support_planes=[((0, 0, 1), 0)],
        parameters=PARAMS, duration=0, steps=1, gravity_world=(0, 0, 0),
    )
    sample = result.frames[0].contacts[0]
    assert sample.normal_force > 0
    assert all(math.isfinite(value) for value in sample.force_world)
    assert math.isfinite(result.frames[0].penalty_energy)
