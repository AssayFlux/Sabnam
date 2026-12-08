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
RotationMatrix = tuple[Fraction, Fraction, Fraction, Fraction, Fraction, Fraction, Fraction, Fraction, Fraction]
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

    orientation: RotationMatrix
    horizontal_translation: ExactTranslation
    contact_height: Fraction

    def canonical_data(self) -> dict[str, object]:
        return {
            "domain": EXACT_ENDPOINT_SCHEMA_DOMAIN,
            "schema_version": EXACT_ENDPOINT_SCHEMA_VERSION,
            "orientation_matrix": [_fraction_pair(v) for v in self.orientation],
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


def _matrix_multiply(left: RotationMatrix, right: RotationMatrix) -> RotationMatrix:
    """Multiply two flattened row-major 3x3 matrices exactly."""
    return tuple(
        sum(
            (left[3 * row + k] * right[3 * k + col] for k in range(3)),
            Fraction(0),
        )
        for row in range(3)
        for col in range(3)
    )  # type: ignore[return-value]


def _axis_rotation_matrix(axis: int, parameter: Fraction) -> RotationMatrix:
    """Exact SO(3) coordinate rotation for angle=2*atan(parameter)."""
    sine, cosine = _sin_cos_half_parameter(parameter)
    zero, one = Fraction(0), Fraction(1)
    if axis == 0:
        return (one, zero, zero, zero, cosine, -sine, zero, sine, cosine)
    if axis == 1:
        return (cosine, zero, sine, zero, one, zero, -sine, zero, cosine)
    return (cosine, -sine, zero, sine, cosine, zero, zero, zero, one)


def orientation_matrix(state: EulerState) -> RotationMatrix:
    """Exact rational SO(3) matrix for Rz(c) Ry(b) Rx(a).

    A rational half-angle token makes sin(theta) and cos(theta) rational,
    but the corresponding unit-quaternion half-angle generally is not
    rational. Store the exact rotation matrix rather than mislabeling
    (cos(theta), sin(theta)) as a quaternion.
    """
    a, b, c = tuple(
        _validate_parameter(value, f"state[{index}]")
        for index, value in enumerate(state)
    )
    rx = _axis_rotation_matrix(0, a)
    ry = _axis_rotation_matrix(1, b)
    rz = _axis_rotation_matrix(2, c)
    return _matrix_multiply(_matrix_multiply(rz, ry), rx)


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
        orientation_matrix(final_state),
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

def reduce_flat_b_coordinate_controls(
    start: EulerState,
    controls: Sequence[Control],
) -> tuple[Control, ...]:
    """Reduce exact path equivalences implied by F_ab = F_bc = 0.

    On the declared smooth chart, the translational connection has zero
    curvature in the (a,b) and (b,c) coordinate planes. Consequently a
    b-coordinate edge can be commuted across any a- or c-coordinate edge
    without changing the exact integrated translation. Move all b edges to
    the end, telescope them to their final target, then reduce the remaining
    a/c sequence by deleting zero edges and telescoping adjacent same-axis
    edges. The non-flat a/c ordering is preserved.

    This is a chart-local exact path-equivalence rewrite. It is not claimed
    to be a complete normal form for every possible a/c path identity.
    """
    if len(start) != 3:
        raise ValueError("start must contain (a,b,c) half-angle parameters")
    initial = tuple(
        _validate_parameter(value, f"start[{index}]")
        for index, value in enumerate(start)
    )
    current_ac = {0: initial[0], 2: initial[2]}
    b_target = initial[1]
    saw_b = False
    # Entries are (axis, final target, coordinate value before this edge).
    stack: list[tuple[int, Fraction, Fraction]] = []

    for index, control in enumerate(controls):
        if len(control) != 2:
            raise ValueError(f"control[{index}] must be (axis, target)")
        axis, raw_target = control
        if not isinstance(axis, int) or isinstance(axis, bool) or axis not in (0, 1, 2):
            raise ValueError(f"control[{index}] axis must be 0, 1, or 2")
        target = _validate_parameter(raw_target, f"control[{index}] target")

        if axis == 1:
            saw_b = True
            b_target = target
            continue

        before = current_ac[axis]
        if target == before:
            continue

        if stack and stack[-1][0] == axis:
            _, _, base = stack[-1]
            stack.pop()
            if target != base:
                stack.append((axis, target, base))
            current_ac[axis] = target
        else:
            stack.append((axis, target, before))
            current_ac[axis] = target

    reduced: list[Control] = [(axis, target) for axis, target, _ in stack]
    if saw_b and b_target != initial[1]:
        reduced.append((1, b_target))
    return tuple(reduced)


def rolling_path_gauge_signature(
    start: EulerState,
    controls: Sequence[Control],
) -> tuple[EulerState, ExactTranslation, dict[Fraction, ExactScalar]]:
    """Evaluate the exact gauge-reduced path signature on the local chart.

    The local one-form obeys the identity
        A = d(Phi) + (sin(c), -cos(c)) da,
    where
        Phi_x = (1 - sin(a)/2) sin(b) cos(c) + cos(a) sin(c)/2,
        Phi_y = (1 - sin(a)/2) sin(b) sin(c) - cos(a) cos(c)/2.

    Therefore the path-dependent remainder is the sum, over each c value
    visited by an a-edge, of (sin(c), -cos(c)) times the net angular change
    in a accumulated at that c value. All values are represented exactly
    using rational half-angle parameters and ExactScalar arctangent terms.
    """
    if len(start) != 3:
        raise ValueError("start must contain (a,b,c) half-angle parameters")
    initial: EulerState = tuple(
        _validate_parameter(value, f"start[{index}]")
        for index, value in enumerate(start)
    )
    state = list(initial)
    level_deltas: dict[Fraction, ExactScalar] = {}

    for index, control in enumerate(controls):
        if len(control) != 2:
            raise ValueError(f"control[{index}] must be (axis, target)")
        axis, raw_target = control
        if not isinstance(axis, int) or isinstance(axis, bool) or axis not in (0, 1, 2):
            raise ValueError(f"control[{index}] axis must be 0, 1, or 2")
        target = _validate_parameter(raw_target, f"control[{index}] target")
        if axis == 0:
            c_level = state[2]
            delta = ExactScalar.angle_difference(state[0], target)
            level_deltas[c_level] = level_deltas.get(
                c_level, ExactScalar()
            ) + delta
        state[axis] = target

    final: EulerState = tuple(state)
    level_deltas = {
        level: delta
        for level, delta in level_deltas.items()
        if delta.rational or delta.angle_terms
    }

    def potential(euler_state: EulerState) -> ExactTranslation:
        a_s, a_c = _sin_cos_half_parameter(euler_state[0])
        b_s, _ = _sin_cos_half_parameter(euler_state[1])
        c_s, c_c = _sin_cos_half_parameter(euler_state[2])
        common = 1 - a_s / 2
        return ExactTranslation(
            ExactScalar(common * b_s * c_c + a_c * c_s / 2),
            ExactScalar(common * b_s * c_s - a_c * c_c / 2),
        )

    remainder = ExactTranslation()
    for c_level, delta_a in level_deltas.items():
        c_s, c_c = _sin_cos_half_parameter(c_level)
        remainder = remainder + ExactTranslation(
            delta_a.scale(c_s),
            delta_a.scale(-c_c),
        )

    final_potential = potential(final)
    initial_potential = potential(initial)
    potential_difference = ExactTranslation(
        final_potential.x - initial_potential.x,
        final_potential.y - initial_potential.y,
    )
    translation = potential_difference + remainder
    return final, translation, level_deltas


# Exact symbolic endpoint JSON schema ---------------------------------------
EXACT_ENDPOINT_SCHEMA_DOMAIN = "org.assayflux.sabnam.exact-symbolic-endpoint"
EXACT_ENDPOINT_SCHEMA_VERSION = 1


# Fixed finite endpoint model -------------------------------------------------

FINITE_ENDPOINT_FRACTION_BITS = 128
FINITE_ENDPOINT_SCALE = 1 << FINITE_ENDPOINT_FRACTION_BITS
FINITE_ENDPOINT_MAX_WORD_LENGTH = 64
FINITE_ENDPOINT_MAX_PARAMETER_BITS = 16
FINITE_ENDPOINT_ATAN_TERMS = 12
FINITE_ENDPOINT_SCHEMA_DOMAIN = "org.assayflux.sabnam.finite-endpoint"
FINITE_ENDPOINT_MAGIC = b"SABNAMFE"
FINITE_ENDPOINT_SCHEMA_VERSION = 1
FINITE_ENDPOINT_HEADER = FINITE_ENDPOINT_MAGIC + FINITE_ENDPOINT_SCHEMA_VERSION.to_bytes(2, "big")
FINITE_ENDPOINT_BINARY_SIZE = len(FINITE_ENDPOINT_HEADER) + 12 * 24


def _round_fraction_ties_to_even(value: Fraction) -> int:
    """Round an exact rational to the nearest integer, ties to even."""
    value = Fraction(value)
    quotient, remainder = divmod(abs(value.numerator), value.denominator)
    twice = 2 * remainder
    if twice > value.denominator or (
        twice == value.denominator and quotient % 2 == 1
    ):
        quotient += 1
    return quotient if value >= 0 else -quotient


def _validate_finite_parameter(value: Fraction, name: str) -> Fraction:
    value = _validate_parameter(value, name)
    if value.numerator.bit_length() > FINITE_ENDPOINT_MAX_PARAMETER_BITS:
        raise ValueError(
            f"{name} numerator exceeds {FINITE_ENDPOINT_MAX_PARAMETER_BITS} bits"
        )
    if value.denominator.bit_length() > FINITE_ENDPOINT_MAX_PARAMETER_BITS:
        raise ValueError(
            f"{name} denominator exceeds {FINITE_ENDPOINT_MAX_PARAMETER_BITS} bits"
        )
    return value


def _atan_taylor_rational(parameter: Fraction) -> Fraction:
    """Fixed 12-term rational Taylor approximation to atan(parameter)."""
    t = Fraction(parameter)
    total = Fraction(0)
    power = t
    square = t * t
    for index in range(FINITE_ENDPOINT_ATAN_TERMS):
        total += (power if index % 2 == 0 else -power) / (2 * index + 1)
        power *= square
    return total


def _finite_scalar_approximation(value: ExactScalar) -> tuple[Fraction, Fraction]:
    """Return a rational approximation and a rigorous absolute error bound."""
    approximation = Fraction(value.rational)
    error_bound = Fraction(0)
    terms = FINITE_ENDPOINT_ATAN_TERMS
    for parameter, coefficient in value.angle_terms:
        t = abs(Fraction(parameter))
        approximation += coefficient * 2 * _atan_taylor_rational(parameter)
        # Alternating-series remainder: |atan(t)-P_N(t)| <= t^(2N+1)/(2N+1).
        error_bound += (
            abs(coefficient) * 2 * t ** (2 * terms + 1) / (2 * terms + 1)
        )
    return approximation, error_bound


@dataclass(frozen=True)
class FiniteRollingPathEndpoint:
    """Canonical fixed-point endpoint for the declared finite path model.

    Every scalar is a signed integer in units of 2^-128. The endpoint is a
    finite bit string. It represents the explicitly specified truncated
    rational-arctangent evaluation followed by nearest/ties-to-even rounding;
    it is not asserted to be the exact real-valued mechanical endpoint.
    """

    orientation_matrix_q: tuple[int, int, int, int, int, int, int, int, int]
    horizontal_translation_q: tuple[int, int]
    contact_height_q: int

    def __post_init__(self) -> None:
        orientation = tuple(self.orientation_matrix_q)
        translation = tuple(self.horizontal_translation_q)
        if len(orientation) != 9:
            raise ValueError("finite endpoint orientation must contain exactly 9 integers")
        if len(translation) != 2:
            raise ValueError("finite endpoint translation must contain exactly 2 integers")
        values = (*orientation, *translation, self.contact_height_q)
        if any(type(value) is not int for value in values):
            raise TypeError("finite endpoint fields must be integers")
        object.__setattr__(self, "orientation_matrix_q", orientation)
        object.__setattr__(self, "horizontal_translation_q", translation)

    def canonical_data(self) -> dict[str, object]:
        return {
            "domain": FINITE_ENDPOINT_SCHEMA_DOMAIN,
            "schema_version": FINITE_ENDPOINT_SCHEMA_VERSION,
            "fraction_bits": FINITE_ENDPOINT_FRACTION_BITS,
            "orientation_matrix_q": list(self.orientation_matrix_q),
            "horizontal_translation_q": list(self.horizontal_translation_q),
            "contact_height_q": self.contact_height_q,
        }

    def canonical_bytes(self) -> bytes:
        """Return a domain/version header and twelve signed 192-bit integers."""
        values = (
            *self.orientation_matrix_q,
            *self.horizontal_translation_q,
            self.contact_height_q,
        )
        try:
            payload = b"".join(value.to_bytes(24, "big", signed=True) for value in values)
            return FINITE_ENDPOINT_HEADER + payload
        except OverflowError as exc:
            raise ValueError("finite endpoint integer exceeds signed 192-bit range") from exc

    @classmethod
    def from_canonical_bytes(cls, data: bytes) -> "FiniteRollingPathEndpoint":
        """Decode the domain-separated, versioned finite endpoint representation."""
        if not isinstance(data, bytes):
            raise TypeError("canonical endpoint encoding must be bytes")
        if len(data) != FINITE_ENDPOINT_BINARY_SIZE:
            raise ValueError(
                f"canonical endpoint encoding must be exactly {FINITE_ENDPOINT_BINARY_SIZE} bytes"
            )
        if data[:len(FINITE_ENDPOINT_MAGIC)] != FINITE_ENDPOINT_MAGIC:
            raise ValueError("canonical endpoint encoding has the wrong domain magic")
        version = int.from_bytes(data[len(FINITE_ENDPOINT_MAGIC):len(FINITE_ENDPOINT_HEADER)], "big")
        if version != FINITE_ENDPOINT_SCHEMA_VERSION:
            raise ValueError(f"unsupported finite endpoint schema version: {version}")
        payload = data[len(FINITE_ENDPOINT_HEADER):]
        values = tuple(
            int.from_bytes(payload[offset:offset + 24], "big", signed=True)
            for offset in range(0, len(payload), 24)
        )
        return cls(values[:9], values[9:11], values[11])

    def key(self) -> tuple[object, ...]:
        return (
            self.orientation_matrix_q,
            self.horizontal_translation_q,
            self.contact_height_q,
        )


def finite_path_endpoint(
    start: EulerState, controls: Sequence[Control]
) -> FiniteRollingPathEndpoint:
    """Map a bounded rational control word to a canonical finite endpoint.

    Domain: at most 64 controls; every start/target half-angle is a reduced
    rational with numerator and denominator at most 16 bits and absolute
    value below 1/100. All arithmetic before the final integer rounding is
    exact rational arithmetic. Arctangents use the specified 12-term Taylor
    polynomial. The returned integers therefore define a deterministic
    finite map, not an exact-real equality oracle.
    """
    if len(controls) > FINITE_ENDPOINT_MAX_WORD_LENGTH:
        raise ValueError(
            f"word length exceeds {FINITE_ENDPOINT_MAX_WORD_LENGTH}"
        )
    finite_start = tuple(
        _validate_finite_parameter(value, f"start[{index}]")
        for index, value in enumerate(start)
    )
    finite_controls: list[Control] = []
    for index, control in enumerate(controls):
        if len(control) != 2:
            raise ValueError(f"control[{index}] must be (axis, target)")
        axis, target = control
        if not isinstance(axis, int) or isinstance(axis, bool) or axis not in (0, 1, 2):
            raise ValueError(f"control[{index}] axis must be 0, 1, or 2")
        finite_controls.append(
            (axis, _validate_finite_parameter(target, f"control[{index}] target"))
        )

    exact = path_endpoint(finite_start, finite_controls)
    orientation = tuple(
        _round_fraction_ties_to_even(value * FINITE_ENDPOINT_SCALE)
        for value in exact.orientation
    )
    height = _round_fraction_ties_to_even(
        exact.contact_height * FINITE_ENDPOINT_SCALE
    )
    x_approx, x_error = _finite_scalar_approximation(
        exact.horizontal_translation.x
    )
    y_approx, y_error = _finite_scalar_approximation(
        exact.horizontal_translation.y
    )
    # The domain bound makes the Taylor remainder far smaller than one
    # fixed-point unit. Keep this assertion as a guard against future changes.
    maximum_error = Fraction(1, 2 * FINITE_ENDPOINT_SCALE)
    if x_error >= maximum_error or y_error >= maximum_error:
        raise ArithmeticError(
            "arctangent approximation error is not below half an output unit"
        )
    translation = (
        _round_fraction_ties_to_even(x_approx * FINITE_ENDPOINT_SCALE),
        _round_fraction_ties_to_even(y_approx * FINITE_ENDPOINT_SCALE),
    )
    return FiniteRollingPathEndpoint(orientation, translation, height)


def reduce_consecutive_same_axis_controls(
    controls: Sequence[Control],
) -> tuple[Control, ...]:
    """Remove redundant intermediate waypoints on consecutive same-axis edges.

    If two consecutive controls change the same Euler coordinate, their
    one-form integrals telescope to the single edge ending at the second
    target. Repeating this rewrite gives a normal form with no adjacent
    equal axes. This is an exact path-equivalence reduction, not a heuristic.
    """
    reduced: list[Control] = []
    for index, control in enumerate(controls):
        if len(control) != 2:
            raise ValueError(f"control[{index}] must be (axis, target)")
        axis, target = control
        if not isinstance(axis, int) or isinstance(axis, bool) or axis not in (0, 1, 2):
            raise ValueError(f"control[{index}] axis must be 0, 1, or 2")
        target = _validate_finite_parameter(target, f"control[{index}] target")
        if reduced and reduced[-1][0] == axis:
            reduced[-1] = (axis, target)
        else:
            reduced.append((axis, target))
    return tuple(reduced)


def enumerate_finite_coordinate_path_endpoints(
    start: EulerState, alphabet: Sequence[Control], length: int
) -> dict[tuple[object, ...], list[tuple[Control, ...]]]:
    """Exhaustively enumerate canonical fixed-point endpoints for small tests."""
    if not isinstance(length, int) or isinstance(length, bool) or not (
        0 <= length <= FINITE_ENDPOINT_MAX_WORD_LENGTH
    ):
        raise ValueError("length must be between 0 and 64")
    normalized = tuple(
        (axis, _validate_finite_parameter(parameter, "alphabet parameter"))
        for axis, parameter in alphabet
    )
    if not normalized:
        raise ValueError("control alphabet must not be empty")
    endpoints: dict[tuple[object, ...], list[tuple[Control, ...]]] = {}
    for word in product(normalized, repeat=length):
        endpoint = finite_path_endpoint(start, word)
        endpoints.setdefault(endpoint.key(), []).append(tuple(word))
    return endpoints


def finite_coordinate_path_preimages(
    start: EulerState,
    alphabet: Sequence[Control],
    length: int,
    target: FiniteRollingPathEndpoint,
) -> list[tuple[Control, ...]]:
    """Return all bounded words with the same canonical finite endpoint."""
    endpoints = enumerate_finite_coordinate_path_endpoints(start, alphabet, length)
    return endpoints.get(target.key(), [])

