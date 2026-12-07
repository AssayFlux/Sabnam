from fractions import Fraction
from itertools import product
from math import atan
import pytest

from sabnam.rolling_holonomy import point_contact_connection_coefficients
from sabnam.rolling_path_words import (
    ExactScalar,
    FINITE_ENDPOINT_FRACTION_BITS,
    FINITE_ENDPOINT_SCALE,
    FiniteRollingPathEndpoint,
    finite_path_endpoint,
    finite_coordinate_path_preimages,
    reduce_consecutive_same_axis_controls,
    reduce_flat_b_coordinate_controls,
    rolling_path_gauge_signature,
    EulerState,
    coordinate_edge_displacement,
    coordinate_path_preimages,
    enumerate_coordinate_path_endpoints,
    orientation_matrix,
    path_endpoint,
)


def _angle(parameter: Fraction) -> float:
    return 2.0 * atan(float(parameter))


def _numeric_edge_integral(
    start: EulerState, axis: int, target: Fraction, steps: int = 20000
) -> tuple[float, float]:
    initial = _angle(start[axis])
    final = _angle(target)
    delta = (final - initial) / steps
    total = [0.0, 0.0]
    for index in range(steps):
        coordinates = [_angle(value) for value in start]
        coordinates[axis] = initial + (index + 0.5) * delta
        coefficients = point_contact_connection_coefficients(*coordinates)
        component = coefficients[axis]
        total[0] += component[0] * delta
        total[1] += component[1] * delta
    return total[0], total[1]


@pytest.mark.parametrize("axis", [0, 1, 2])
def test_exact_coordinate_edge_integral_matches_independent_midpoint_quadrature(axis):
    start = (Fraction(1, 2000), Fraction(-1, 3000), Fraction(1, 4000))
    target = Fraction(1, 5000) if axis != 1 else Fraction(-1, 6000)
    exact = coordinate_edge_displacement(start, axis, target)
    numeric = _numeric_edge_integral(start, axis, target)
    assert abs(exact.x.evaluate() - numeric[0]) < 2e-9
    assert abs(exact.y.evaluate() - numeric[1]) < 2e-9


def test_closed_ac_rectangle_matches_curvature_holonomy_exactly():
    ta = Fraction(1, 1000)
    tc = Fraction(1, 2000)
    endpoint = path_endpoint(
        (Fraction(0), Fraction(0), Fraction(0)),
        ((0, ta), (2, tc), (0, Fraction(0)), (2, Fraction(0))),
    )
    sin_c = 2 * tc / (1 + tc * tc)
    cos_c = (1 - tc * tc) / (1 + tc * tc)
    expected_x = ExactScalar(Fraction(0), ((ta, -sin_c),))
    expected_y = ExactScalar(Fraction(0), ((ta, -(1 - cos_c)),))
    assert endpoint.horizontal_translation.x == expected_x
    assert endpoint.horizontal_translation.y == expected_y
    assert endpoint.orientation == (Fraction(1), Fraction(0), Fraction(0), Fraction(0), Fraction(1), Fraction(0), Fraction(0), Fraction(0), Fraction(1))
    assert endpoint.contact_height == 1


def test_reversing_a_coordinate_edge_cancels_its_exact_displacement():
    start = (Fraction(1, 3000), Fraction(-1, 4000), Fraction(1, 5000))
    target = Fraction(-1, 6000)
    endpoint = path_endpoint(start, ((0, target), (0, start[0])))
    assert endpoint.horizontal_translation.x == ExactScalar()
    assert endpoint.horizontal_translation.y == ExactScalar()
    assert endpoint.orientation == orientation_matrix(start)


def test_finite_path_endpoint_has_deterministic_bit_encoding_and_preimages():
    zero = Fraction(0)
    ta, tb, tc = Fraction(1, 1000), Fraction(-1, 1200), Fraction(1, 1500)
    alphabet = ((0, ta), (1, tb), (2, tc), (0, zero), (1, zero), (2, zero))
    secret = (alphabet[0], alphabet[2], alphabet[1])
    target = path_endpoint((zero, zero, zero), secret)
    assert target.canonical_bytes() == target.canonical_bytes()
    assert secret in coordinate_path_preimages(
        (zero, zero, zero), alphabet, len(secret), target
    )
    enumerated = enumerate_coordinate_path_endpoints(
        (zero, zero, zero), alphabet, len(secret)
    )
    assert target.formal_key() in enumerated


