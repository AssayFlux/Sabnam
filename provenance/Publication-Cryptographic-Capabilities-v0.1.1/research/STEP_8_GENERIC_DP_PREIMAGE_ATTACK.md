# SABNAM Cryptographic Research — Step 8: Generic Fixed-Alphabet DP Preimage Attack

**Branch:** `Publication/Cryptographic-Capabilities/v0.1.1`  
**Date:** 2026-12-07  
**Status:** generic solver, tests and CI benchmark validated on exact branch head `8e434bab67122d3f18c0c0fcd653da3d71fa149d`  
**Security claim:** none

## Attack

The specialized Step 6 solver used a 3×3 gauge system for the three-level ({-t,0,+t}) family. Step 8 adds a generic alternative:

`recover_equivalent_preimage_state_dp(start, alphabet, length, target)`

It reuses the exact state-aware DP from Step 2, retaining one witness for each merged state. At the final layer it evaluates each witness through the finite endpoint function, locates the requested seven-integer endpoint, and returns a same-length word. It then independently re-evaluates the returned word and requires exact endpoint equality.

This attack does not require a three-c-level matrix inversion or a particular number of rational control magnitudes. It does require a **fixed finite rational alphabet** and remains subject to the explicit per-layer state cap.

## Polynomial state bound for a fixed alphabet

Let (P) be the finite set of rational half-angle parameters used by the fixed alphabet and start state. Each exact translation coordinate has the form

[
r+sum_{pin P}q_p,2arctan(p),
qquad r,q_pinmathbb Q.
]

For a fixed alphabet, the current Euler state belongs to a finite set, and each edge adds one of finitely many rational coefficient vectors. Choose a common denominator (D) for all edge coefficients. After (L) steps, every scaled coefficient is an integer whose magnitude is at most (C L), for a constant (C) depending only on the fixed alphabet. If (d=1+|P|) is the coefficient dimension of one translation coordinate, the number of formal translation pairs is bounded by

[
O(L^{2d}).
]

Multiplying by the finite number of Euler states does not change the polynomial degree. With a fixed number of controls per state, layered DP therefore has a polynomial upper bound in (L) for each fixed alphabet (the degree grows with (|P|)). The exact finite endpoint is evaluated for one witness per formal state, so a target preimage can be found within the same bound.

This is **not a uniform polynomial bound when the alphabet or the number of independent rational parameters grows with the security parameter**. The current endpoint API also caps word length at 64 and does not define a cryptographic security parameter.

## Validation plan

The new regression test checks one target from a 12-control alphabet and one from an 18-control alphabet. The CI benchmark runs:
- 12 controls at length five (248,832 possible words);
- 18 controls at length four (104,976 possible words).

Each attack is accepted only after exact equality of the full finite endpoint. The driver records the DP states by layer, final state count and runtime.

## Interpretation

If the benchmark succeeds, it shows that the generic exact-formal DP can construct same-length preimages for these wider-alphabet examples as well. Combined with the fixed-alphabet state bound, this is strong evidence that a fixed public rational alphabet does not supply the needed hardness in this model.

It does not rule out every construction in which the alphabet itself grows with a security parameter. Such a redesign would need a new precise security game, sampling distribution, complexity analysis, and independent cryptanalysis.


## Measured results — exact-head CI

Workflow [47756517370](https://github.com/AssayFlux/Sabnam/actions/runs/47756517370) passed across Python 3.10, 3.11, 3.12 and 3.13. Python 3.12 reported **242 passed in 5.01 seconds**. The generic preimage benchmark completed with exact endpoint verification:

| Fixed alphabet | Length | Possible words | Final DP states | Runtime | Exact verification |
|---:|---:|---:|---:|---:|---|
| 12 controls | 5 | 248,832 | 2,988 | 3.975 s | Pass |
| 18 controls | 4 | 104,976 | 4,914 | 5.164 s | Pass |

Both cases returned same-length witnesses whose complete finite endpoint tuples matched the targets. The state-aware DP and longer-path gauge reconstruction benchmarks also passed in the same workflow.
