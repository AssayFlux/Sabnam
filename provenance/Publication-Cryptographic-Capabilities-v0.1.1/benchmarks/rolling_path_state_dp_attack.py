"""Run the state-aware DP attack against the finite rolling-path map."""
from __future__ import annotations

from fractions import Fraction
import json

from sabnam.rolling_path_attacks import state_aware_dp_endpoint_census


def main() -> None:
    zero = Fraction(0)
    step = Fraction(1, 5000)
    alphabet = (
        (0, step), (0, -step),
        (1, step), (1, -step),
        (2, step), (2, -step),
    )
    results = []
    for length in (1, 2, 3, 4):
        result = state_aware_dp_endpoint_census(
            (zero, zero, zero), alphabet, length
        )
        # Keep the benchmark artifact compact; witnesses are available from
        # the API for targeted reconstruction experiments.
        result.pop("endpoint_witnesses", None)
        results.append(result)
    print(json.dumps({
        "experiment": "state_aware_rolling_path_dp_attack",
        "step": [step.numerator, step.denominator],
        "alphabet": [
            [axis, [parameter.numerator, parameter.denominator]]
            for axis, parameter in alphabet
        ],
        "results": results,
        "interpretation": (
            "Compare DP layer sizes and endpoint multiplicities with the "
            "exhaustive census. This is a bounded reconstruction attack, "
            "not a complexity proof."
        ),
    }, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