def test_orientation_matrix_is_exact_rational_rotation():
    state = (Fraction(1, 1000), Fraction(-1, 2000), Fraction(1, 3000))
    matrix = orientation_matrix(state)
    assert len(matrix) == 9
    # Exact row orthonormality and determinant +1.
    rows = (matrix[0:3], matrix[3:6], matrix[6:9])
    for i in range(3):
        for j in range(3):
            dot = sum(rows[i][k] * rows[j][k] for k in range(3))
            assert dot == Fraction(int(i == j))
    a, b, c = state
    sa, ca = (2*a/(1+a*a), (1-a*a)/(1+a*a))
    sb, cb = (2*b/(1+b*b), (1-b*b)/(1+b*b))
    sc, cc = (2*c/(1+c*c), (1-c*c)/(1+c*c))
    expected_det = (
        matrix[0] * (matrix[4]*matrix[8] - matrix[5]*matrix[7])
        - matrix[1] * (matrix[3]*matrix[8] - matrix[5]*matrix[6])
        + matrix[2] * (matrix[3]*matrix[7] - matrix[4]*matrix[6])
    )
    assert expected_det == 1
    # Independent closed-form Rz(c) Ry(b) Rx(a) entries.
    assert matrix == (
        cc*cb, cc*sb*sa-sc*ca, cc*sb*ca+sc*sa,
        sc*cb, sc*sb*sa+cc*ca, sc*sb*ca-cc*sa,
        -sb, cb*sa, cb*ca,
    )

def test_fixed_point_endpoint_is_canonical_finite_integer_record():
    zero = Fraction(0)
    word = ((0, Fraction(1, 2000)), (2, Fraction(1, 3000)),
            (0, zero), (2, zero))
    endpoint = finite_path_endpoint((zero, zero, zero), word)
    assert isinstance(endpoint, FiniteRollingPathEndpoint)
    assert len(endpoint.orientation_matrix_q) == 9
    assert len(endpoint.horizontal_translation_q) == 2
    assert all(isinstance(value, int) for value in endpoint.orientation_matrix_q)
    assert all(isinstance(value, int) for value in endpoint.horizontal_translation_q)
    assert isinstance(endpoint.contact_height_q, int)
    assert endpoint.canonical_data()["fraction_bits"] == FINITE_ENDPOINT_FRACTION_BITS
    assert len(endpoint.canonical_bytes()) == 12 * 24
    assert endpoint.canonical_bytes() == finite_path_endpoint(
        (zero, zero, zero), word
    ).canonical_bytes()
    assert FINITE_ENDPOINT_SCALE == 1 << 128


def test_finite_endpoint_preimage_search_uses_quantized_endpoint_equality():
    zero = Fraction(0)
    t = Fraction(1, 4000)
    alphabet = ((0, zero), (1, zero), (0, t))
    target_word = ((0, zero), (1, zero))
    target = finite_path_endpoint((zero, zero, zero), target_word)
    preimages = finite_coordinate_path_preimages(
        (zero, zero, zero), alphabet, 2, target
    )
    assert target_word in preimages
    assert ((1, zero), (0, zero)) in preimages
    assert all(
        finite_path_endpoint((zero, zero, zero), word).key() == target.key()
        for word in preimages
    )


def test_finite_endpoint_enforces_word_and_rational_input_bounds():
    zero = Fraction(0)
    with pytest.raises(ValueError, match="word length"):
        finite_path_endpoint((zero, zero, zero), ((0, zero),) * 65)
    with pytest.raises(ValueError, match="denominator exceeds"):
        finite_path_endpoint(
            (zero, zero, zero), ((0, Fraction(1, 1 << 17)),)
        )


def test_finite_endpoint_fixed_point_values_are_bounded_and_stable():
    zero = Fraction(0)
    endpoint = finite_path_endpoint(
        (zero, zero, zero),
        ((0, Fraction(1, 1000)), (2, Fraction(-1, 2000))),
    )
    assert all(abs(value) < 2 * FINITE_ENDPOINT_SCALE
               for value in endpoint.horizontal_translation_q)
    assert abs(endpoint.contact_height_q) < 2 * FINITE_ENDPOINT_SCALE
    assert abs(endpoint.orientation_matrix_q[0]) <= FINITE_ENDPOINT_SCALE

def test_fixed_point_attack_exposes_same_coordinate_endpoint_equivalence():
    zero = Fraction(0)
    t = Fraction(1, 5000)
    alphabet = ((0, t), (0, -t))
    positive_endpoint_word = ((0, t), (0, t))
    alternate_positive_preimage = ((0, -t), (0, t))
    target = finite_path_endpoint(
        (zero, zero, zero), positive_endpoint_word
    )
    preimages = finite_coordinate_path_preimages(
        (zero, zero, zero), alphabet, 2, target
    )
    assert positive_endpoint_word in preimages
    assert alternate_positive_preimage in preimages
    assert len(preimages) == 2

