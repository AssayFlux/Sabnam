"""Algebraic reconstruction attack for the three-c-level rolling-path map.

The attack inverts the gauge-reduced weighted-angle signature for a fixed
three-value c alphabet and a in {-t, 0, +t}. It then uses bounded dynamic
programming to construct any same-length word with the recovered signature.
This is research attack code, not cryptographic functionality.
"""
from __future__ import annotations

from fractions import Fraction
from itertools import product
from typing import Sequence

from .rolling_path_words import (
    Control,
    EulerState,
    FiniteRollingPathEndpoint,
    FINITE_ENDPOINT_SCALE,
    _atan_taylor_rational,
    _round_fraction_ties_to_even,
    _sin_cos_half_parameter,
    _validate_finite_parameter,
    finite_path_endpoint,
)


def _inverse_3x3(matrix: Sequence[Sequence[Fraction]]) -> list[list[Fraction]]:
    """Invert a nonsingular 3x3 rational matrix by exact Gauss-Jordan."""
    if len(matrix) != 3 or any(len(row) != 3 for row in matrix):
        raise ValueError("matrix must be 3 by 3")
    augmented = [
        [Fraction(value) for value in row]
        + [Fraction(int(i == j)) for j in range(3)]
        for i, row in enumerate(matrix)
    ]
    for column in range(3):
        pivot = next(
            (row for row in range(column, 3) if augmented[row][column]),
            None,
        )
        if pivot is None:
            raise ValueError("gauge coefficient matrix is singular")
        augmented[column], augmented[pivot] = augmented[pivot], augmented[column]
        divisor = augmented[column][column]
        augmented[column] = [value / divisor for value in augmented[column]]
        for row in range(3):
            if row == column:
                continue
            factor = augmented[row][column]
            if factor:
                augmented[row] = [
                    augmented[row][index] - factor * augmented[column][index]
                    for index in range(6)
                ]
    return [row[3:] for row in augmented]


def _potential(state: EulerState) -> tuple[Fraction, Fraction]:
    sa, ca = _sin_cos_half_parameter(state[0])
    sb, _ = _sin_cos_half_parameter(state[1])
    sc, cc = _sin_cos_half_parameter(state[2])
    common = 1 - sa / 2
    return (
        common * sb * cc + ca * sc / 2,
        common * sb * sc - ca * cc / 2,
    )


def _normalise_inputs(
    start: EulerState, alphabet: Sequence[Control], length: int
) -> tuple[EulerState, tuple[Control, ...]]:
    if not isinstance(length, int) or isinstance(length, bool) or not (
        0 <= length <= 64
    ):
        raise ValueError("length must be between 0 and 64")
    if len(start) != 3:
        raise ValueError("start must contain three Euler coordinates")
    initial = tuple(
        _validate_finite_parameter(value, f"start[{i}]")
        for i, value in enumerate(start)
    )
    if not alphabet:
        raise ValueError("alphabet must not be empty")
    normalized = []
    for i, control in enumerate(alphabet):
        if len(control) != 2:
            raise ValueError(f"alphabet[{i}] must be (axis, target)")
        axis, target = control
        if not isinstance(axis, int) or isinstance(axis, bool) or axis not in (0, 1, 2):
            raise ValueError(f"alphabet[{i}] axis must be 0, 1, or 2")
        normalized.append(
            (axis, _validate_finite_parameter(target, f"alphabet[{i}] target"))
        )
    return initial, tuple(normalized)


def _recover_final_state(
    start: EulerState,
    alphabet: Sequence[Control],
    target: FiniteRollingPathEndpoint,
) -> EulerState:
    coordinate_values = [
        sorted({start[axis]} | {
            parameter for control_axis, parameter in alphabet
            if control_axis == axis
        })
        for axis in range(3)
    ]
    matches = []
    for candidate in product(*coordinate_values):
        candidate_state = tuple(candidate)
        if finite_path_endpoint(candidate_state, ()).orientation_matrix_q == target.orientation_matrix_q:
            matches.append(candidate_state)
    if len(matches) != 1:
        raise ValueError(
            f"could not uniquely recover final Euler state from endpoint orientation "
            f"(matches={len(matches)})"
        )
    return matches[0]


