"""Measure same-length preimage reconstruction on longer six-control paths."""
from __future__ import annotations

from fractions import Fraction
import json
import random
import time

from sabnam.rolling_path_reconstruction import (
    recover_equivalent_preimage_three_c_levels,
)
from sabnam.rolling_path_words import (
    enumerate_finite_coordinate_path_endpoints,
    finite_path_endpoint,
)


def run_case(start, alphabet, length, word, max_states):
    target = finite_path_endpoint(start, word)
    started = time.perf_counter()
    try:
        result = recover_equivalent_preimage_three_c_levels(
            start, alphabet, length, target, max_states=max_states
        )
        elapsed = time.perf_counter() - started
        return {
            "status": "recovered",
            "length": length,
            "elapsed_seconds": round(elapsed, 6),
            "dp_states_by_layer": result["reconstruction_dp_states_by_layer"],
            "recovered_word": result["word"],
            "verified": result["verified_exact_finite_endpoint"],
        }
    except RuntimeError as exc:
        elapsed = time.perf_counter() - started
        return {
            "status": "state_cap_reached",
            "length": length,
            "elapsed_seconds": round(elapsed, 6),
            "error_type": type(exc).__name__,
            "error": str(exc),
        }
    except Exception as exc:
        elapsed = time.perf_counter() - started
        return {
            "status": "attack_failure",
            "length": length,
            "elapsed_seconds": round(elapsed, 6),
            "error_type": type(exc).__name__,
            "error": str(exc),
        }


def main() -> None:
    zero = Fraction(0)
    t = Fraction(1, 5000)
    start = (zero, zero, zero)
    alphabet = (
        (0, t), (0, -t),
        (1, t), (1, -t),
        (2, t), (2, -t),
    )
    max_states = 500_000
    results = []

    # Exhaust every distinct target at length four.
    buckets = enumerate_finite_coordinate_path_endpoints(start, alphabet, 4)
    length_four = [
        run_case(start, alphabet, 4, words[0], max_states)
        for words in buckets.values()
    ]
    results.append({
        "sample": "all_distinct_length_4_endpoints",
        "target_count": len(length_four),
        "runs": length_four,
    })

    # Deterministic samples at longer lengths, so the experiment remains
    # bounded while probing whether the reconstruction DP continues to scale.
    rng = random.Random(20261207)
    for length, sample_count in ((5, 5), (6, 5), (7, 5), (8, 3)):
        words = [
            tuple(rng.choice(alphabet) for _ in range(length))
            for _ in range(sample_count)
        ]
        runs = [
            run_case(start, alphabet, length, word, max_states)
            for word in words
        ]
        results.append({
            "sample": f"deterministic_length_{length}_samples",
            "target_count": len(runs),
            "runs": runs,
        })

    all_runs = [
        run
        for group in results
        for run in group["runs"]
    ]
    failures = [run for run in all_runs if run["status"] == "attack_failure"]
    if failures:
        raise SystemExit(
            f"{len(failures)} reconstruction cases failed; inspect benchmark output"
        )

    print(json.dumps({
        "experiment": "gauge_signature_same_length_preimage_reconstruction",
        "step": [t.numerator, t.denominator],
        "alphabet_size": len(alphabet),
        "max_reconstruction_states_per_layer": max_states,
        "results": results,
        "interpretation": (
            "A recovered case is accepted only after exact 168-byte endpoint "
            "equality. A cap or failure is reported explicitly and is not "
            "treated as evidence of hardness."
        ),
    }, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
