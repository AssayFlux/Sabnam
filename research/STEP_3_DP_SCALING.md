# SABNAM Cryptographic Research — Step 3: Scaling and Parameter Stress

**Branch:** `Publication/Cryptographic-Capabilities/v0.1.1`  
**Date:** 2026-12-07  
**Status:** benchmark, CI integration and exact-head execution complete  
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

Each run has a hard cap of 100,000 DP states per layer. The DP implementation now enforces this cap during insertion, before adding a new unique state beyond the configured limit. The benchmark records total words, state count at every layer, distinct finite endpoints, maximum endpoint multiplicity, collision excess, wall-clock time and peak traced Python allocation. The workflow saves the JSON output as `benchmark-results/rolling-path-dp-scaling.json`.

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


## Measured results — exact-head CI

The first sweep completed on branch head `6538f37a0a495e1c2fd48297a13874c324e76a6a` in [GitHub Actions run 47753209894](https://github.com/AssayFlux/Sabnam/actions/runs/47753209894). All four Python matrix jobs succeeded. Python 3.12 reported **236 passed in 1.51 seconds**; both the Step 2 attack and Step 3 scaling benchmark completed successfully.

| Alphabet | Length | Total words | Final DP states / endpoints | Max endpoint multiplicity | Wall time (s) | Peak traced allocation |
|---:|---:|---:|---:|---:|---:|---:|
| 6 | 1 | 6 | 6 | 1 | 0.0046 | 16 KB |
| 6 | 2 | 36 | 22 | 2 | 0.0272 | 64 KB |
| 6 | 3 | 216 | 46 | 12 | 0.0915 | 160 KB |
| 6 | 4 | 1,296 | 70 | 56 | 0.2038 | 301 KB |
| 6 | 5 | 7,776 | 94 | 240 | 0.3672 | 370 KB |
| 6 | 6 | 46,656 | 118 | 1,570 | 0.5700 | 401 KB |
| 6 | 7 | 279,936 | 142 | 9,618 | 0.8458 | 512 KB |
| 12 | 1 | 12 | 12 | 1 | 0.0086 | 21 KB |
| 12 | 2 | 144 | 76 | 4 | 0.0990 | 149 KB |
| 12 | 3 | 1,728 | 300 | 24 | 0.6383 | 815 KB |
| 12 | 4 | 20,736 | 972 | 224 | 2.9238 | 2.93 MB |
| 12 | 5 | 248,832 | 2,988 | 1,920 | 10.9365 | 10.72 MB |
| 18 | 1 | 18 | 18 | 1 | 0.0126 | 26 KB |
| 18 | 2 | 324 | 162 | 6 | 0.2071 | 326 KB |
| 18 | 3 | 5,832 | 954 | 36 | 2.0366 | 2.59 MB |
| 18 | 4 | 104,976 | 4,914 | 504 | 14.3567 | 15.51 MB |

*Memory values are rounded from peak traced Python allocations; they are not total process RSS. Wall times are specific to this CI runner.*

### Findings

1. **The six-control result is unusually compressible.** From length 1 to 7, the final DP state count rises from 6 to 142 while the number of words rises from 6 to 279,936. This is strong evidence of large exact prefix equivalence classes for this highly restricted alphabet.
2. **Wider alphabets weaken the compression sharply.** At length five with 12 controls, 248,832 words produce 2,988 final states and take about 10.94 seconds. At length four with 18 controls, 104,976 words produce 4,914 states and take about 14.36 seconds.
3. **Cost grows rapidly with alphabet diversity.** The wider runs show steep increases in state count, time and memory. This is consistent with the possibility that the six-control pattern is a special low-diversity case; these measurements are too small to identify an asymptotic growth law.
4. **Collisions remain abundant.** Even the 18-control length-four set has maximum endpoint multiplicity 504. These are collisions in the declared finite endpoint map, not evidence of a cryptographic one-way function.

### Step 3 conclusion

The small six-control alphabet admits strong DP compression through length seven. Enlarging the set of rational control values increases the number of distinct DP states and resource cost substantially, but the tested domains still exhibit many collisions and significant merging. **This does not pass a cryptographic security gate.** The next attack must test longer paths and more independently sampled rational parameters, improve resource accounting, and examine whether the state equivalences have a concise algebraic characterization.
