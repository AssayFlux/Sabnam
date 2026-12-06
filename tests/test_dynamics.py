import math
import pytest

from sabnam.dynamics import (
    contact_wrench, newton_euler_acceleration, sticking_contact_residual,
)


IDENTITY = ((1.0, 0.0, 0.0), (0.0, 1.0, 0.0), (0.0, 0.0, 1.0))


def test_translation_under_gravity_and_applied_force():
    result = newton_euler_acceleration(
        2.0, IDENTITY, IDENTITY, (0, 0, 0), (4, 0, 0),
        gravity_world=(0, 0, -10),
    )
    assert result.linear == pytest.approx((2, 0, -10))
    assert result.angular == pytest.approx((0, 0, 0))


def test_spherical_body_angular_acceleration():
    inertia = ((2, 0, 0), (0, 2, 0), (0, 0, 2))
    result = newton_euler_acceleration(
        1, inertia, IDENTITY, (0, 0, 3), (0, 0, 0), (0, 0, 8),
        gravity_world=(0, 0, 0),
    )
    assert result.angular == pytest.approx((0, 0, 4))


def test_asymmetric_body_includes_gyroscopic_term():
    inertia = ((2, 0, 0), (0, 3, 0), (0, 0, 4))
    result = newton_euler_acceleration(
        1, inertia, IDENTITY, (1, 2, 3), (0, 0, 0),
        gravity_world=(0, 0, 0),
    )
    # I*omega=(2,6,12); omega x I*omega=(6,-6,2).
    assert result.angular == pytest.approx((-3, 2, -0.5))


def test_contact_wrench_sums_force_and_moment_about_com():
    wrench = contact_wrench((0, 0, 0), [
        ((1, 0, 0), (0, 2, 0)),
        ((0, 1, 0), (3, 0, 0)),
    ])
    assert wrench.force == pytest.approx((3, 2, 0))
    assert wrench.torque == pytest.approx((0, 0, 2 - 3))


def test_sticking_contact_velocity_residual():
    residual = sticking_contact_residual(
        (0, -1, 0), (0, 0, 1), (0, 0, 0), (1, 0, 0)
    )
    assert residual == pytest.approx((0, 0, 0))


def test_rejects_nonphysical_mass_and_inertia():
    with pytest.raises(ValueError):
        newton_euler_acceleration(0, IDENTITY, IDENTITY, (0, 0, 0), (0, 0, 0))
    with pytest.raises(ValueError):
        newton_euler_acceleration(
            1, ((1, 0, 0), (0, -1, 0), (0, 0, 1)),
            IDENTITY, (0, 0, 0), (0, 0, 0),
        )
    with pytest.raises(ValueError):
        newton_euler_acceleration(
            1, ((1, 0, 0), (0, 1, 0), (0, 0, 0)),
            IDENTITY, (0, 0, 0), (0, 0, 0),
        )



def test_world_inertia_rotates_with_body_orientation():
    quarter_turn = ((0, -1, 0), (1, 0, 0), (0, 0, 1))
    inertia = ((2, 0, 0), (0, 3, 0), (0, 0, 4))
    result = newton_euler_acceleration(
        1, inertia, quarter_turn, (0, 0, 0), (0, 0, 0), (2, 0, 0),
        gravity_world=(0, 0, 0),
    )
    # A quarter-turn maps the body y principal axis to world -x, so I_world,xx=3.
    assert result.angular == pytest.approx((2/3, 0, 0))



def test_positive_definiteness_check_is_scale_aware():
    tiny = ((2e-15, 0, 0), (0, 3e-15, 0), (0, 0, 4e-15))
    result = newton_euler_acceleration(
        1, tiny, IDENTITY, (0, 0, 0), (0, 0, 0), (2e-15, 0, 0),
        gravity_world=(0, 0, 0),
    )
    assert result.angular == pytest.approx((1, 0, 0))
    asymmetric = ((1e-15, 1e-15, 0), (0, 1e-15, 0), (0, 0, 1e-15))
    with pytest.raises(ValueError):
        newton_euler_acceleration(
            1, asymmetric, IDENTITY, (0, 0, 0), (0, 0, 0),
            gravity_world=(0, 0, 0),
        )


def test_cholesky_accepts_resolvable_highly_anisotropic_inertia():
    inertia = ((1.0, 0.0, 0.0),
               (0.0, 1e-8, 0.0),
               (0.0, 0.0, 1e-16))
    result = newton_euler_acceleration(
        1.0, inertia, IDENTITY, (0, 0, 0), (0, 0, 0),
        (0, 0, 1e-16), gravity_world=(0, 0, 0),
    )
    assert result.angular == pytest.approx((0, 0, 1), rel=1e-12, abs=1e-12)


def test_cholesky_rejects_non_positive_definite_anisotropic_inertia():
    inertia = ((1.0, 0.0, 0.0),
               (0.0, 1e-8, 0.0),
               (0.0, 0.0, -1e-16))
    with pytest.raises(ValueError, match="positive definite"):
        newton_euler_acceleration(
            1.0, inertia, IDENTITY, (0, 0, 0), (0, 0, 0),
            gravity_world=(0, 0, 0),
        )
