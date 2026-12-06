import pytest

from sabnam.compliant_contact import RigidBodyState
from sabnam.rigid_impact import ImpactContact, resolve_frictionless_simultaneous_impact

I3 = ((1.,0.,0.), (0.,1.,0.), (0.,0.,1.))
Q = (1.,0.,0.,0.)


def test_single_central_impact_obeys_newton_restitution():
    initial = RigidBodyState((0,0,0), Q, (0,0,-2), (0,0,0))
    result = resolve_frictionless_simultaneous_impact(
        initial, mass=2, inertia_body=I3,
        contacts=[ImpactContact((0,0,0), (0,0,1))], restitution=0.5,
    )
    assert result.normal_impulses == pytest.approx((6.0,))
    assert result.state_after.linear_velocity == pytest.approx((0,0,1))
    assert result.postimpact_normal_speeds == pytest.approx((1.0,))
    assert result.kinetic_energy_after == pytest.approx(1.0)
    assert result.kinetic_energy_after <= result.kinetic_energy_before


def test_simultaneous_orthogonal_impacts_satisfy_complementarity():
    initial = RigidBodyState((0,0,0), Q, (-1,-2,0), (0,0,0))
    result = resolve_frictionless_simultaneous_impact(
        initial, mass=1, inertia_body=I3,
        contacts=[ImpactContact((0,0,0), (1,0,0)),
                  ImpactContact((0,0,0), (0,1,0))],
        restitution=0,
    )
    assert result.normal_impulses == pytest.approx((1,2))
    assert result.postimpact_normal_speeds == pytest.approx((0,0), abs=1e-12)
    assert result.state_after.linear_velocity == pytest.approx((0,0,0))
    assert result.kinetic_energy_after == pytest.approx(0)


def test_redundant_contact_selection_is_deterministic_and_feasible():
    initial = RigidBodyState((0,0,0), Q, (0,0,-1), (0,0,0))
    contacts = [ImpactContact((0,0,0), (0,0,1)),
                ImpactContact((0,0,0), (0,0,2))]
    result = resolve_frictionless_simultaneous_impact(
        initial, mass=1, inertia_body=I3, contacts=contacts, restitution=0,
    )
    assert result.normal_impulses == pytest.approx((1,0))
    assert result.postimpact_normal_speeds == pytest.approx((0,0), abs=1e-12)
    assert result.active_contacts == (0,)


def test_impact_rejects_invalid_restitution_and_contact_set():
    initial = RigidBodyState((0,0,0), Q, (0,0,-1), (0,0,0))
    with pytest.raises(ValueError):
        resolve_frictionless_simultaneous_impact(
            initial, mass=1, inertia_body=I3,
            contacts=[ImpactContact((0,0,0), (0,0,1))], restitution=1.1,
        )
    with pytest.raises(ValueError):
        resolve_frictionless_simultaneous_impact(
            initial, mass=1, inertia_body=I3, contacts=[],
        )

def test_off_centre_impact_updates_rotation_consistently():
    initial = RigidBodyState((0,0,0), Q, (0,-1,0), (0,0,0))
    result = resolve_frictionless_simultaneous_impact(
        initial, mass=1, inertia_body=I3,
        contacts=[ImpactContact((1,0,0), (0,1,0))], restitution=0,
    )
    assert result.normal_impulses == pytest.approx((0.5,))
    assert result.state_after.linear_velocity == pytest.approx((0,-0.5,0))
    assert result.state_after.angular_velocity_body == pytest.approx((0,0,0.5))
    assert result.postimpact_normal_speeds == pytest.approx((0,), abs=1e-12)
    assert result.kinetic_energy_after == pytest.approx(0.25)


def test_impact_solver_is_scale_consistent_for_small_mass():
    initial = RigidBodyState((0, 0, 0), Q, (0, 0, -2), (0, 0, 0))
    result = resolve_frictionless_simultaneous_impact(
        initial, mass=1e-12, inertia_body=I3,
        contacts=[ImpactContact((0, 0, 0), (0, 0, 1))], restitution=0.5,
    )
    assert result.normal_impulses == pytest.approx((3.0e-12,), rel=1e-10)
    assert result.state_after.linear_velocity[2] == pytest.approx(1.0)
    assert result.postimpact_normal_speeds == pytest.approx((1.0,))


