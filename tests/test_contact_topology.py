import math
import pytest

from sabnam import (certified_contact_axis_winding_number, contact_axis_winding_number,
                    oloid_contact_axis_direction, oloid_contact_trajectories)


def _circle_samples(turns=1, count=64, reverse=False):
    sign = -1.0 if reverse else 1.0
    values = [(math.cos(sign*2*math.pi*turns*k/count),
               math.sin(sign*2*math.pi*turns*k/count), 0.0)
              for k in range(count)]
    values.append(values[0])
    return values


def test_contact_axis_winding_number_unit_circle():
    assert contact_axis_winding_number(_circle_samples()) == 1


def test_contact_axis_winding_number_reversed_loop():
    assert contact_axis_winding_number(_circle_samples(reverse=True)) == -1


def test_contact_axis_winding_number_multiple_turns():
    assert contact_axis_winding_number(_circle_samples(turns=2)) == 2


def test_contact_axis_winding_number_contractible_loop():
    samples = [(1.0, 0.0, 0.0), (0.8, 0.3, 0.0),
               (0.6, 0.0, 0.0), (0.8, -0.3, 0.0),
               (1.0, 0.0, 0.0)]
    assert contact_axis_winding_number(samples) == 0


def test_contact_axis_winding_number_rejects_open_curve():
    samples = _circle_samples()[:-1]
    with pytest.raises(ValueError, match="closed"):
        contact_axis_winding_number(samples)


def test_contact_axis_winding_number_rejects_nonplanar_samples():
    samples = [(1.0, 0.0, 0.1), (0.0, 1.0, 0.0),
               (-1.0, 0.0, 0.0), (1.0, 0.0, 0.1)]
    with pytest.raises(ValueError, match="support plane"):
        contact_axis_winding_number(samples)


def test_contact_axis_winding_number_rejects_antipodal_sampling():
    samples = [(1.0, 0.0, 0.0), (-1.0, 0.0, 0.0),
               (1.0, 0.0, 0.0), (1.0, 0.0, 0.0)]
    with pytest.raises(ValueError, match="antipodal"):
        contact_axis_winding_number(samples)


def test_contact_axis_winding_number_accepts_rotated_support_plane():
    # A unit loop in the yz plane, whose normal is the x axis.
    samples = [(0.0, math.cos(2*math.pi*k/64), math.sin(2*math.pi*k/64))
               for k in range(64)]
    samples.append(samples[0])
    assert contact_axis_winding_number(samples, plane_normal=(1.0,0.0,0.0)) == 1


@pytest.mark.parametrize("theta", [
    -2*math.pi/3, -2.0, -1.0, -0.25, 0.0, 0.25, 1.0, 2.0, 2*math.pi/3
])
def test_published_oloid_contact_axis_has_positive_second_component(theta):
    axis = oloid_contact_axis_direction(theta)
    assert math.sqrt(sum(v*v for v in axis)) == pytest.approx(1.0)
    assert axis[1] > 0.0
    assert axis[2] == pytest.approx(0.0)

def test_published_oloid_contact_axis_full_parameter_cycle_has_zero_winding():
    count = 256
    axes = [oloid_contact_axis_direction(
        -2*math.pi/3 + (4*math.pi/3)*k/count
    ) for k in range(count+1)]
    assert axes[0] == pytest.approx(axes[-1], abs=1e-7)
    assert contact_axis_winding_number(axes) == 0

def test_published_oloid_contact_axis_scales_independently_of_radius():
    a = oloid_contact_axis_direction(0.8, radius=1.0)
    b = oloid_contact_axis_direction(0.8, radius=7.0)
    assert a == pytest.approx(b)


@pytest.mark.parametrize("theta", [-2.0, -1.0, -0.2, 0.0, 0.6, 1.7, 2.0])
def test_contact_axis_direction_matches_published_trajectory_difference(theta):
    result = oloid_contact_trajectories(theta)
    dx = result.point_b[0] - result.point_a[0]
    dy = result.point_b[1] - result.point_a[1]
    length = math.hypot(dx, dy)
    assert oloid_contact_axis_direction(theta) == pytest.approx(
        (dx/length, dy/length, 0.0), abs=1e-10
    )


def test_published_contact_axis_second_component_attains_proved_lower_bound():
    # u = sin^2(theta/2) = 1/2 at theta = pi/2; f(u) has its minimum 7.
    axis = oloid_contact_axis_direction(math.pi/2)
    assert axis[1] == pytest.approx(7.0/9.0, abs=1e-12)


def test_certified_winding_matches_continuous_circle_with_proven_speed_bound():
    count = 64
    times = [k/count for k in range(count+1)]
    samples = [(math.cos(2*math.pi*t), math.sin(2*math.pi*t), 0.0)
               for t in times]
    # The underlying unit circle has exact angular speed 2*pi per unit time.
    assert certified_contact_axis_winding_number(
        samples, times, max_angular_speed=2*math.pi
    ) == 1


def test_certified_winding_rejects_insufficient_sampling_certificate():
    count = 4
    times = [k/count for k in range(count+1)]
    samples = [(math.cos(2*math.pi*t), math.sin(2*math.pi*t), 0.0)
               for t in times]
    with pytest.raises(ValueError, match="sampling bound is insufficient"):
        certified_contact_axis_winding_number(
            samples, times, max_angular_speed=2*math.pi
        )


def test_certified_winding_rejects_invalid_time_grid():
    samples = _circle_samples(count=8)
    with pytest.raises(ValueError, match="strictly increasing"):
        certified_contact_axis_winding_number(
            samples, [0, 1, 2, 3, 4, 5, 6, 7, 7],
            max_angular_speed=1.0,
        )