def test_finite_endpoint_binary_encoder_rejects_signed_192_bit_overflow():
    oversized = 1 << 191
    endpoint = FiniteRollingPathEndpoint(
        (oversized, 0, 0, 0, 1, 0, 0, 0, 1), (0, 0), 0
    )
    with pytest.raises(ValueError, match="192-bit"):
        endpoint.canonical_bytes()

def test_finite_endpoint_binary_encoding_round_trips_and_rejects_bad_lengths():
    zero = Fraction(0)
    endpoint = finite_path_endpoint(
        (zero, zero, zero),
        ((0, Fraction(1, 3000)), (2, Fraction(-1, 4000))),
    )
    encoded = endpoint.canonical_bytes()
    decoded = FiniteRollingPathEndpoint.from_canonical_bytes(encoded)
    assert decoded == endpoint
    with pytest.raises(ValueError, match="exactly 288 bytes"):
        FiniteRollingPathEndpoint.from_canonical_bytes(encoded[:-1])
    with pytest.raises(TypeError, match="must be bytes"):
        FiniteRollingPathEndpoint.from_canonical_bytes(bytearray(encoded))

def test_consecutive_same_axis_reduction_preserves_exact_symbolic_endpoint():
    start = (
        Fraction(1, 4000),
        Fraction(-1, 5000),
        Fraction(1, 6000),
    )
    controls = (
        (0, Fraction(1, 5000)),
        (0, Fraction(-1, 7000)),
        (1, Fraction(1, 9000)),
        (1, Fraction(-1, 8000)),
        (2, Fraction(1, 10000)),
        (2, Fraction(-1, 11000)),
    )
    reduced = reduce_consecutive_same_axis_controls(controls)
    assert reduced == (
        (0, Fraction(-1, 7000)),
        (1, Fraction(-1, 8000)),
        (2, Fraction(-1, 11000)),
    )
    assert path_endpoint(start, controls).formal_key() == path_endpoint(
        start, reduced
    ).formal_key()
    assert all(
        left[0] != right[0]
        for left, right in zip(reduced, reduced[1:])
    )



def test_state_aware_dp_matches_exhaustive_finite_endpoint_census():
    from sabnam.rolling_path_attacks import state_aware_dp_endpoint_census
    from sabnam.rolling_path_words import enumerate_finite_coordinate_path_endpoints

    zero = Fraction(0)
    t = Fraction(1, 5000)
    alphabet = ((0, t), (0, -t), (1, t), (1, -t), (2, t), (2, -t))
    for length in (0, 1, 2, 3):
        exhaustive = enumerate_finite_coordinate_path_endpoints(
            (zero, zero, zero), alphabet, length
        )
        result = state_aware_dp_endpoint_census(
            (zero, zero, zero), alphabet, length
        )
        assert result["total_words"] == len(alphabet) ** length
        assert result["distinct_finite_endpoints"] == len(exhaustive)
        assert result["collision_excess"] == len(alphabet) ** length - len(exhaustive)


def test_state_aware_dp_respects_layer_state_cap():
    from sabnam.rolling_path_attacks import state_aware_dp_endpoint_census

    zero = Fraction(0)
    t = Fraction(1, 5000)
    alphabet = ((0, t), (1, t), (2, t), (0, -t), (1, -t), (2, -t))
    with pytest.raises(RuntimeError, match="state cap"):
        state_aware_dp_endpoint_census(
            (zero, zero, zero), alphabet, 3, max_states_per_layer=1
        )


def test_flat_b_direction_reduction_preserves_exact_symbolic_endpoint():
    start = (
        Fraction(1, 5000),
        Fraction(-1, 7000),
        Fraction(1, 9000),
    )
    t = Fraction(1, 5000)
    alphabet = (
        (0, t), (0, -t),
        (1, t), (1, -t),
        (2, t), (2, -t),
    )
    # Exhaust all four-edge words: b edges commute across a/c edges because
    # F_ab = F_bc = 0 on this chart; the a/c order is deliberately preserved.
    for word in product(alphabet, repeat=4):
        reduced = reduce_flat_b_coordinate_controls(start, word)
        assert path_endpoint(start, word).formal_key() == path_endpoint(
            start, reduced
        ).formal_key()