def _recover_level_change_counts(
    start: EulerState,
    final: EulerState,
    c_levels: Sequence[Fraction],
    step: Fraction,
    target: FiniteRollingPathEndpoint,
) -> tuple[tuple[int, ...], list[list[Fraction]], Fraction]:
    """Recover integer multiples of 2*atan(step) at each c level."""
    if len(c_levels) != 3:
        raise ValueError("the attack requires exactly three distinct c levels")
    sine_cosine = [_sin_cos_half_parameter(level) for level in c_levels]
    matrix = [
        [pair[0] for pair in sine_cosine],
        [-pair[1] for pair in sine_cosine],
        [Fraction(1) for _ in c_levels],
    ]
    inverse = _inverse_3x3(matrix)

    start_phi = _potential(start)
    final_phi = _potential(final)
    x_residual = (
        Fraction(target.horizontal_translation_q[0], FINITE_ENDPOINT_SCALE)
        - (final_phi[0] - start_phi[0])
    )
    y_residual = (
        Fraction(target.horizontal_translation_q[1], FINITE_ENDPOINT_SCALE)
        - (final_phi[1] - start_phi[1])
    )
    theta = 2 * _atan_taylor_rational(step)
    total_a_change = (
        2 * _atan_taylor_rational(final[0])
        - 2 * _atan_taylor_rational(start[0])
    )
    rhs = (x_residual, y_residual, total_a_change)
    level_changes = tuple(
        sum(inverse[row][column] * rhs[column] for column in range(3))
        for row in range(3)
    )

    counts = []
    for row, change in enumerate(level_changes):
        estimate = change / theta
        count = _round_fraction_ties_to_even(estimate)
        # Only x/y are quantized. Bound their effect through the exact inverse.
        error_bound = (
            abs(inverse[row][0]) + abs(inverse[row][1])
        ) / (2 * FINITE_ENDPOINT_SCALE * theta)
        if error_bound >= Fraction(1, 4):
            raise ArithmeticError(
                "fixed-point precision is insufficient to recover level counts"
            )
        if abs(estimate - count) > error_bound:
            raise ValueError(
                "endpoint does not yield integral level-change counts "
                "for the declared alphabet"
            )
        counts.append(count)
    return tuple(counts), inverse, theta


def _reconstruct_word_from_counts(
    start: EulerState,
    alphabet: Sequence[Control],
    length: int,
    final: EulerState,
    c_levels: Sequence[Fraction],
    target_counts: tuple[int, ...],
    *,
    max_states: int,
) -> tuple[tuple[Control, ...], list[int]]:
    step_values = sorted({
        start[0],
        *(parameter for axis, parameter in alphabet if axis == 0),
    })
    step = max(abs(value) for value in step_values)
    if set(step_values) != {-step, Fraction(0), step}:
        raise ValueError("a-coordinate values must be exactly {-t, 0, +t}")
    a_index = {-step: -1, Fraction(0): 0, step: 1}
    c_index = {value: index for index, value in enumerate(c_levels)}

    # Key is (current Euler state, accumulated net a-angle units per c level).
    initial_key = (start, (0, 0, 0))
    layer: dict[tuple[object, ...], tuple[Control, ...]] = {initial_key: ()}
    layer_sizes = [1]

    for depth in range(length):
        remaining = length - depth - 1
        next_layer: dict[tuple[object, ...], tuple[Control, ...]] = {}
        for (state, counts), witness in layer.items():
            for axis, target in alphabet:
                next_state = list(state)
                next_counts = list(counts)
                if axis == 0:
                    level = c_index[state[2]]
                    next_counts[level] += a_index[target] - a_index[state[0]]
                next_state[axis] = target
                if any(
                    abs(target_counts[i] - next_counts[i]) > 2 * remaining
                    for i in range(3)
                ):
                    continue
                key = (tuple(next_state), tuple(next_counts))
                if key not in next_layer:
                    if len(next_layer) >= max_states:
                        raise RuntimeError(
                            f"reconstruction DP exceeded state cap {max_states}"
                        )
                    next_layer[key] = witness + ((axis, target),)
        layer = next_layer
        layer_sizes.append(len(layer))
        if not layer:
            break

    target_key = (final, target_counts)
    if target_key not in layer:
        raise ValueError("no same-length preimage found within reconstruction DP")
    return layer[target_key], layer_sizes