def test_single_contact_matches_randomized_effective_mass_oracle():
    import math
    import random

    rng = random.Random(20261205)
    restitution = 0.37
    for _ in range(40):
        mass = 0.2 + 4.0 * rng.random()
        diagonal = tuple(0.3 + 2.0 * rng.random() for _ in range(3))
        inertia = ((diagonal[0], 0.0, 0.0),
                   (0.0, diagonal[1], 0.0),
                   (0.0, 0.0, diagonal[2]))
        point = tuple(2.0 * rng.random() - 1.0 for _ in range(3))
        raw = tuple(2.0 * rng.random() - 1.0 for _ in range(3))
        length = math.sqrt(sum(x*x for x in raw))
        normal = tuple(x/length for x in raw)
        omega = tuple(2.0 * rng.random() - 1.0 for _ in range(3))
        angular_velocity_at_contact = (
            omega[1]*point[2] - omega[2]*point[1],
            omega[2]*point[0] - omega[0]*point[2],
            omega[0]*point[1] - omega[1]*point[0],
        )
        angular_row = (
            point[1]*normal[2] - point[2]*normal[1],
            point[2]*normal[0] - point[0]*normal[2],
            point[0]*normal[1] - point[1]*normal[0],
        )
        # Construct a translational velocity with exactly -0.25 normal speed.
        velocity = tuple(
            -0.25*normal[i] - angular_velocity_at_contact[i]
            for i in range(3)
        )
        inverse_effective_mass = 1.0/mass + sum(
            angular_row[i]**2/diagonal[i] for i in range(3)
        )
        expected = (1.0 + restitution)*0.25/inverse_effective_mass
        state = RigidBodyState((0, 0, 0), Q, velocity, omega)
        result = resolve_frictionless_simultaneous_impact(
            state, mass=mass, inertia_body=inertia,
            contacts=[ImpactContact(point, normal)], restitution=restitution,
        )
        assert result.normal_impulses[0] == pytest.approx(expected, rel=2e-10, abs=2e-12)
        assert result.postimpact_normal_speeds[0] == pytest.approx(0.25*restitution, abs=2e-10)
        assert result.normal_impulses[0] >= 0.0
        assert result.kinetic_energy_after <= result.kinetic_energy_before + 1e-9


def test_impact_is_covariant_under_mass_inertia_scaling():
    state = RigidBodyState((0, 0, 0), Q, (0, -1, 0), (0, 0, 0))
    contacts = [ImpactContact((1, 0, 0), (0, 1, 0))]
    base = resolve_frictionless_simultaneous_impact(
        state, mass=1.0, inertia_body=I3, contacts=contacts, restitution=0.2,
    )
    for factor in (1e-9, 1e-6, 1.0, 1e6, 1e9):
        inertia = tuple(tuple(factor*x for x in row) for row in I3)
        scaled = resolve_frictionless_simultaneous_impact(
            state, mass=factor, inertia_body=inertia,
            contacts=contacts, restitution=0.2,
        )
        assert tuple(x/factor for x in scaled.normal_impulses) == pytest.approx(
            base.normal_impulses, rel=2e-9, abs=2e-12,
        )
        assert scaled.state_after.linear_velocity == pytest.approx(base.state_after.linear_velocity, abs=2e-9)
        assert scaled.state_after.angular_velocity_body == pytest.approx(
            base.state_after.angular_velocity_body, abs=2e-9,
        )


def test_impact_solver_preserves_relative_tolerance_at_tiny_speeds():
    initial = RigidBodyState((0, 0, 0), Q, (0, 0, -1e-12), (0, 0, 0))
    result = resolve_frictionless_simultaneous_impact(
        initial, mass=1e-6, inertia_body=I3,
        contacts=[ImpactContact((0, 0, 0), (0, 0, 1))],
        restitution=0.5,
    )
    assert result.normal_impulses == pytest.approx((1.5e-18,), rel=1e-10)
    assert result.state_after.linear_velocity[2] == pytest.approx(5e-13, rel=1e-10)
    assert result.kinetic_energy_after <= result.kinetic_energy_before


def test_impact_energy_guard_is_relative_at_tiny_energy(monkeypatch):
    import sabnam.rigid_impact as impact

    values = iter((1e-24, 2e-24))
    monkeypatch.setattr(impact, "_energy", lambda *args: next(values))
    initial = RigidBodyState((0, 0, 0), Q, (0, 0, -1e-12), (0, 0, 0))
    with pytest.raises(RuntimeError, match="non-increase of kinetic energy"):
        resolve_frictionless_simultaneous_impact(
            initial, mass=1e-6, inertia_body=I3,
            contacts=[ImpactContact((0, 0, 0), (0, 0, 1))],
            restitution=0.5,
        )


