# SABNAM Cryptographic Research — Step 2: State-Aware Reconstruction

**Branch:** `Publication/Cryptographic-Capabilities/v0.1.1`  
**Date:** 2026-12-07  
**Status:** implementation and regression tests added; execution on the final branch head is pending  
**Security claim:** none

## Objective

Step 2 tests whether the finite rolling-path endpoint map admits a useful reconstruction attack when its state-dependent transition structure is modelled correctly. This deliberately does **not** reuse the ordinary quaternion-group meet-in-the-middle join.

## Why ordinary meet-in-the-middle is not valid here

For a prefix (P), the displacement contributed by a suffix (S) depends on the Euler state reached by (P). Therefore a suffix cannot be assigned one state-independent group endpoint and joined against a prefix by ordinary endpoint subtraction. Any future MITM design must derive and test a state-aware transition representation first.

## Implemented attack: layered dynamic programming

The new module `src/sabnam/rolling_path_attacks.py` implements a layered DP. Its state is

[
(a,b,c,Delta x_{mathrm{formal}},Delta y_{mathrm{formal}}),
]

where ((a,b,c)) is the current rational half-angle Euler state and the two displacement components are the exact formal scalar representations used by the current implementation.

For every layer and every allowed control:

1. Evaluate the coordinate-edge integral from the actual current Euler state.
2. Update the selected Euler coordinate to the control's target.
3. Add the exact formal displacement.
4. Merge prefixes only when the resulting Euler state and both formal displacement components are equal.
5. Retain a path count and one witness per merged DP state.
6. At the final layer, evaluate one witness per DP state through the declared finite endpoint function and aggregate counts by canonical finite endpoint.

This merge is sound for the implemented formal representation: equal DP states have the same current mechanics state and accumulated formal displacement, so every future suffix produces the same formal result. It is not a complete semantic equality test for arbitrary real arctangent identities.

## Reproduction

From the repository root:

```bash
python -m pytest tests/test_rolling_path_words.py
python benchmarks/rolling_path_state_dp_attack.py
```

The regression test compares the DP endpoint counts with the independent exhaustive finite-endpoint census at lengths zero through three. A second test checks that the explicit per-layer state cap is enforced.

The benchmark uses the same six-control (pm 1/5000) alphabet and lengths one through four as Step 1. It records DP states by layer, represented prefix counts, final endpoint multiplicities and collision excess. It has a hard state cap so an unexpectedly large run fails explicitly rather than consuming unbounded resources.

## Interpretation rules

- A successful test means the DP count agrees with exhaustive enumeration on the tested bounded cases; it is not a complexity result.
- A reduction in DP states would demonstrate exploitable prefix merging for this exact representation, not a general polynomial-time attack.
- If the number of DP states grows close to the number of words, this particular DP does not provide a useful asymptotic speedup.
- The formal symbolic key may miss semantic identities between different arctangent expressions. A later exact algebraic normalization or rigorously bounded interval comparison would be a separate attack.
- The fixed finite endpoint function rounds only after the full path is accumulated. The DP therefore keeps exact formal accumulators and does not incorrectly round each edge independently.

## Current status and next gate

The implementation and regression tests have been committed to this branch. **No benchmark outcome or CI pass is claimed until the exact current branch head has been executed.** After validation, the measured DP-state counts and runtime/memory observations should be added here.

Step 2 does not establish one-wayness, average-case hardness, or post-quantum security. Even if this DP is ineffective, that would only mean this specific attack did not scale on the tested domain. The next work is to test stronger state-aware graph searches, algebraic normalization, broader alphabets and parameter sets, and only then investigate a valid state-aware MITM construction.