def recover_equivalent_preimage_three_c_levels(
    start: EulerState,
    alphabet: Sequence[Control],
    length: int,
    target: FiniteRollingPathEndpoint,
    *,
    max_states: int = 500_000,
) -> dict[str, object]:
    """Recover any same-length preimage for the three-c-level, ±t model.

    Preconditions:
    - the a-coordinate value set is exactly {-t, 0, +t}, with t>0;
    - the initial c value plus c-control targets give exactly three levels;
    - the 3x3 gauge coefficient matrix is nonsingular;
    - the endpoint is generated by the declared finite map.

    The solver first decodes the final Euler state from the quantized
    orientation, then solves the three exact rational gauge equations for the
    integer net a-angle changes at each c level. The fixed-point rounding
    error is propagated through the exact matrix inverse and must be below
    one quarter of an integer count. A bounded DP then constructs a word of
    the requested exact length. The result is verified by re-evaluating the
    finite endpoint bit-for-bit.
    """
    initial, controls = _normalise_inputs(start, alphabet, length)
    if not isinstance(target, FiniteRollingPathEndpoint):
        raise TypeError("target must be a FiniteRollingPathEndpoint")
    if not isinstance(max_states, int) or max_states < 1:
        raise ValueError("max_states must be a positive integer")

    a_values = {
        initial[0],
        *(parameter for axis, parameter in controls if axis == 0),
    }
    step = max(abs(value) for value in a_values)
    if step <= 0 or a_values != {-step, Fraction(0), step}:
        raise ValueError("a-coordinate values must be exactly {-t, 0, +t}")
    c_levels = tuple(sorted({
        initial[2],
        *(parameter for axis, parameter in controls if axis == 2),
    }))
    if len(c_levels) != 3:
        raise ValueError("the attack requires exactly three c levels")

    final = _recover_final_state(initial, controls, target)
    counts, inverse, theta = _recover_level_change_counts(
        initial, final, c_levels, step, target
    )
    word, dp_layer_sizes = _reconstruct_word_from_counts(
        initial, controls, length, final, c_levels, counts,
        max_states=max_states,
    )
    recovered = finite_path_endpoint(initial, word)
    if recovered.key() != target.key():
        raise AssertionError(
            "reconstructed word did not reproduce the target finite endpoint"
        )
    return {
        "attack": "gauge-signature integer recovery plus bounded reconstruction DP",
        "length": length,
        "alphabet_size": len(controls),
        "final_state": [
            [value.numerator, value.denominator] for value in final
        ],
        "c_levels": [
            [value.numerator, value.denominator] for value in c_levels
        ],
        "level_change_counts": list(counts),
        "reconstruction_dp_states_by_layer": dp_layer_sizes,
        "theta_approximation": [theta.numerator, theta.denominator],
        "word": [
            [axis, [parameter.numerator, parameter.denominator]]
            for axis, parameter in word
        ],
        "verified_exact_finite_endpoint": True,
        "warning": (
            "This solver is restricted to the declared three-c-level, "
            "a in {-t,0,+t} model and bounded path length. It is not a "
            "general attack for arbitrary rational alphabets."
        ),
    }


def recover_equivalent_preimage_state_dp(
    start: EulerState,
    alphabet: Sequence[Control],
    length: int,
    target: FiniteRollingPathEndpoint,
    *,
    max_states_per_layer: int = 1_000_000,
) -> dict[str, object]:
    """Generic same-length preimage search for any fixed finite alphabet.

    This uses the state-aware exact-formal DP from rolling_path_attacks. It
    merges only equal current Euler states and equal exact formal accumulated
    translations, then compares one representative per final DP state with
    the requested fixed-point endpoint. It does not require the three-level
    gauge linear system, but its state-space dimension grows with the number
    of distinct arctangent parameters in the fixed alphabet.
    """
    from .rolling_path_attacks import state_aware_dp_endpoint_census

    initial, controls = _normalise_inputs(start, alphabet, length)
    if not isinstance(target, FiniteRollingPathEndpoint):
        raise TypeError("target must be a FiniteRollingPathEndpoint")
    if not isinstance(max_states_per_layer, int) or max_states_per_layer < 1:
        raise ValueError("max_states_per_layer must be a positive integer")

    census = state_aware_dp_endpoint_census(
        initial,
        controls,
        length,
        max_states_per_layer=max_states_per_layer,
    )
    target_repr = repr(target.key())
    match = next(
        (
            entry for entry in census["endpoint_witnesses"]
            if entry["endpoint_key"] == target_repr
        ),
        None,
    )
    if match is None:
        raise ValueError("target endpoint is not reachable from the declared input")
    word = tuple(
        (axis, Fraction(parameter[0], parameter[1]))
        for axis, parameter in match["word"]
    )
    if len(word) != length:
        raise AssertionError("generic DP returned a witness of the wrong length")
    if finite_path_endpoint(initial, word).key() != target.key():
        raise AssertionError("generic DP witness failed exact finite-endpoint verification")
    return {
        "attack": "generic state-aware exact-formal DP preimage search",
        "length": length,
        "alphabet_size": len(controls),
        "dp_states_by_layer": census["dp_states_by_layer"],
        "final_dp_states": census["final_dp_states"],
        "distinct_finite_endpoints": census["distinct_finite_endpoints"],
        "recovered_word": [
            [axis, [parameter.numerator, parameter.denominator]]
            for axis, parameter in word
        ],
        "verified_exact_finite_endpoint": True,
        "warning": (
            "The algorithm is polynomial in path length for a fixed finite "
            "alphabet and fixed formal parameter set, but the polynomial "
            "degree grows with the number of independent formal coefficients. "
            "This is not a uniform bound when the alphabet grows with the "
            "security parameter."
        ),
    }
