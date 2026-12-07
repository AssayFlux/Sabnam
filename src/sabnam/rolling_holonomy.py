"""Exact local rolling-connection formulas for one oloid point-contact chart.

This is a research reference derived from the no-slip equations. It is not
cryptographic code and is not a global model across contact-mode switches.
"""
from __future__ import annotations

from fractions import Fraction
from math import cos, isfinite, sin


def _chart_angles(a: float, b: float, c: float) -> tuple[float, float, float]:
    values = (float(a), float(b), float(c))
    if not all(isfinite(value) for value in values):
        raise ValueError("chart angles must be finite")
    if abs(values[0]) >= 0.1 or abs(values[1]) >= 0.1:
        raise ValueError("a and b must remain inside the certified local chart")
    return values


def point_contact_support_point(a: float, b: float) -> tuple[float, float, float]:
    """Body-frame support point on circle 2 for R=Rz(c)Ry(b)Rx(a)."""
    a, b, _ = _chart_angles(a, b, 0.0)
    return (0.0, 0.5 - sin(a), -cos(a))


def point_contact_connection_coefficients(
    a: float, b: float, c: float
) -> tuple[tuple[float, float], tuple[float, float], tuple[float, float]]:
    """Return (A_a, A_b, A_c) for the horizontal translational one-form.

    The orientation chart is R=Rz(c) Ry(b) Rx(a), with upward plane normal.
    Each coefficient is a two-vector in the ground plane.
    """
    a, b, c = _chart_angles(a, b, c)
    sa, ca = sin(a), cos(a)
    sb, cb = sin(b), cos(b)
    sc, cc = sin(c), cos(c)

    a_a = (
        (1.0 - 0.5 * sa) * sc - 0.5 * sb * ca * cc,
        -(1.0 - 0.5 * sa) * cc - 0.5 * sb * ca * sc,
    )
    a_b = (
        0.5 * (2.0 - sa) * cb * cc,
        0.5 * (2.0 - sa) * cb * sc,
    )
    a_c = (
        0.5 * sa * sb * sc - sb * sc + 0.5 * ca * cc,
        -0.5 * sa * sb * cc + sb * cc + 0.5 * ca * sc,
    )
    return a_a, a_b, a_c


def point_contact_curvature_ac(c: float) -> tuple[float, float]:
    """Return F_ac = dA(∂a,∂c) on the local point-contact chart."""
    c = float(c)
    if not isfinite(c):
        raise ValueError("c must be finite")
    return (-cos(c), -sin(c))


def point_contact_rectangle_holonomy(
    epsilon: float, delta: float
) -> tuple[float, float]:
    """Exact horizontal displacement around a small (a,c) rectangle.

    The path is (0,0)->(epsilon,0)->(epsilon,delta)->(0,delta)->(0,0)
    in the (a,c) plane with b=0. Both side lengths must be positive and
    small enough to stay in the same smooth point-contact chart.
    """
    epsilon, delta = float(epsilon), float(delta)
    if not isfinite(epsilon) or not isfinite(delta):
        raise ValueError("rectangle side lengths must be finite")
    if not (0.0 < epsilon < 0.1 and 0.0 < delta < 0.1):
        raise ValueError("rectangle side lengths must lie strictly between 0 and 0.1")
    return (-epsilon * sin(delta), -epsilon * (1.0 - cos(delta)))



def rational_point_contact_rectangle_holonomy(
    epsilon: Fraction, half_angle_parameter: Fraction
) -> tuple[Fraction, Fraction]:
    """Return exact rational holonomy for a rationally encoded small loop.

    Set t=tan(delta/2). For rational epsilon and t, the exact displacement
    is (-2*epsilon*t/(1+t^2), -2*epsilon*t^2/(1+t^2)).
    The bounds epsilon<1/10 and 0<t<1/100 keep the rectangle in the local
    chart and delta=2*atan(t)<0.1 radians.
    """
    if isinstance(epsilon, bool) or not isinstance(epsilon, (int, Fraction)):
        raise TypeError("epsilon must be an int or Fraction")
    if isinstance(half_angle_parameter, bool) or not isinstance(
        half_angle_parameter, (int, Fraction)
    ):
        raise TypeError("half_angle_parameter must be an int or Fraction")
    epsilon = Fraction(epsilon)
    t = Fraction(half_angle_parameter)
    if not (0 < epsilon < Fraction(1, 10)):
        raise ValueError("epsilon must lie strictly between 0 and 1/10")
    if not (0 < t < Fraction(1, 100)):
        raise ValueError("half-angle parameter must lie strictly between 0 and 1/100")
    denominator = 1 + t * t
    return (
        -2 * epsilon * t / denominator,
        -2 * epsilon * t * t / denominator,
    )



def flat_point_contact_subchart_potential(
    b_parameter: Fraction, c_parameter: Fraction
) -> tuple[Fraction, Fraction]:
    """Exact potential for the flat a=0 point-contact subchart.

    Parameters are t=tan(angle/2). On a=0, the translational one-form is
    exact: A=dPhi, where Phi=(sin(b)cos(c)+sin(c)/2,
    sin(b)sin(c)+(1-cos(c))/2). Hence displacement depends only on
    orientation endpoints in this restricted subchart.
    """
    for name, value in (
        ("b_parameter", b_parameter),
        ("c_parameter", c_parameter),
    ):
        if isinstance(value, bool) or not isinstance(value, (int, Fraction)):
            raise TypeError(f"{name} must be an int or Fraction")
        if not (Fraction(-1, 100) < Fraction(value) < Fraction(1, 100)):
            raise ValueError(f"{name} must lie strictly between -1/100 and 1/100")
    tb = Fraction(b_parameter)
    tc = Fraction(c_parameter)
    sin_b = 2 * tb / (1 + tb * tb)
    cos_b = (1 - tb * tb) / (1 + tb * tb)
    sin_c = 2 * tc / (1 + tc * tc)
    cos_c = (1 - tc * tc) / (1 + tc * tc)
    del cos_b
    return (
        sin_b * cos_c + sin_c / 2,
        sin_b * sin_c + (1 - cos_c) / 2,
    )
