"""Finite symbolic path blocks for the local SABNAM rolling connection.

The model is restricted to one smooth point-contact chart with
R = Rz(c) Ry(b) Rx(a), unit oloid radius, and |a|, |b|, |c| < 0.1.

Euler angles are encoded by rational half-angle parameters t = tan(angle/2).
The one-form integrals along coordinate edges are exact rational expressions
plus rational linear combinations of named 2*atan(t) terms. This is an exact
symbolic representation, not a canonical normal form for real numbers:
different expressions can denote the same real displacement.

This is a finite research testbed and attack surface, NOT cryptographic code.
It does not cover segment contact, mode switches, global rolling, or a
physically justified coupling to the internal SU(2) matrix state.
"""
from __future__ import annotations

from dataclasses import dataclass
from fractions import Fraction
from itertools import product
import json
from typing import Iterable, Sequence

HalfAngle = Fraction
EulerState = tuple[HalfAngle, HalfAngle, HalfAngle]
Quaternion = tuple[Fraction, Fraction, Fraction, Fraction]
Control = tuple[int, HalfAngle]


def _fraction_pair(value: Fraction) -> list[int]:
    value = Fraction(value)
    return [value.numerator, value.denominator]


def _validate_parameter(value: Fraction, name: str) -> Fraction:
    if isinstance(value, bool) or not isinstance(value, (int, Fraction)):
        raise TypeError(f"{name} must be an int or Fraction")
    value = Fraction(value)
    if not (Fraction(-1, 100) < value < Fraction(1, 100)):
        raise ValueError(f"{name} must lie strictly between -1/100 and 1/100")
    return value


def _sin_cos_half_parameter(t: Fraction) -> tuple[Fraction, Fraction]:
    """Return exact (sin(angle), cos(angle)) for angle=2*atan(t)."""
    denominator = 1 + t * t
    return 2 * t / denominator, (1 - t * t) / denominator


@dataclass(frozen=True)
class ExactScalar:
    """Formal exact scalar r + sum_t c_t * (2 atan(t))."""

    rational: Fraction = Fraction(0)
    angle_terms: tuple[tuple[Fraction, Fraction], ...] = ()

    def __post_init__(self) -> None:
        combined: dict[Fraction, Fraction] = {}
        for parameter, coefficient in self.angle_terms:
            parameter = Fraction(parameter)
            coefficient = Fraction(coefficient)
            if coefficient and parameter:
                combined[parameter] = combined.get(parameter, Fraction(0)) + coefficient
        normalized = tuple(
            (parameter, coefficient)
            for parameter, coefficient in sorted(combined.items())
            if coefficient
        )
        object.__setattr__(self, "rational", Fraction(self.rational))
        object.__setattr__(self, "angle_terms", normalized)

    @classmethod
    def angle_difference(cls, start: Fraction, end: Fraction) -> "ExactScalar":
        return cls(
            Fraction(0),
            ((Fraction(start), Fraction(-1)), (Fraction(end), Fraction(1))),
        )

    def __add__(self, other: "ExactScalar") -> "ExactScalar":
        if not isinstance(other, ExactScalar):
            return NotImplemented
        return ExactScalar(
            self.rational + other.rational,
            self.angle_terms + other.angle_terms,
        )

    def __neg__(self) -> "ExactScalar":
        return self.scale(Fraction(-1))

    def __sub__(self, other: "ExactScalar") -> "ExactScalar":
        return self + (-other)

    def scale(self, factor: Fraction) -> "ExactScalar":
        factor = Fraction(factor)
        return ExactScalar(
            self.rational * factor,
            tuple((parameter, coefficient * factor)
                  for parameter, coefficient in self.angle_terms),
        )

    def evaluate(self) -> float:
        """Numerical diagnostic only; never used for exact equality."""
        from math import atan

        return float(self.rational) + sum(
            float(coefficient) * 2.0 * atan(float(parameter))
            for parameter, coefficient in self.angle_terms
        )

    def canonical_data(self) -> dict[str, object]:
        return {
            "rational": _fraction_pair(self.rational),
            "angle_terms": [
                [_fraction_pair(parameter), _fraction_pair(coefficient)]
                for parameter, coefficient in self.angle_terms
            ],
        }


