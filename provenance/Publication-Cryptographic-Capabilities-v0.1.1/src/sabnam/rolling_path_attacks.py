"""State-aware dynamic-programming attack on finite rolling-path endpoints.

This attack keeps the current Euler state and exact accumulated symbolic
translation. A suffix transition is evaluated from the actual prefix state;
it is never treated as a state-independent group element. Prefixes are merged
only when both their state and exact formal translation syntax agree.
"""
from __future__ import annotations

from collections import defaultdict
from fractions import Fraction
from typing import Sequence

from .rolling_path_words import (
    Control,
    EulerState,
    ExactTranslation,
    coordinate_edge_displacement,
    finite_path_endpoint,
)


def state_aware_dp_endpoint_census(
    start: EulerState,
    alphabet: Sequence[Control],
    length: int,
    *,
    max_states_per_layer: int = 1_000_000,
) -> dict[str, object]:
    """Count equivalent finite-endpoint preimages with state-aware DP.

    The DP state is (Euler coordinates, exact formal x displacement, exact
    formal y displacement). The count records how many prefixes reach that
    exact DP state, while one witness is retained for endpoint encoding.
    This is a sound merge for the implemented formal representation because
    future edge costs depend only on the current Euler state. It is not a
    complete semantic equality test for arbitrary real arctangent identities.
    """
    if not isinstance(length, int) or isinstance(length, bool) or length < 0:
        raise ValueError("length must be a non-negative integer")
    if not isinstance(max_states_per_layer, int) or max_states_per_layer < 1:
        raise ValueError("max_states_per_layer must be a positive integer")
    if not alphabet:
        raise ValueError("control alphabet must not be empty")

    normalized: tuple[Control, ...] = tuple(
        (axis, Fraction(parameter)) for axis, parameter in alphabet
    )
    zero = Fraction(0)
    initial_state = tuple(Fraction(value) for value in start)
    # key -> (number of represented words, one representative word)
    layer: dict[tuple[object, ...], tuple[int, tuple[Control, ...]]] = {
        (initial_state, ExactTranslation().x, ExactTranslation().y): (1, ())
    }
    layer_sizes = [len(layer)]
    total_prefixes = [1]

    for depth in range(length):
        next_layer: dict[
            tuple[object, ...], tuple[int, tuple[Control, ...]]
        ] = {}
        for (state, x_scalar, y_scalar), (count, witness) in layer.items():
            translation = ExactTranslation(x_scalar, y_scalar)
            for axis, target in normalized:
                edge = coordinate_edge_displacement(state, axis, target)
                next_state = list(state)
                next_state[axis] = target
                next_state_tuple = tuple(next_state)
                next_translation = translation + edge
                key = (
                    next_state_tuple,
                    next_translation.x,
                    next_translation.y,
                )
                previous = next_layer.get(key)
                candidate = witness + ((axis, target),)
                if previous is None:
                    if len(next_layer) >= max_states_per_layer:
                        raise RuntimeError(
                            f"DP layer {depth + 1} exceeded state cap "
                            f"{max_states_per_layer}; no extrapolation is justified"
                        )
                    next_layer[key] = (count, candidate)
                else:
                    next_layer[key] = (previous[0] + count, previous[1])
        if len(next_layer) > max_states_per_layer:
            raise RuntimeError(
                f"DP layer {depth + 1} exceeded state cap "
                f"{max_states_per_layer}; no extrapolation is justified"
            )
        layer = next_layer
        layer_sizes.append(len(layer))
        total_prefixes.append(sum(value[0] for value in layer.values()))

    endpoint_counts: dict[tuple[object, ...], int] = defaultdict(int)
    endpoint_witnesses: dict[tuple[object, ...], tuple[Control, ...]] = {}
    for (state, x_scalar, y_scalar), (count, witness) in layer.items():
        endpoint = finite_path_endpoint(initial_state, witness)
        key = endpoint.key()
        endpoint_counts[key] += count
        endpoint_witnesses.setdefault(key, witness)

    multiplicities = list(endpoint_counts.values())
    expected_words = len(normalized) ** length
    represented_words = sum(multiplicities)
    if represented_words != expected_words:
        raise AssertionError(
            f"DP accounted for {represented_words} words, expected {expected_words}"
        )

    return {
        "attack": "state-aware layered dynamic programming",
        "merge_rule": (
            "same current Euler state and same exact formal accumulated "
            "translation syntax"
        ),
        "suffix_handling": (
            "evaluate each next edge from the actual prefix Euler state; "
            "no state-independent suffix/group join"
        ),
        "word_length": length,
        "alphabet_size": len(normalized),
        "total_words": expected_words,
        "dp_states_by_layer": layer_sizes,
        "represented_prefixes_by_layer": total_prefixes,
        "final_dp_states": len(layer),
        "distinct_finite_endpoints": len(endpoint_counts),
        "maximum_endpoint_multiplicity": max(multiplicities, default=0),
        "collision_excess": expected_words - len(endpoint_counts),
        "dp_state_merges": expected_words - len(layer),
        "endpoint_witnesses": [
            {
                "endpoint_key": repr(key),
                "word": [[axis, [parameter.numerator, parameter.denominator]]
                         for axis, parameter in endpoint_witnesses[key]],
                "preimage_count": endpoint_counts[key],
            }
            for key in endpoint_counts
        ],
        "warning": (
            "This is a bounded attack on the declared finite model. Exact "
            "formal-syntax merging is sound for this implementation but is "
            "not a complete semantic equality oracle for real arctangent "
            "expressions. DP may still grow exponentially; no hardness or "
            "post-quantum conclusion follows."
        ),
    }
