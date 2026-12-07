# SABNAM Cryptographic Research — Step 4: Flat-Direction Path Equivalence

**Branch:** `Publication/Cryptographic-Capabilities/v0.1.1`  
**Date:** 2026-12-07  
**Status:** reduction rule and exhaustive regression tests committed and validated on exact branch head `a81a21d3627353ce49e2ce203339d049192b530a`  
**Security claim:** none

## Mathematical observation

The local translational connection on the declared smooth point-contact chart has curvature components

[
F_{ab}=0,qquad F_{bc}=0,qquad
F_{ac}=(-cos c,-sin c)^T.
]

The translation fibre is abelian, so on a simply connected chart the vanishing mixed curvature components imply that the line integral around any coordinate rectangle in the ((a,b)) or ((b,c)) plane is zero. Consequently, a (b)-coordinate edge can be commuted past an (a)- or (c)-coordinate edge without changing the exact integrated translation. This does **not** hold generally for an (a/c) swap because (F_{ac}
e0).

## Implemented reduction

`reduce_flat_b_coordinate_controls(start, controls)` applies the following exact rewrite:

1. Move every (b)-axis control to the end, preserving the order of the non-(b) controls.
2. Replace the sequence of (b)-axis controls by one edge to its final target; omit it if the final (b) coordinate equals the initial value.
3. In the remaining (a/c) sequence, remove zero-length coordinate edges.
4. Telescope consecutive same-axis edges, removing the combined edge if it returns to its pre-edge coordinate.
5. Preserve the order of all remaining (a/c) controls.

The result is a chart-local reduced representative. It is not claimed to be a complete normal form for all possible (a/c) integral identities.

## Correctness tests

The new tests compare exact symbolic endpoint keys before and after reduction, not floating-point approximations. They exhaust:

- all length-four words from the six-control (pm1/5000) alphabet (1,296 words);
- all length-three words from a six-control alphabet with two distinct rational magnitudes (216 words).

The exact path endpoint is checked for every original/reduced pair. This validates the rewrite on these finite test sets and catches implementation mistakes; the mathematical basis remains the local curvature calculation and the chart assumptions.

## Cryptanalytic significance

This is an additional deterministic equivalent-preimage attack: for a public path word, it constructs a shorter word with the same exact symbolic endpoint whenever the reduction applies. It exposes a structural redundancy in the input representation. It does not alone prove that every endpoint is easy to invert, nor does it establish a general complexity bound.

The reduction also explains why the three-axis six-control DP can merge many paths: (b)-axis history can be moved out of the interleaved (a/c) sequence. A future security design cannot count raw path words as independent secret candidates.

## Reproduction

```bash
python -m pytest tests/test_rolling_path_words.py
```

## Decision

This result is further negative evidence against the current path-word representation as a cryptographic one-way candidate. It does not rule out every possible construction derived from the mechanics, but any new candidate must first quotient out this exact equivalence and then survive attacks on the remaining (a/c) path problem.


## Validation result

The exact-head workflow [47753736223](https://github.com/AssayFlux/Sabnam/actions/runs/47753736223) completed successfully across Python 3.10, 3.11, 3.12 and 3.13. Python 3.12 reported **238 passed in 3.28 seconds**. The two new exhaustive exact-symbolic equivalence tests passed, covering 1,296 six-control length-four words and 216 words over two rational magnitudes.

The state-aware DP and scaling steps also completed successfully on Python 3.12. The DP layer state cap is now enforced during insertion, before adding a new unique state beyond the configured limit.