@dataclass(frozen=True)
class ExactTranslation:
    x: ExactScalar = ExactScalar()
    y: ExactScalar = ExactScalar()

    def __add__(self, other: "ExactTranslation") -> "ExactTranslation":
        return ExactTranslation(self.x + other.x, self.y + other.y)

    def canonical_data(self) -> dict[str, object]:
        return {"x": self.x.canonical_data(), "y": self.y.canonical_data()}


@dataclass(frozen=True)
class RollingPathEndpoint:
    """Exact symbolic endpoint relative to zero initial horizontal position."""

    orientation: Quaternion
    horizontal_translation: ExactTranslation
    contact_height: Fraction

    def canonical_data(self) -> dict[str, object]:
        return {
            "orientation_quaternion": [_fraction_pair(v) for v in self.orientation],
            "horizontal_translation": self.horizontal_translation.canonical_data(),
            "contact_height": _fraction_pair(self.contact_height),
        }

    def canonical_bytes(self) -> bytes:
        """Deterministic finite encoding of the formal symbolic endpoint."""
        return json.dumps(
            self.canonical_data(), sort_keys=True, separators=(",", ":")
        ).encode("ascii")

    def formal_key(self) -> tuple[object, ...]:
        """Hashable syntax key; not a decision procedure for real equality."""
        return (
            self.orientation,
            self.horizontal_translation.x.rational,
            self.horizontal_translation.x.angle_terms,
            self.horizontal_translation.y.rational,
            self.horizontal_translation.y.angle_terms,
            self.contact_height,
        )


def coordinate_edge_displacement(
    start: EulerState, axis: int, target_parameter: HalfAngle
) -> ExactTranslation:
    """Integrate the derived one-form exactly along one Euler-coordinate edge.

    Axis 0 changes a, axis 1 changes b, and axis 2 changes c. The other two
    coordinates remain fixed. The a-edge includes exact formal 2*atan terms;
    b- and c-edges are rational for rational half-angle parameters.
    """
    if len(start) != 3:
        raise ValueError("start must contain (a,b,c) half-angle parameters")
    a0, b0, c0 = tuple(
        _validate_parameter(value, f"start[{index}]")
        for index, value in enumerate(start)
    )
    target = _validate_parameter(target_parameter, "target_parameter")
    if not isinstance(axis, int) or isinstance(axis, bool) or axis not in (0, 1, 2):
        raise ValueError("axis must be 0 (a), 1 (b), or 2 (c)")

    sa, ca = _sin_cos_half_parameter(a0)
    sb, cb = _sin_cos_half_parameter(b0)
    sc, cc = _sin_cos_half_parameter(c0)

    if axis == 0:
        s1, c1 = _sin_cos_half_parameter(target)
        delta_angle = ExactScalar.angle_difference(a0, target)
        delta_cos = c1 - ca
        delta_sin = s1 - sa
        x = delta_angle.scale(sc) + ExactScalar(
            sc * delta_cos / 2 - sb * cc * delta_sin / 2
        )
        y = delta_angle.scale(-cc) + ExactScalar(
            -cc * delta_cos / 2 - sb * sc * delta_sin / 2
        )
        return ExactTranslation(x, y)

    if axis == 1:
        s1, _ = _sin_cos_half_parameter(target)
        factor = (2 - sa) * (s1 - sb) / 2
        return ExactTranslation(ExactScalar(factor * cc),
                                ExactScalar(factor * sc))

    s1, c1 = _sin_cos_half_parameter(target)
    delta_sin = s1 - sc
    delta_cos = c1 - cc
    x = sb * (sa / 2 - 1) * (-delta_cos) + ca * delta_sin / 2
    y = sb * (1 - sa / 2) * delta_sin - ca * delta_cos / 2
    return ExactTranslation(ExactScalar(x), ExactScalar(y))


