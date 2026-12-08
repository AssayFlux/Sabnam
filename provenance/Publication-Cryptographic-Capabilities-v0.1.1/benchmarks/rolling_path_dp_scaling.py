"""Bounded scaling study for the state-aware rolling-path DP attack.

The sweep varies both path length and rational control-alphabet size. Every
run has a strict DP-state cap. It reports measured wall time and peak traced
Python allocation, not asymptotic complexity.
"""
from __future__ import annotations

from fractions import Fraction
import json
import time
import tracemalloc

from sabnam.rolling_path_attacks import state_aware_dp_endpoint_census


def make_alphabet(steps: tuple[Fraction, ...]):
    return tuple(
        (axis, sign * step)
        for axis in range(3)
        for step in steps
        for sign in (1, -1)
    )


def measure(start, alphabet, length, max_states):
    tracemalloc.start()
    started = time.perf_counter()
    try:
        result = state_aware_dp_endpoint_census(
            start, alphabet, length, max_states_per_layer=max_states
        )
        elapsed = time.perf_counter() - started
        _, peak_bytes = tracemalloc.get_traced_memory()
        return {
            "status": "completed",
            "length": length,
            "alphabet_size": len(alphabet),
            "total_words": result["total_words"],
            "dp_states_by_layer": result["dp_states_by_layer"],
            "final_dp_states": result["final_dp_states"],
            "distinct_finite_endpoints": result["distinct_finite_endpoints"],
            "maximum_endpoint_multiplicity": result["maximum_endpoint_multiplicity"],
            "collision_excess": result["collision_excess"],
            "elapsed_seconds": round(elapsed, 6),
            "peak_traced_bytes": peak_bytes,
        }
    except RuntimeError as exc:
        elapsed = time.perf_counter() - started
        _, peak_bytes = tracemalloc.get_traced_memory()
        return {
            "status": "state_cap_reached",
            "length": length,
            "alphabet_size": len(alphabet),
            "elapsed_seconds": round(elapsed, 6),
            "peak_traced_bytes": peak_bytes,
            "reason": str(exc),
        }
    finally:
        tracemalloc.stop()


def main() -> None:
    zero = Fraction(0)
    start = (zero, zero, zero)
    configurations = (
        {
            "name": "baseline_6_controls",
            "steps": (Fraction(1, 5000),),
            "lengths": (1, 2, 3, 4, 5, 6, 7),
        },
        {
            "name": "expanded_12_controls",
            "steps": (Fraction(1, 5000), Fraction(1, 7000)),
            "lengths": (1, 2, 3, 4, 5),
        },
        {
            "name": "expanded_18_controls",
            "steps": (
                Fraction(1, 5000),
                Fraction(1, 7000),
                Fraction(1, 9000),
            ),
            "lengths": (1, 2, 3, 4),
        },
    )
    max_states = 100_000
    results = []
    for configuration in configurations:
        alphabet = make_alphabet(configuration["steps"])
        runs = [
            measure(start, alphabet, length, max_states)
            for length in configuration["lengths"]
        ]
        results.append({
            "configuration": configuration["name"],
            "step_parameters": [
                [step.numerator, step.denominator]
                for step in configuration["steps"]
            ],
            "alphabet_size": len(alphabet),
            "max_states_per_layer": max_states,
            "runs": runs,
        })
    print(json.dumps({
        "experiment": "rolling_path_state_aware_dp_scaling",
        "initial_state": [[0, 1], [0, 1], [0, 1]],
        "results": results,
        "interpretation": (
            "Finite measured sweep only. A state-cap event is reported, not "
            "treated as proof of hardness. Timings are environment-specific."
        ),
    }, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
