# SABNAM Cryptographic Research — Step 7: Longer-Path Reconstruction Scaling

**Branch:** `Publication/Cryptographic-Capabilities/v0.1.1`  
**Date:** 2026-12-07  
**Status:** benchmark and CI integration committed; exact-head results pending  
**Security claim:** none

## Objective

Measure the gauge-signature reconstruction algorithm beyond the exhaustive length-one-through-three regression set. The benchmark tests every distinct endpoint at length four, then deterministic sampled paths at lengths five through eight.

## Experiment

- Alphabet: six controls ((a,pm1/5000),(b,pm1/5000),(c,pm1/5000)).
- Start state: ((0,0,0)).
- Length four: all distinct finite endpoints from the exhaustive (6^4) word set.
- Lengths five, six and seven: five deterministic sampled words per length.
- Length eight: three deterministic sampled words.
- Reconstruction DP cap: 500,000 states per layer.
- Every returned witness is accepted only if its requested length matches and its seven fixed-point endpoint integers exactly equal the target.

The driver is `benchmarks/rolling_path_preimage_reconstruction.py`; CI stores and prints its JSON results.

## Interpretation

- `recovered` means a same-length witness was constructed and bit-for-bit endpoint verification succeeded.
- `state_cap_reached` means the bounded reconstruction search exceeded its configured resource limit. This is not a security result.
- `attack_failure` means the solver did not recover a valid witness despite no state-cap event; CI treats this as a failed benchmark.
- Samples at longer lengths are deterministic reproducibility checks, not a statistical estimate over all possible words.

## Decision

If all length-four targets are reconstructed, the exact finite map is demonstrably invertible in the equivalence-based preimage sense for every output in that finite test set. Longer successful samples provide additional evidence of scalability but do not alone establish a worst-case polynomial bound. No result from this benchmark can establish post-quantum security.
