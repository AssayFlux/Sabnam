"""Exact classical attack baselines for SABNAM finite path-word experiments.

This module is deliberately an attack harness, not a cryptographic primitive.
It measures bounded word reconstruction over a finite unit-quaternion alphabet.
All arithmetic is exact over Fraction; no floating-point tolerances are used.
"""
from __future__ import annotations

from fractions import Fraction
from itertools import product
from typing import Sequence

from .crypto_research import (
    IDENTITY,
    Quaternion,
    conjugate,
    multiply,
    norm_squared,
    path_endpoint,
)


def _validate_alphabet(alphabet: Sequence[Quaternion]) -> None:
    if not alphabet:
        raise ValueError("alphabet must not be empty")
    if any(norm_squared(q) != 1 for q in alphabet):
        raise ValueError("every alphabet element must be an exact unit quaternion")


def _validate_length(length: int) -> None:
    if not isinstance(length, int) or isinstance(length, bool) or length < 0:
        raise ValueError("length must be a non-negative integer")


def exhaustive_preimages(
    alphabet: Sequence[Quaternion], length: int, target: Quaternion
) -> list[tuple[int, ...]]:
    """Recover every exact-length word with the requested endpoint."""
    _validate_alphabet(alphabet)
    _validate_length(length)
    return [
        tuple(word)
        for word in product(range(len(alphabet)), repeat=length)
        if path_endpoint(alphabet, word) == target
    ]


def meet_in_middle_preimages(
    alphabet: Sequence[Quaternion],
    length: int,
    target: Quaternion,
    *,
    max_results: int | None = None,
) -> list[tuple[int, ...]]:
    """Recover equivalent words using a balanced exact meet-in-the-middle search.

    For a word split as prefix || suffix, endpoint = S * P. Therefore
    S = target * inverse(P). The returned words need not equal an original
    secret word; any exact preimage is a successful reconstruction.
    """
    _validate_alphabet(alphabet)
    _validate_length(length)
    if max_results is not None and (
        not isinstance(max_results, int)
        or isinstance(max_results, bool)
        or max_results < 1
    ):
        raise ValueError("max_results must be a positive integer or None")

    left_length = length // 2
    right_length = length - left_length

    left_by_endpoint: dict[Quaternion, list[tuple[int, ...]]] = {}
    for word in product(range(len(alphabet)), repeat=left_length):
        endpoint = path_endpoint(alphabet, word)
        left_by_endpoint.setdefault(endpoint, []).append(tuple(word))

    right_by_endpoint: dict[Quaternion, list[tuple[int, ...]]] = {}
    for word in product(range(len(alphabet)), repeat=right_length):
        endpoint = path_endpoint(alphabet, word)
        right_by_endpoint.setdefault(endpoint, []).append(tuple(word))

    matches: list[tuple[int, ...]] = []
    for prefix_endpoint, prefixes in left_by_endpoint.items():
        required_suffix = multiply(target, conjugate(prefix_endpoint))
        for suffix in right_by_endpoint.get(required_suffix, ()):
            for prefix in prefixes:
                matches.append(prefix + suffix)
                if max_results is not None and len(matches) >= max_results:
                    return matches
    return matches


def endpoint_collision_report(
    alphabet: Sequence[Quaternion], length: int
) -> dict[str, int]:
    """Return exact counts for the bounded endpoint map at one word length."""
    _validate_alphabet(alphabet)
    _validate_length(length)

    multiplicities: dict[Quaternion, int] = {}
    total_words = len(alphabet) ** length
    for word in product(range(len(alphabet)), repeat=length):
        endpoint = path_endpoint(alphabet, word)
        multiplicities[endpoint] = multiplicities.get(endpoint, 0) + 1

    distinct = len(multiplicities)
    collision_excess = total_words - distinct
    return {
        "length": length,
        "alphabet_size": len(alphabet),
        "total_words": total_words,
        "distinct_endpoints": distinct,
        "collision_excess": collision_excess,
        "maximum_preimage_count": max(multiplicities.values(), default=0),
    }


