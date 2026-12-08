import math
import pytest

from sabnam.compliant_contact import ContactParameters, RigidBodyState
from sabnam.integration import (
    compliant_contact_refinement_study,
    integrate_compliant_contacts_adaptive,
)

I3 = ((1.0, 0.0, 0.0), (0.0, 1.0, 0.0), (0.0, 0.0, 1.0))
P = ContactParameters(1000.0, 12.0, 0.2, 0.02, 0.001)
Q = (1.0, 0.0, 0.0, 0.0)


def test_adaptive_free_fall_matches_analytic_solution():
    initial = RigidBodyState((0, 0, 10), Q, (0, 0, 0), (0, 0, 0))
    result = integrate_compliant_contacts_adaptive(
        initial, mass=1, inertia_body=I3, body_contact_points=[(0, 0, 0)],
        support_planes=[((0, 0, 1), 0)], parameters=P, duration=0.5,
        absolute_tolerance=1e-11, relative_tolerance=1e-9,
    )
    final = result.trajectory.frames[-1].state
    assert final.position[2] == pytest.approx(10 - 0.5*9.81*0.5**2, abs=2e-9)
    assert final.linear_velocity[2] == pytest.approx(-9.81*0.5, abs=2e-9)
    assert result.statistics.accepted_steps > 0
    assert result.statistics.smallest_step > 0


def test_adaptive_solver_rejects_bad_tolerances_and_step_bounds():
    initial = RigidBodyState((0, 0, 1), Q, (0, 0, 0), (0, 0, 0))
    args = dict(mass=1, inertia_body=I3, body_contact_points=[(0, 0, 0)],
                support_planes=[((0, 0, 1), 0)], parameters=P, duration=0.1)
    with pytest.raises(ValueError):
        integrate_compliant_contacts_adaptive(initial, absolute_tolerance=0, **args)
    with pytest.raises(ValueError):
        integrate_compliant_contacts_adaptive(initial, minimum_step=1, maximum_step=0.1, **args)


def test_adaptive_contact_run_preserves_unit_quaternion():
    initial = RigidBodyState((0, 0, -0.005), Q, (0.1, 0, 0), (0, 0.2, 0))
    result = integrate_compliant_contacts_adaptive(
        initial, mass=1, inertia_body=I3, body_contact_points=[(0, 0, 0)],
        support_planes=[((0, 0, 1), 0)], parameters=P, duration=0.02,
        initial_step=1e-4, absolute_tolerance=1e-8, relative_tolerance=1e-6,
    )
    for frame in result.trajectory.frames:
        assert math.sqrt(sum(x*x for x in frame.state.orientation)) == pytest.approx(1, abs=1e-12)
        assert all(math.isfinite(x) for x in frame.state.position)


def test_refinement_study_recovers_fourth_order_on_free_fall():
    initial = RigidBodyState((0, 0, 10), Q, (0, 0, 0), (0, 0, 1))
    result = compliant_contact_refinement_study(
        initial, mass=1, inertia_body=I3, body_contact_points=[(0, 0, 0)],
        support_planes=[((0, 0, 1), 0)], parameters=P, duration=1.0, steps=2,
        gravity_world=(0, 0, 0),
    )
    assert result.coarse_to_fine_error >= result.fine_to_reference_error
    assert result.estimated_order > 3.0


def test_refinement_study_materializes_one_shot_iterables():
    initial = RigidBodyState((0, 0, 10), Q, (0, 0, 0), (0, 0, 1))
    result = compliant_contact_refinement_study(
        initial, mass=1, inertia_body=(row for row in I3),
        body_contact_points=(point for point in [(0, 0, 0)]),
        support_planes=(plane for plane in [((0, 0, 1), 0)]),
        parameters=P, duration=0.2, steps=2, gravity_world=(x for x in (0, 0, 0)),
    )
    assert result.coarse_to_fine_error >= result.fine_to_reference_error


def test_quaternion_sign_equivalence_has_zero_rotation_error():
    from sabnam.integration import _quaternion_distance, _final_state_error
    a = RigidBodyState((1, 2, 3), (1, 0, 0, 0), (0, 0, 0), (0, 0, 0))
    b = RigidBodyState((1, 2, 3), (-1, 0, 0, 0), (0, 0, 0), (0, 0, 0))
    assert _quaternion_distance(a.orientation, b.orientation) == pytest.approx(0.0)
    assert _final_state_error(a, b) == pytest.approx(0.0)


def test_scaled_error_treats_quaternion_antipodes_as_identical():
    from sabnam.integration import _scaled_error
    a = RigidBodyState((0, 0, 0), (1, 0, 0, 0), (0, 0, 0), (0, 0, 0))
    b = RigidBodyState((0, 0, 0), (-1, 0, 0, 0), (0, 0, 0), (0, 0, 0))
    assert _scaled_error(a, b, 1e-9, 1e-7) == pytest.approx(0.0)


def test_adaptive_integrator_fails_fast_at_minimum_step(monkeypatch):
    import sabnam.integration as integration

    initial = RigidBodyState((0, 0, 1), Q, (0, 0, 0), (0, 0, 0))
    monkeypatch.setattr(integration, "_scaled_error", lambda *args: 2.0)
    with pytest.raises(RuntimeError, match="cannot be met at minimum_step"):
        integrate_compliant_contacts_adaptive(
            initial, mass=1, inertia_body=I3,
            body_contact_points=[(0, 0, 0)],
            support_planes=[((0, 0, 1), 0)], parameters=P,
            duration=0.01, initial_step=0.01, minimum_step=0.01,
            maximum_step=0.01, absolute_tolerance=1e-12,
            relative_tolerance=1e-12,
        )


def test_adaptive_contact_matches_stiff_linear_spring_reference():
    from sabnam.compliant_contact import ContactParameters

    mass = 1.0
    stiffness = 1e6
    duration = 1e-4
    omega = math.sqrt(stiffness/mass)
    z0 = -1e-3
    initial = RigidBodyState((0, 0, z0), Q, (0, 0, 0), (0, 0, 0))
    parameters = ContactParameters(stiffness, 0.0, 0.0, 1e-2, 1e-3)
    result = integrate_compliant_contacts_adaptive(
        initial, mass=mass, inertia_body=I3,
        body_contact_points=[(0, 0, 0)],
        support_planes=[((0, 0, 1), 0)], parameters=parameters,
        duration=duration, initial_step=1e-6, minimum_step=1e-12,
        maximum_step=1e-5, absolute_tolerance=1e-11,
        relative_tolerance=1e-9, gravity_world=(0, 0, 0),
    )
    final = result.trajectory.frames[-1].state
    exact_z = z0*math.cos(omega*duration)
    exact_vz = -z0*omega*math.sin(omega*duration)
    assert final.position[2] == pytest.approx(exact_z, abs=2e-10)
    assert final.linear_velocity[2] == pytest.approx(exact_vz, abs=2e-8)
