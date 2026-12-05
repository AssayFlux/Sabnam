import math
import pytest

from sabnam import contact_axis_winding_number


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
