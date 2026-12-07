from fractions import Fraction

import pytest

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