def test_flat_b_direction_reduction_handles_multiple_rational_targets():
    start = (
        Fraction(-1, 8000),
        Fraction(1, 9000),
        Fraction(-1, 10000),
    )
    steps = (Fraction(1, 5000), Fraction(-1, 7000))
    alphabet = tuple(
        (axis, step)
        for axis in (0, 1, 2)
        for step in steps
    )
    for word in product(alphabet, repeat=3):
        reduced = reduce_flat_b_coordinate_controls(start, word)
        assert path_endpoint(start, word).formal_key() == path_endpoint(
            start, reduced
        ).formal_key()


def test_gauge_reduced_signature_matches_exact_path_endpoint_exhaustively():
    zero = Fraction(0)
    t = Fraction(1, 5000)
    alphabet = (
        (0, t), (0, -t),
        (1, t), (1, -t),
        (2, t), (2, -t),
    )
    start = (Fraction(1, 7000), Fraction(-1, 8000), Fraction(1, 9000))
    for word in product(alphabet, repeat=3):
        final_state, translation, level_deltas = rolling_path_gauge_signature(
            start, word
        )
        endpoint = path_endpoint(start, word)
        assert orientation_matrix(final_state) == endpoint.orientation
        assert translation.canonical_data() == (
            endpoint.horizontal_translation.canonical_data()
        )
        reduced = reduce_flat_b_coordinate_controls(start, word)
        assert finite_path_endpoint(start, word).key() == finite_path_endpoint(
            start, reduced
        ).key()
        assert len(level_deltas) <= len(word)


def test_gauge_signature_groups_a_increments_by_current_c_level():
    zero = Fraction(0)
    t = Fraction(1, 5000)
    # These paths have the same final Euler state and the same total a-change
    # at each c level, but use different ordering of the a/c operations.
    first = (
        (0, t), (0, -t), (2, t), (2, zero), (2, -t), (0, t)
    )
    second = (
        (0, t), (2, t), (2, zero), (0, -t), (2, -t), (0, t)
    )
    start = (zero, zero, zero)
    final_1, translation_1, levels_1 = rolling_path_gauge_signature(start, first)
    final_2, translation_2, levels_2 = rolling_path_gauge_signature(start, second)
    assert final_1 == final_2
    assert levels_1 == levels_2
    assert translation_1.canonical_data() == translation_2.canonical_data()
    assert path_endpoint(start, first).formal_key() == path_endpoint(
        start, second
    ).formal_key()


def test_gauge_signature_attack_recovers_same_length_preimages_for_all_small_endpoints():
    from sabnam.rolling_path_reconstruction import (
        recover_equivalent_preimage_three_c_levels,
    )
    from sabnam.rolling_path_words import enumerate_finite_coordinate_path_endpoints

    zero = Fraction(0)
    t = Fraction(1, 5000)
    start = (zero, zero, zero)
    alphabet = (
        (0, t), (0, -t),
        (1, t), (1, -t),
        (2, t), (2, -t),
    )
    for length in (1, 2, 3):
        endpoint_buckets = enumerate_finite_coordinate_path_endpoints(
            start, alphabet, length
        )
        for words in endpoint_buckets.values():
            target = finite_path_endpoint(start, words[0])
            attack = recover_equivalent_preimage_three_c_levels(
                start, alphabet, length, target
            )
            recovered_word = tuple(
                (axis, Fraction(parameter[0], parameter[1]))
                for axis, parameter in attack["word"]
            )
            assert len(recovered_word) == length
            assert finite_path_endpoint(start, recovered_word).key() == target.key()
            assert attack["verified_exact_finite_endpoint"] is True


def test_generic_state_aware_dp_recovers_preimages_for_wider_fixed_alphabets():
    from sabnam.rolling_path_reconstruction import (
        recover_equivalent_preimage_state_dp,
    )

    zero = Fraction(0)
    configurations = (
        (
            (Fraction(1, 5000), Fraction(1, 7000)),
            3,
        ),
        (
            (
                Fraction(1, 5000),
                Fraction(1, 7000),
                Fraction(1, 9000),
            ),
            3,
        ),
    )
    start = (zero, zero, zero)
    for steps, length in configurations:
        alphabet = tuple(
            (axis, sign * step)
            for axis in range(3)
            for step in steps
            for sign in (1, -1)
        )
        word = tuple(alphabet[(index * 5 + 2) % len(alphabet)]
                     for index in range(length))
        target = finite_path_endpoint(start, word)
        attack = recover_equivalent_preimage_state_dp(
            start, alphabet, length, target
        )
        recovered = tuple(
            (axis, Fraction(parameter[0], parameter[1]))
            for axis, parameter in attack["recovered_word"]
        )
        assert len(recovered) == length
        assert finite_path_endpoint(start, recovered).key() == target.key()
        assert attack["verified_exact_finite_endpoint"] is True
