"""Small deterministic collision census for finite rolling-path endpoints.

This is a research/attack benchmark, not a security benchmark. It reports
exhaustive endpoint multiplicities for a tiny mixed-axis alphabet.
"""
from __future__ import annotations

from collections import Counter
from fractions import Fraction
from itertools import product
import json

from sabnam.rolling_path_words import (
    enumerate_coordinate_path_endpoints,
    enumerate_finite_coordinate_path_endpoints,
    reduce_consecutive_same_axis_controls,
    FINITE_ENDPOINT_BINARY_SIZE,
    FINITE_ENDPOINT_SCHEMA_DOMAIN,
    FINITE_ENDPOINT_SCHEMA_VERSION,
)


def main() -> None:
    zero = Fraction(0)
    step = Fraction(1, 5000)
    alphabet = (
        (0, step), (0, -step),
        (1, step), (1, -step),
        (2, step), (2, -step),
    )
    start = (zero, zero, zero)
    results = []
    for length in (1, 2, 3):
        endpoints = enumerate_finite_coordinate_path_endpoints(
            start, alphabet, length
        )
        formal_endpoints = enumerate_coordinate_path_endpoints(
            start, alphabet, length
        )
        multiplicities = Counter(len(words) for words in endpoints.values())
        total_words = len(alphabet) ** length
        distinct_endpoints = len(endpoints)
        formal_distinct_endpoints = len(formal_endpoints)
        reduced_forms = {
            reduce_consecutive_same_axis_controls(word)
            for word in product(alphabet, repeat=length)
        }
        results.append({
            "word_length": length,
            "alphabet_size": len(alphabet),
            "total_words": total_words,
            "distinct_endpoints": distinct_endpoints,
            "formal_symbolic_distinct_endpoints": formal_distinct_endpoints,
            "distinct_adjacent_axis_reduced_words": len(reduced_forms),
            "additional_quantization_merges_vs_formal_keys": formal_distinct_endpoints - distinct_endpoints,
            "colliding_words_beyond_first": total_words - distinct_endpoints,
            "maximum_endpoint_multiplicity": max(multiplicities),
            "multiplicity_histogram": {
                str(multiplicity): count
                for multiplicity, count in sorted(multiplicities.items())
            },
        })
    print(json.dumps({
        "experiment": "finite_rolling_path_endpoint_collision_census",
        "fraction_bits": 128,
        "canonical_endpoint_bytes": FINITE_ENDPOINT_BINARY_SIZE,
        "endpoint_domain": FINITE_ENDPOINT_SCHEMA_DOMAIN,
        "endpoint_schema_version": FINITE_ENDPOINT_SCHEMA_VERSION,
        "alphabet": [
            [axis, [parameter.numerator, parameter.denominator]]
            for axis, parameter in alphabet
        ],
        "results": results,
        "warning": (
            "Tiny exhaustive negative-control census only; not a hardness "
            "estimate and not a post-quantum security assessment."
        ),
    }, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
