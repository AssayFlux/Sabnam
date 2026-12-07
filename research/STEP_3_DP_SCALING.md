# SABNAM Cryptographic Research — Step 3: Scaling and Parameter Stress

**Branch:** `Publication/Cryptographic-Capabilities/v0.1.1`  
**Date:** 2026-12-07  
**Status:** benchmark and CI integration committed; final-head execution pending  
**Security claim:** none

## Objective

Determine whether the bounded state-aware dynamic-programming (DP) attack from Step 2 remains compressed as path length and rational control-alphabet size increase. This is an attack-scaling experiment, not a security proof.

## Experimental design

The benchmark `benchmarks/rolling_path_dp_scaling.py` runs three finite configurations from the zero Euler state:

| Configuration | Control alphabet | Path lengths |
|---|---:|---:|
| Baseline | 6 controls: three axes, each with ±1/5000 | 1–7 |
| Expanded | 12 controls: three axes, each with ±1/5000 and ±1/7000 | 1–5 |
| Wider | 18 controls: three axes, each with ±1/5000, ±1/7000 and ±1/9000 | 1–4 |

Each run has a hard cap of 100,000 DP states per layer. The benchmark records total words, state count at every layer, distinct finite endpoints, maximum endpoint multiplicity, collision excess, wall-clock time and peak traced Python allocation. The workflow saves the JSON output as `benchmark-results/rolling-path-dp-scaling.json`.

## Correctness and scope

The DP merge remains restricted to equal current Euler states and equal exact formal accumulated translations. No approximate float comparison is used for merging. Each final DP state is checked by evaluating a representative path through the finite endpoint function; all represented path counts are checked against the full alphabet-size power.

The benchmark is bounded. A state-cap event means only that this implementation reached its configured resource limit on that input. It is not a proof of hardness. Timings and memory are environment-specific and should not be interpreted as asymptotic complexity.

## Reproduction

```bash
python benchmarks/rolling_path_dp_scaling.py
```

## Decision criteria

- If state counts grow nearly as fast as the number of words, this DP is not providing meaningful asymptotic compression.
- If compression persists, it is still only evidence about this specific finite transition model and does not establish security.
- A failed or capped run must be reported as such; it must never be converted into a security claim.
- Parameter sweeps must preserve the same documented mechanics domain and endpoint encoding. Results from different alphabets must not be conflated.

## Results

Final-head CI execution and measured results will be appended only after the benchmark has completed successfully. Until then, no scaling outcome is claimed.

## Security gate status

This step cannot pass the one-wayness or post-quantum gates. It can only strengthen or weaken confidence in the tested attack model. A construction whose apparent resistance depends on state-space growth is not cryptographically justified without a formal problem definition, security game, reduction or independently reviewed hardness evidence.
