> **Historical-evidence warning (2026-12-07):** This scaling campaign targeted the previous finite endpoint with the mis-scaled quaternion orientation field. Its finite endpoint measurements must be rerun against the corrected exact SO(3) matrix endpoint before being treated as current evidence. The fixed-alphabet formal-state analysis remains a separate mathematical bound.

# SABNAM Cryptographic Research — Step 7: Longer-Path Reconstruction Scaling

**Branch:** `Publication/Cryptographic-Capabilities/v0.1.1`  
**Date:** 2026-12-07  
**Status:** benchmark and CI integration validated on exact branch head `ada06d2ae8b8a7e683cf681f2a3f82536e1563eb`  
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


## Measured results — exact-head CI

Workflow [47755867679](https://github.com/AssayFlux/Sabnam/actions/runs/47755867679) passed across Python 3.10, 3.11, 3.12 and 3.13. Python 3.12 reported **241 passed**; the Step 2 DP, Step 3 scaling and Step 7 preimage-reconstruction benchmarks all completed successfully.

| Test set | Targets | Recovered | Runtime per target | Largest observed DP layer |
|---|---:|---:|---:|---:|
| All distinct length-four endpoints | 70 | 70 | 4.44–5.43 ms | 46 states |
| Length-five deterministic samples | 5 | 5 | 5.34–5.55 ms | 70 states |
| Length-six deterministic samples | 5 | 5 | 6.10–6.43 ms | 94 states |
| Length-seven deterministic samples | 5 | 5 | 7.20–7.46 ms | 114 states |
| Length-eight deterministic samples | 3 | 3 | 8.39–8.69 ms | 118 states |
| **Total** | **88** | **88** | — | — |

No reconstruction state-cap events occurred. Every recovered witness was checked against the complete finite endpoint tuple, not merely the translation or orientation component.

### Result

The solver reconstructs every distinct output in the complete length-four six-control census and all deterministic samples through length eight. The per-target runtime remains below 9 ms in this CI environment, and the observed reconstruction DP layers remain below 120 states. This is decisive negative evidence against preimage resistance for the tested fixed six-control construction. The longer-length cases are samples, not exhaustive coverage.