def _quaternion_multiply(left: Quaternion, right: Quaternion) -> Quaternion:
    a, b, c, d = left
    e, f, g, h = right
    return (
        a*e - b*f - c*g - d*h,
        a*f + b*e + c*h - d*g,
        a*g - b*h + c*e + d*f,
        a*h + b*g - c*f + d*e,
    )


def _axis_quaternion(axis: int, parameter: Fraction) -> Quaternion:
    sine, cosine = _sin_cos_half_parameter(parameter)
    if axis == 0:
        return cosine, sine, Fraction(0), Fraction(0)
    if axis == 1:
        return cosine, Fraction(0), sine, Fraction(0)
    return cosine, Fraction(0), Fraction(0), sine


def orientation_quaternion(state: EulerState) -> Quaternion:
    """Exact SU(2) lift of Rz(c) Ry(b) Rx(a), in rational coordinates."""
    a, b, c = tuple(
        _validate_parameter(value, f"state[{index}]")
        for index, value in enumerate(state)
    )
    qx = _axis_quaternion(0, a)
    qy = _axis_quaternion(1, b)
    qz = _axis_quaternion(2, c)
    return _quaternion_multiply(_quaternion_multiply(qz, qy), qx)


def contact_height(state: EulerState) -> Fraction:
    """Unit-radius support-plane height on the certified circle-2 chart."""
    a, b, _ = tuple(
        _validate_parameter(value, f"state[{index}]")
        for index, value in enumerate(state)
    )
    sin_a, _ = _sin_cos_half_parameter(a)
    _, cos_b = _sin_cos_half_parameter(b)
    return cos_b * (1 - sin_a / 2)


def path_endpoint(
    start: EulerState, controls: Sequence[Control]
) -> RollingPathEndpoint:
    """Integrate a finite coordinate-edge path from an absolute chart state."""
    state = [
        _validate_parameter(value, f"start[{index}]")
        for index, value in enumerate(start)
    ]
    displacement = ExactTranslation()
    for control in controls:
        if len(control) != 2:
            raise ValueError("each control must be (axis, target_half_angle)")
        axis, target = control
        edge = coordinate_edge_displacement(tuple(state), axis, target)
        displacement = displacement + edge
        state[axis] = _validate_parameter(target, "target_half_angle")
    final_state = tuple(state)
    return RollingPathEndpoint(
        orientation_quaternion(final_state),
        displacement,
        contact_height(final_state),
    )


def enumerate_coordinate_path_endpoints(
    start: EulerState, alphabet: Sequence[Control], length: int
) -> dict[tuple[object, ...], list[tuple[Control, ...]]]:
    """Exhaustively enumerate exact formal endpoint keys for a small path set.

    Equality is equality of the canonical symbolic syntax. Since arctan
    identities are not normalized, this is a reproducible lower-bound
    collision search, not a complete semantic equality oracle.
    """
    if not isinstance(length, int) or isinstance(length, bool) or length < 0:
        raise ValueError("length must be a non-negative integer")
    if not alphabet:
        raise ValueError("control alphabet must not be empty")
    normalized: list[Control] = []
    for control in alphabet:
        if len(control) != 2:
            raise ValueError("each control must be (axis, target_half_angle)")
        axis, parameter = control
        if not isinstance(axis, int) or isinstance(axis, bool) or axis not in (0, 1, 2):
            raise ValueError("control axis must be 0, 1, or 2")
        normalized.append((axis, _validate_parameter(parameter, "control parameter")))

    endpoints: dict[tuple[object, ...], list[tuple[Control, ...]]] = {}
    for word in product(normalized, repeat=length):
        endpoint = path_endpoint(start, word)
        endpoints.setdefault(endpoint.formal_key(), []).append(tuple(word))
    return endpoints


def coordinate_path_preimages(
    start: EulerState,
    alphabet: Sequence[Control],
    length: int,
    target: RollingPathEndpoint,
) -> list[tuple[Control, ...]]:
    """Return all bounded words matching the target's formal endpoint key."""
    endpoints = enumerate_coordinate_path_endpoints(start, alphabet, length)
    return endpoints.get(target.formal_key(), [])
