"""Test generic state-aware DP preimage recovery on wider fixed alphabets."""
from __future__ import annotations

from fractions import Fraction
import json
import time

from sabnam.rolling_path_reconstruction import (
    recover_equivalent_preimage_state_dp,
)
from sabnam.rolling_path_words import finite_path_endpoint


def run_case(steps, length):
    zero = Fraction(0)
    start = (zero, zero, zero)
    alphabet = tuple(
        (axis, sign * step)
        for axis in range(3)
        for step in steps
        for sign in (1, -1)
    )
    word = tuple(
        alphabet[(index * 7 + 3) % len(alphabet)]
        for index in range(length)
    )
    target = finite_path_endpoint(start, word)
    started = time.perf_counter()
    result = recover_equivalent_preimage_state_dp(
        start, alphabet, length, target, max_states_per_layer=100_000
    )
    elapsed = time.perf_counter() - started
    recovered = tuple(
        (axis, Fraction(parameter[0], parameter[1]))
        for axis, parameter in result["recovered_word"]
    )
    if finite_path_endpoint(start, recovered).key() != target.key():
        raise AssertionError("generic DP preimage failed exact endpoint verification")
    return {
        "alphabet_size": len(alphabet),
        "length": length,
        "total_words": len(alphabet) ** length,
        "final_dp_states": result["final_dp_states"],
        "distinct_finite_endpoints": result["distinct_finite_endpoints"],
        "dp_states_by_layer": result["dp_states_by_layer"],
        "elapsed_seconds": round(elapsed, 6),
        "verified_exact_finite_endpoint": result["verified_exact_finite_endpoint"],
        "recovered_word": result["recovered_word"],
    }


def main() -> None:
    configurations = (
        {
            "name": "12_controls",
            "steps": (Fraction(1, 5000), Fraction(1, 7000)),
            "length": 5,
        },
        {
            "name": "18_controls",
            "steps": (
                Fraction(1, 5000),
                Fraction(1, 7000),
                Fraction(1, 9000),
            ),
            "length": 4,
        },
    )
    results = []
    for configuration in configurations:
        result = run_case(configuration["steps"], configuration["length"])
        result["configuration"] = configuration["name"]
        results.append(result)
    print(json.dumps({
        "experiment": "generic_fixed_alphabet_state_aware_preimage_attack",
        "max_states_per_layer": 100_000,
        "results": results,
        "interpretation": (
            "Each recovered word is verified against all twelve finite endpoint "
            "integers. The experiment covers fixed alphabets only."
        ),
    }, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
