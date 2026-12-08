from fractions import Fraction

import pytest

from sabnam.crypto_attacks import (
    bounded_generator_order,
    endpoint_collision_report,
    exhaustive_preimages as attack_exhaustive_preimages,
    meet_in_middle_preimages,
    recover_two_translation_generator_preimage,
    translation_endpoint,
)
from sabnam.rolling_holonomy import (
    point_contact_connection_coefficients,
    point_contact_curvature_ac,
    point_contact_rectangle_holonomy,
    point_contact_support_point,
    rational_point_contact_rectangle_holonomy,
    flat_point_contact_subchart_potential,
)
from sabnam.crypto_research import (
    IDENTITY,
    conjugate,
    enumerate_endpoints,
    make_alphabet,
    multiply,
    norm_squared,
    path_endpoint,
    rational_unit_quaternion,
)


def test_rational_parametrisation_has_exact_unit_norm():
    for triple in ((0, 0, 0), (1, 0, 0), (1, 2, 3), (-2, 1, 4)):
        q = rational_unit_quaternion(triple)
        assert norm_squared(q) == 1
        assert all(isinstance(x, Fraction) for x in q)


def test_hamilton_product_preserves_unit_norm():
    a = rational_unit_quaternion((1, 2, 0))
    b = rational_unit_quaternion((0, 1, 3))
    assert norm_squared(multiply(a, b)) == 1


def test_conjugate_is_inverse_for_unit_quaternion():
    q = rational_unit_quaternion((2, -1, 3))
    assert multiply(conjugate(q), q) == IDENTITY
    assert multiply(q, conjugate(q)) == IDENTITY


def test_path_composition_uses_chronological_order():
    alphabet = make_alphabet(((1, 0, 0), (0, 1, 0)))
    word = (0, 1)
    expected = multiply(alphabet[1], alphabet[0])
    assert path_endpoint(alphabet, word) == expected


def test_enumeration_records_all_words_and_collisions():
    alphabet = make_alphabet(((0, 0, 0), (1, 0, 0)))
    endpoints = enumerate_endpoints(alphabet, 2)
    assert sum(len(words) for words in endpoints.values()) == 4
    assert path_endpoint(alphabet, (0, 0)) in endpoints


def test_duplicate_alphabet_elements_are_rejected():
    with pytest.raises(ValueError):
        make_alphabet(((0, 0, 0), (0, 0, 0)))


def test_meet_in_middle_finds_equivalent_path_exactly():
    alphabet = make_alphabet(((1, 0, 0), (0, 1, 0), (0, 0, 1)))
    secret = (0, 1, 2, 0, 1)
    target = path_endpoint(alphabet, secret)
    recovered = meet_in_middle_preimages(alphabet, len(secret), target)
    assert recovered
    assert all(path_endpoint(alphabet, word) == target for word in recovered)


def test_meet_in_middle_matches_exhaustive_preimage_set():
    alphabet = make_alphabet(((1, 0, 0), (0, 1, 0)))
    target = path_endpoint(alphabet, (0, 1, 0))
    exhaustive = set(attack_exhaustive_preimages(alphabet, 3, target))
    mitm = set(meet_in_middle_preimages(alphabet, 3, target))
    assert mitm == exhaustive


def test_meet_in_middle_respects_result_limit():
    alphabet = make_alphabet(((0, 0, 0), (1, 0, 0)))
    target = path_endpoint(alphabet, (0, 1))
    recovered = meet_in_middle_preimages(
        alphabet, 2, target, max_results=2
    )
    assert len(recovered) == 2


def test_collision_report_counts_duplicate_endpoints():
    alphabet = make_alphabet(((0, 0, 0), (1, 0, 0)))
    report = endpoint_collision_report(alphabet, 2)
    assert report["total_words"] == 4
    assert report["distinct_endpoints"] == 3
    assert report["collision_excess"] == 1
    assert report["maximum_preimage_count"] == 2


def test_bounded_generator_order_reports_exact_small_order():
    identity = rational_unit_quaternion((0, 0, 0))
    order_four = rational_unit_quaternion((1, 0, 0))
    assert bounded_generator_order(identity, order_limit=4) == 1
    assert bounded_generator_order(order_four, order_limit=4) == 4


def test_bounded_generator_order_does_not_claim_infinite_order():
    generator = rational_unit_quaternion((1, 2, 3))
    assert bounded_generator_order(generator, order_limit=2) is None



def test_point_contact_chart_support_point_and_connection_at_identity():
    assert point_contact_support_point(0.0, 0.0) == (0.0, 0.5, -1.0)
    a_a, a_b, a_c = point_contact_connection_coefficients(0.0, 0.0, 0.0)
    assert a_a == (0.0, -1.0)
    assert a_b == (1.0, 0.0)
    assert a_c == (0.5, 0.0)


def test_point_contact_curvature_is_nonzero_at_identity():
    assert point_contact_curvature_ac(0.0) == (-1.0, 0.0)


def test_closed_orientation_rectangle_has_nonzero_horizontal_holonomy():
    epsilon, delta = 0.02, 0.03
    displacement = point_contact_rectangle_holonomy(epsilon, delta)
    assert displacement[0] < 0.0
    assert displacement[1] < 0.0
    assert abs(displacement[0] + epsilon * delta) < 1e-5



