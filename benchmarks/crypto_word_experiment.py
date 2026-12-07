"""Reproducible small-instance study of rational quaternion path words.

This is an illustrative attack benchmark, not a secure parameter set.
Run with: python benchmarks/crypto_word_experiment.py
"""
from __future__ import annotations

from sabnam.crypto_research import (
    enumerate_endpoints,
    make_alphabet,
)
from sabnam.crypto_attacks import bounded_generator_order


GENERATOR_TRIPLES = ((1, 2, 3), (2, 3, 5), (3, 5, 7))


def max_coordinate_bit_length(endpoint) -> int:
    return max(
        max(abs(value.numerator).bit_length(), value.denominator.bit_length())
        for value in endpoint
    )


def main() -> None:
    alphabet = make_alphabet(GENERATOR_TRIPLES)
    print("generator triples:", GENERATOR_TRIPLES)
    print("generator scalar coordinates:", tuple(q[0] for q in alphabet))
    print(
        "bounded orders (limit 100):",
        tuple(bounded_generator_order(q, order_limit=100) for q in alphabet),
    )
    print("L | words | distinct | collisions | max preimages | max coord bits | MITM side")
    for length in range(1, 9):
        endpoints = enumerate_endpoints(alphabet, length)
        words = len(alphabet) ** length
        distinct = len(endpoints)
        maximum_preimages = max(len(preimages) for preimages in endpoints.values())
        max_bits = max(max_coordinate_bit_length(endpoint) for endpoint in endpoints)
        mitm_side = len(alphabet) ** ((length + 1) // 2)
        print(
            f"{length} | {words} | {distinct} | {words-distinct} | "
            f"{maximum_preimages} | {max_bits} | {mitm_side}"
        )


if __name__ == "__main__":
    main()