def test_randomized_orthogonal_multi_contact_impact_matches_closed_form_oracle():
    import random

    rng = random.Random(20261206)
    normals = ((1., 0., 0.), (0., 1., 0.), (0., 0., 1.))
    for _ in range(40):
        mass = 0.1 + 5.0*rng.random()
        restitution = rng.random()
        velocity = tuple((2.0*rng.random()-1.0) for _ in range(3))
        # Include only approaching axes; all contacts act at the COM, so W is
        # diagonal and the exact multi-contact oracle is componentwise.
        axes = [i for i, value in enumerate(velocity) if value < -1e-8]
        if not axes:
            continue
        contacts = [ImpactContact((0, 0, 0), normals[i]) for i in axes]
        result = resolve_frictionless_simultaneous_impact(
            RigidBodyState((0, 0, 0), Q, velocity, (0, 0, 0)),
            mass=mass, inertia_body=I3, contacts=contacts,
            restitution=restitution,
        )
        expected = tuple(-(1.0+restitution)*mass*velocity[i] for i in axes)
        assert result.normal_impulses == pytest.approx(expected, rel=2e-10, abs=1e-14)
        for i, axis in enumerate(axes):
            assert result.postimpact_normal_speeds[i] == pytest.approx(
                -restitution*velocity[axis], rel=2e-10, abs=1e-13,
            )
            assert result.normal_impulses[i] >= 0.0
        assert result.kinetic_energy_after <= result.kinetic_energy_before + (
            1e-9*result.kinetic_energy_before
        )


def test_nearly_redundant_contacts_have_deterministic_feasible_solution():
    import math

    epsilon = 1e-7
    normal_a = (0.0, 0.0, 1.0)
    normal_b = (epsilon, 0.0, math.sqrt(1.0-epsilon*epsilon))
    initial = RigidBodyState((0, 0, 0), Q, (0, 0, -1), (0, 0, 0))
    contacts = [ImpactContact((0, 0, 0), normal_a),
                ImpactContact((0, 0, 0), normal_b)]
    first = resolve_frictionless_simultaneous_impact(
        initial, mass=1, inertia_body=I3, contacts=contacts, restitution=0,
    )
    second = resolve_frictionless_simultaneous_impact(
        initial, mass=1, inertia_body=I3, contacts=contacts, restitution=0,
    )
    assert first.normal_impulses == second.normal_impulses
    assert first.active_contacts == second.active_contacts
    assert all(value >= -1e-10 for value in first.postimpact_normal_speeds)
    assert all(value >= 0.0 for value in first.normal_impulses)


def test_two_contact_nonorthogonal_impact_matches_closed_form_lcp_oracle():
    import math
    import random

    rng = random.Random(20261207)
    for _ in range(50):
        angle = 0.2 + 1.2*rng.random()
        cosine, sine = math.cos(angle), math.sin(angle)
        normals = ((1.0, 0.0, 0.0), (cosine, sine, 0.0))
        mass = 0.1 + 3.0*rng.random()
        approach = 0.1 + 2.0*rng.random()
        restitution = rng.random()
        velocity = tuple(-approach*(normals[0][i]+normals[1][i]) for i in range(3))
        result = resolve_frictionless_simultaneous_impact(
            RigidBodyState((0, 0, 0), Q, velocity, (0, 0, 0)),
            mass=mass, inertia_body=I3,
            contacts=[ImpactContact((0, 0, 0), normals[0]),
                      ImpactContact((0, 0, 0), normals[1])],
            restitution=restitution,
        )
        # For COM contacts W=(1/m)[[1,c],[c,1]] and the chosen
        # symmetric approach vector, the exact solution is lambda_i=m(1+e)s.
        expected_impulse = mass*(1.0+restitution)*approach
        assert result.normal_impulses == pytest.approx(
            (expected_impulse, expected_impulse), rel=2e-9, abs=2e-12,
        )
        assert result.postimpact_normal_speeds == pytest.approx(
            (restitution*approach*(1.0+cosine),)*2, rel=2e-9, abs=2e-12,
        )
        assert result.kinetic_energy_after <= result.kinetic_energy_before*(1+1e-9)


def test_large_separating_speed_does_not_mask_small_approaching_contact():
    initial = RigidBodyState((0, 0, 0), Q, (0, 0, -1e-12), (0, 0, 0))
    # A second contact normal is reversed and therefore separating at speed 1e12.
    contacts = [ImpactContact((0, 0, 0), (0, 0, 1)),
                ImpactContact((0, 0, 0), (0, 0, -1))]
    result = resolve_frictionless_simultaneous_impact(
        initial, mass=1.0, inertia_body=I3, contacts=contacts, restitution=0.5,
    )
    assert result.normal_impulses[0] == pytest.approx(1.5e-12, rel=1e-10)
    assert result.normal_impulses[1] == pytest.approx(0.0, abs=0.0)