def test_connection_coefficients_differentiate_to_declared_curvature():
    h = 1e-6
    c0 = 0.2
    a_c_plus = point_contact_connection_coefficients(h, 0.0, c0)[2]
    a_c_minus = point_contact_connection_coefficients(-h, 0.0, c0)[2]
    a_a_plus = point_contact_connection_coefficients(0.0, 0.0, c0 + h)[0]
    a_a_minus = point_contact_connection_coefficients(0.0, 0.0, c0 - h)[0]
    derivative_a = tuple(
        (a_c_plus[i] - a_c_minus[i]) / (2.0 * h) for i in range(2)
    )
    derivative_c = tuple(
        (a_a_plus[i] - a_a_minus[i]) / (2.0 * h) for i in range(2)
    )
    finite_difference = tuple(
        derivative_a[i] - derivative_c[i] for i in range(2)
    )
    expected = point_contact_curvature_ac(c0)
    assert all(abs(finite_difference[i] - expected[i]) < 1e-6 for i in range(2))



def test_rational_mechanical_holonomy_has_exact_fraction_encoding():
    epsilon = Fraction(1, 50)
    t = Fraction(1, 200)
    dx, dy = rational_point_contact_rectangle_holonomy(epsilon, t)
    denominator = 1 + t * t
    assert dx == -2 * epsilon * t / denominator
    assert dy == -2 * epsilon * t * t / denominator
    assert isinstance(dx, Fraction)
    assert isinstance(dy, Fraction)


def test_rational_closed_loop_translations_commute():
    first = rational_point_contact_rectangle_holonomy(
        Fraction(1, 50), Fraction(1, 200)
    )
    second = rational_point_contact_rectangle_holonomy(
        Fraction(1, 60), Fraction(1, 240)
    )
    assert (first[0] + second[0], first[1] + second[1]) == (
        second[0] + first[0], second[1] + first[1]
    )



def test_two_generator_translation_attack_recovers_equivalent_word():
    alphabet = (
        rational_point_contact_rectangle_holonomy(
            Fraction(1, 50), Fraction(1, 200)
        ),
        rational_point_contact_rectangle_holonomy(
            Fraction(1, 60), Fraction(1, 240)
        ),
    )
    secret = (1, 0, 1, 1, 0, 1, 1)
    target = translation_endpoint(alphabet, secret)
    recovered = recover_two_translation_generator_preimage(
        alphabet, target, length=len(secret)
    )
    assert recovered is not None
    assert len(recovered) == len(secret)
    assert translation_endpoint(alphabet, recovered) == target


def test_two_generator_translation_attack_without_length():
    alphabet = (
        rational_point_contact_rectangle_holonomy(
            Fraction(1, 50), Fraction(1, 200)
        ),
        rational_point_contact_rectangle_holonomy(
            Fraction(1, 60), Fraction(1, 240)
        ),
    )
    secret = (0, 1, 1, 0, 1)
    target = translation_endpoint(alphabet, secret)
    recovered = recover_two_translation_generator_preimage(alphabet, target)
    assert recovered is not None
    assert translation_endpoint(alphabet, recovered) == target



def test_a_zero_subchart_has_an_exact_endpoint_potential():
    b0, b1, c0, c1 = (
        Fraction(0), Fraction(1, 300), Fraction(-1, 400), Fraction(1, 500)
    )
    start = flat_point_contact_subchart_potential(b0, c0)
    after_b = flat_point_contact_subchart_potential(b1, c0)
    end = flat_point_contact_subchart_potential(b1, c1)

    sin_b0 = 2 * b0 / (1 + b0 * b0)
    sin_b1 = 2 * b1 / (1 + b1 * b1)
    sin_c0 = 2 * c0 / (1 + c0 * c0)
    cos_c0 = (1 - c0 * c0) / (1 + c0 * c0)
    sin_c1 = 2 * c1 / (1 + c1 * c1)
    cos_c1 = (1 - c1 * c1) / (1 + c1 * c1)

    b_edge = (
        (sin_b1 - sin_b0) * cos_c0,
        (sin_b1 - sin_b0) * sin_c0,
    )
    c_edge = (
        (sin_c1 - sin_c0) / 2 + sin_b1 * (cos_c1 - cos_c0),
        (cos_c0 - cos_c1) / 2 + sin_b1 * (sin_c1 - sin_c0),
    )
    assert (after_b[0] - start[0], after_b[1] - start[1]) == b_edge
    assert (end[0] - after_b[0], end[1] - after_b[1]) == c_edge
    assert end[0] - start[0] == b_edge[0] + c_edge[0]
    assert end[1] - start[1] == b_edge[1] + c_edge[1]



def test_illustrative_rational_quaternion_alphabet_has_no_short_collisions():
    alphabet = make_alphabet(((1, 2, 3), (2, 3, 5), (3, 5, 7)))
    for length in range(1, 7):
        endpoints = enumerate_endpoints(alphabet, length)
        assert len(endpoints) == len(alphabet) ** length


def test_illustrative_quaternion_generators_have_no_small_bounded_order():
    alphabet = make_alphabet(((1, 2, 3), (2, 3, 5), (3, 5, 7)))
    assert tuple(
        bounded_generator_order(q, order_limit=100) for q in alphabet
    ) == (None, None, None)