def bounded_generator_order(
    generator: Quaternion, *, order_limit: int
) -> int | None:
    """Return exact element order if <= order_limit; otherwise None.

    None does not prove infinite order; it only means no identity power was
    found within the supplied bound.
    """
    if norm_squared(generator) != 1:
        raise ValueError("generator must be an exact unit quaternion")
    if (
        not isinstance(order_limit, int)
        or isinstance(order_limit, bool)
        or order_limit < 1
    ):
        raise ValueError("order_limit must be a positive integer")

    value = IDENTITY
    for order in range(1, order_limit + 1):
        value = multiply(generator, value)
        if value == IDENTITY:
            return order
    return None



RationalTranslation = tuple[Fraction, Fraction]


def translation_endpoint(
    alphabet: Sequence[RationalTranslation], word: Sequence[int]
) -> RationalTranslation:
    """Compose closed-loop translations; the group law is vector addition."""
    if not alphabet:
        raise ValueError("translation alphabet must not be empty")
    x = Fraction(0)
    y = Fraction(0)
    for vector in alphabet:
        if len(vector) != 2:
            raise ValueError("each translation must have two coordinates")
        if not all(isinstance(value, (int, Fraction)) for value in vector):
            raise TypeError("translation coordinates must be exact rational values")
    for index in word:
        if not isinstance(index, int) or isinstance(index, bool):
            raise ValueError("word indices must be integers")
        if index < 0 or index >= len(alphabet):
            raise ValueError("word contains an invalid translation index")
        x += Fraction(alphabet[index][0])
        y += Fraction(alphabet[index][1])
    return x, y


def recover_two_translation_generator_preimage(
    alphabet: Sequence[RationalTranslation],
    target: RationalTranslation,
    *,
    length: int | None = None,
) -> tuple[int, ...] | None:
    """Recover a canonical equivalent word for two rational translation blocks.

    With a declared length, solve n0+n1=length and
    n0*v0+n1*v1=target. Without a length, solve the 2x2 rational system.
    This is an exact polynomial-time attack on the two-generator,
    translation-only closed-loop restriction; it is not a general attack on
    arbitrary rolling paths.
    """
    if len(alphabet) != 2:
        raise ValueError("exactly two translation generators are required")
    if any(len(vector) != 2 for vector in alphabet) or len(target) != 2:
        raise ValueError("translations and target must be two-dimensional")
    if not all(
        isinstance(value, (int, Fraction))
        for vector in (*alphabet, target)
        for value in vector
    ):
        raise TypeError("translation coordinates must be exact rational values")

    v0 = tuple(Fraction(value) for value in alphabet[0])
    v1 = tuple(Fraction(value) for value in alphabet[1])
    t = tuple(Fraction(value) for value in target)

    if length is not None:
        if not isinstance(length, int) or isinstance(length, bool) or length < 0:
            raise ValueError("length must be a non-negative integer")
        difference = (v0[0] - v1[0], v0[1] - v1[1])
        offset = (t[0] - length * v1[0], t[1] - length * v1[1])
        coordinate = 0 if difference[0] != 0 else 1
        if difference[coordinate] == 0:
            if offset != (Fraction(0), Fraction(0)):
                return None
            count0 = 0
        else:
            quotient = offset[coordinate] / difference[coordinate]
            if quotient.denominator != 1:
                return None
            count0 = int(quotient)
        count1 = length - count0
        if count0 < 0 or count1 < 0:
            return None
        if (
            count0 * v0[0] + count1 * v1[0] != t[0]
            or count0 * v0[1] + count1 * v1[1] != t[1]
        ):
            return None
    else:
        determinant = v0[0] * v1[1] - v1[0] * v0[1]
        if determinant == 0:
            return None
        n0 = (t[0] * v1[1] - v1[0] * t[1]) / determinant
        n1 = (v0[0] * t[1] - t[0] * v0[1]) / determinant
        if n0.denominator != 1 or n1.denominator != 1:
            return None
        count0, count1 = int(n0), int(n1)
        if count0 < 0 or count1 < 0:
            return None

    return (0,) * count0 + (1,) * count1
