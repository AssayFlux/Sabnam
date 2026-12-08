from fractions import Fraction
from math import atan
import pytest

from sabnam.rolling_holonomy import point_contact_connection_coefficients
from sabnam.rolling_path_words import (
    ExactScalar,
    FINITE_ENDPOINT_FRACTION_BITS,
    FINITE_ENDPOINT_SCALE,
    FINITE_ENDPOINT_BINARY_SIZE,
    FINITE_ENDPOINT_MAGIC,
    FINITE_ENDPOINT_SCHEMA_DOMAIN,
    FINITE_ENDPOINT_SCHEMA_VERSION,
    FiniteRollingPathEndpoint,
    finite_path_endpoint,
    finite_coordinate_path_preimages,
    reduce_consecutive_same_axis_controls,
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
    rows = (matrix[0:3], matrix[3:6], matrix[6:9])
    for i in range(3):
        for j in range(3):
            dot = sum(rows[i][k] * rows[j][k] for k in range(3))
            assert dot == Fraction(int(i == j))
    determinant = (
        matrix[0] * (matrix[4]*matrix[8] - matrix[5]*matrix[7])
        - matrix[1] * (matrix[3]*matrix[8] - matrix[5]*matrix[6])
        + matrix[2] * (matrix[3]*matrix[7] - matrix[4]*matrix[6])
    )
    assert determinant == 1
    a, b, c = state
    sa, ca = 2*a/(1+a*a), (1-a*a)/(1+a*a)
    sb, cb = 2*b/(1+b*b), (1-b*b)/(1+b*b)
    sc, cc = 2*c/(1+c*c), (1-c*c)/(1+c*c)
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
    assert len(endpoint.canonical_bytes()) == FINITE_ENDPOINT_BINARY_SIZE == 298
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
        (oversized, 0, 0, 0, 0, 1, 0, 0, 0), (0, 0), 0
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
    with pytest.raises(ValueError, match="exactly 298 bytes"):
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



def test_finite_endpoint_binary_schema_is_domain_separated_and_versioned():
    zero = Fraction(0)
    endpoint = finite_path_endpoint(
        (zero, zero, zero), ((0, Fraction(1, 3000)),)
    )
    encoded = endpoint.canonical_bytes()
    assert encoded[:8] == FINITE_ENDPOINT_MAGIC
    assert int.from_bytes(encoded[8:10], "big") == FINITE_ENDPOINT_SCHEMA_VERSION
    assert endpoint.canonical_data()["domain"] == FINITE_ENDPOINT_SCHEMA_DOMAIN
    assert endpoint.canonical_data()["schema_version"] == FINITE_ENDPOINT_SCHEMA_VERSION

    foreign_domain = b"OTHERDOM" + encoded[8:]
    with pytest.raises(ValueError, match="domain magic"):
        FiniteRollingPathEndpoint.from_canonical_bytes(foreign_domain)

    unsupported_version = FINITE_ENDPOINT_MAGIC + (FINITE_ENDPOINT_SCHEMA_VERSION + 1).to_bytes(2, "big") + encoded[10:]
    with pytest.raises(ValueError, match="unsupported.*schema version"):
        FiniteRollingPathEndpoint.from_canonical_bytes(unsupported_version)


def test_finite_endpoint_record_rejects_malformed_scalar_counts_and_types():
    with pytest.raises(ValueError, match="exactly 9"):
        FiniteRollingPathEndpoint((0,) * 8, (0, 0), 0)
    with pytest.raises(ValueError, match="exactly 2"):
        FiniteRollingPathEndpoint((0,) * 9, (0,), 0)
    with pytest.raises(TypeError, match="must be integers"):
        FiniteRollingPathEndpoint((0,) * 8 + (1.0,), (0, 0), 0)


def test_exact_symbolic_endpoint_json_has_separate_domain_and_version():
    zero = Fraction(0)
    endpoint = path_endpoint(
        (zero, zero, zero), ((0, Fraction(1, 4000)),)
    )
    data = endpoint.canonical_data()
    assert data["domain"] == "org.assayflux.sabnam.exact-symbolic-endpoint"
    assert data["schema_version"] == 1
    assert b"exact-symbolic-endpoint" in endpoint.canonical_bytes()


def test_finite_endpoint_binary_decoder_rejects_every_truncation_and_trailing_byte():
    endpoint = FiniteRollingPathEndpoint((0,) * 9, (0, 0), 0)
    encoded = endpoint.canonical_bytes()
    assert len(encoded) == FINITE_ENDPOINT_BINARY_SIZE == 298
    for end in range(len(encoded)):
        with pytest.raises(ValueError, match="exactly 298 bytes"):
            FiniteRollingPathEndpoint.from_canonical_bytes(encoded[:end])
    with pytest.raises(ValueError, match="exactly 298 bytes"):
        FiniteRollingPathEndpoint.from_canonical_bytes(encoded + b"\\x00")


def test_finite_endpoint_signed_192_bit_integer_boundaries_round_trip():
    minimum = -(1 << 191)
    maximum = (1 << 191) - 1
    endpoint = FiniteRollingPathEndpoint(
        (minimum, maximum, 0, 1, -1, maximum, minimum, 17, -17),
        (maximum, minimum),
        maximum,
    )
    encoded = endpoint.canonical_bytes()
    assert len(encoded) == 298
    assert FiniteRollingPathEndpoint.from_canonical_bytes(encoded) == endpoint
    too_small = FiniteRollingPathEndpoint((minimum - 1,) + (0,) * 8, (0, 0), 0)
    too_large = FiniteRollingPathEndpoint((maximum + 1,) + (0,) * 8, (0, 0), 0)
    for invalid in (too_small, too_large):
        with pytest.raises(ValueError, match="192-bit"):
            invalid.canonical_bytes()


def test_finite_endpoint_binary_header_mutations_are_rejected():
    endpoint = FiniteRollingPathEndpoint((0,) * 9, (0, 0), 0)
    encoded = endpoint.canonical_bytes()
    for index in range(len(FINITE_ENDPOINT_MAGIC)):
        changed = bytearray(encoded)
        changed[index] ^= 0x01
        with pytest.raises(ValueError, match="domain magic"):
            FiniteRollingPathEndpoint.from_canonical_bytes(bytes(changed))
    for version in (0, FINITE_ENDPOINT_SCHEMA_VERSION + 1, 65535):
        changed = encoded[:8] + version.to_bytes(2, "big") + encoded[10:]
        with pytest.raises(ValueError, match="unsupported.*schema version"):
            FiniteRollingPathEndpoint.from_canonical_bytes(changed)


def test_finite_endpoint_deterministic_randomized_round_trip():
    import random

    rng = random.Random(20261208)
    zero = Fraction(0)
    for _ in range(100):
        start = tuple(
            Fraction(rng.randint(-50, 50), rng.randint(5001, 10000))
            for _ in range(3)
        )
        controls = tuple(
            (rng.randrange(3), Fraction(rng.randint(-50, 50), rng.randint(5001, 10000)))
            for _ in range(rng.randint(0, 12))
        )
        endpoint = finite_path_endpoint(start, controls)
        encoded = endpoint.canonical_bytes()
        assert len(encoded) == 298
        assert FiniteRollingPathEndpoint.from_canonical_bytes(encoded) == endpoint


def test_finite_endpoint_constructor_rejects_bool_and_non_integer_fields():
    invalid_values = (True, False, 1.0, "1", None)
    for value in invalid_values:
        with pytest.raises(TypeError, match="must be integers"):
            FiniteRollingPathEndpoint((0,) * 8 + (value,), (0, 0), 0)
        with pytest.raises(TypeError, match="must be integers"):
            FiniteRollingPathEndpoint((0,) * 9, (value, 0), 0)
        with pytest.raises(TypeError, match="must be integers"):
            FiniteRollingPathEndpoint((0,) * 9, (0, 0), value)
