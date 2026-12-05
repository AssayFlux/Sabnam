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
    assert result.normal_impulses == pytest.approx((1.5e-12,), rel=1e-10)
    assert result.state_after.linear_velocity[2] == pytest.approx(1.0)
    assert result.postimpact_normal_speeds == pytest.approx((1.0,))
