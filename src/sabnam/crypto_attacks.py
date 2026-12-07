"""Exact classical attack baselines for SABNAM finite path-word experiments.

This module is deliberately an attack harness, not a cryptographic primitive.
It measures bounded word reconstruction over a finite unit-quaternion alphabet.
All arithmetic is exact over Fraction; no floating-point tolerances are used.
"""
from __future__ import annotations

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
