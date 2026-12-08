"""Exact finite path-word experiments for SABNAM cryptography research.

This module is a mathematical research prototype, NOT production cryptography.
It provides exact rational unit quaternions and finite path composition so that
candidate inverse problems can be tested without floating-point ambiguity.
No security, one-wayness, or post-quantum resistance is claimed.
"""
from __future__ import annotations

from fractions import Fraction
from itertools import product
from typing import Iterable, Sequence

Quaternion = tuple[Fraction, Fraction, Fraction, Fraction]
RationalTriple = tuple[int, int, int]


def _q(values: Iterable[Fraction | int]) -> Quaternion:
    result = tuple(Fraction(v) for v in values)
    if len(result) != 4:
        raise ValueError("a quaternion must have four coordinates")
    return result  # type: ignore[return-value]


IDENTITY: Quaternion = (Fraction(1), Fraction(0), Fraction(0), Fraction(0))


def norm_squared(q: Quaternion) -> Fraction:
    return sum((x * x for x in q), Fraction(0))


def conjugate(q: Quaternion) -> Quaternion:
    return (q[0], -q[1], -q[2], -q[3])


def multiply(a: Quaternion, b: Quaternion) -> Quaternion:
    """Hamilton product a*b, using exact rational arithmetic."""
    a0, a1, a2, a3 = a
    b0, b1, b2, b3 = b
    return _q((
        a0*b0 - a1*b1 - a2*b2 - a3*b3,
        a0*b1 + a1*b0 + a2*b3 - a3*b2,
        a0*b2 - a1*b3 + a2*b0 + a3*b1,
        a0*b3 + a1*b2 - a2*b1 + a3*b0,
    ))


def rational_unit_quaternion(triple: RationalTriple) -> Quaternion:
    """Stereographic rational parametrisation of the unit 3-sphere."""
    a, b, c = (Fraction(v) for v in triple)
    s = a*a + b*b + c*c
    denominator = 1 + s
    result = _q(((1-s)/denominator, 2*a/denominator,
                 2*b/denominator, 2*c/denominator))
    if norm_squared(result) != 1:
        raise ArithmeticError("rational parametrisation failed unit-norm check")
    return result


def make_alphabet(triples: Sequence[RationalTriple]) -> tuple[Quaternion, ...]:
    """Build a deterministic alphabet, rejecting duplicate group elements."""
    alphabet = tuple(rational_unit_quaternion(t) for t in triples)
    if len(set(alphabet)) != len(alphabet):
        raise ValueError("alphabet contains duplicate quaternion elements")
    return alphabet


def path_endpoint(alphabet: Sequence[Quaternion], word: Sequence[int]) -> Quaternion:
    """For (i_1,...,i_L), return q[i_L]*...*q[i_1]."""
    state = IDENTITY
    for index in word:
        if not isinstance(index, int) or index < 0 or index >= len(alphabet):
            raise ValueError("path word contains an invalid alphabet index")
        state = multiply(alphabet[index], state)
    return state


def inverse_word(word: Sequence[int], inverse_indices: Sequence[int]) -> tuple[int, ...]:
    """Reverse a word and replace each symbol by its declared inverse symbol."""
    result = []
    for index in reversed(word):
        if index < 0 or index >= len(inverse_indices):
            raise ValueError("path word contains an invalid alphabet index")
        inverse_index = inverse_indices[index]
        if inverse_index < 0 or inverse_index >= len(inverse_indices):
            raise ValueError("inverse index is outside the declared alphabet")
        result.append(inverse_index)
    return tuple(result)


def enumerate_endpoints(
    alphabet: Sequence[Quaternion], length: int
) -> dict[Quaternion, list[tuple[int, ...]]]:
    """Enumerate all words of exactly length and group endpoint collisions."""
    if length < 0:
        raise ValueError("length must be non-negative")
    result: dict[Quaternion, list[tuple[int, ...]]] = {}
    for word in product(range(len(alphabet)), repeat=length):
        result.setdefault(path_endpoint(alphabet, word), []).append(word)
    return result


def exhaustive_preimages(
    alphabet: Sequence[Quaternion], length: int, target: Quaternion
) -> list[tuple[int, ...]]:
    """Return every word of exactly length mapping to target."""
    return enumerate_endpoints(alphabet, length).get(target, [])
