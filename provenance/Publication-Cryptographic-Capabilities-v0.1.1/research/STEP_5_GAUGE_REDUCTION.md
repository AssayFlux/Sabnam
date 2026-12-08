# SABNAM Cryptographic Research — Step 5: Exact Gauge Reduction

**Branch:** `Publication/Cryptographic-Capabilities/v0.1.1`  
**Date:** 2026-12-07  
**Status:** exact gauge-signature implementation and regression tests validated on exact branch head `a3f0dba91a0c89370b7c9a66719e10514d509318`  
**Security claim:** none

## Exact one-form identity

For the certified local point-contact chart, the horizontal translational one-form has coefficients (A_a,A_b,A_c). Direct differentiation of the published coefficient formulas gives the exact decomposition

[
oxed{
mathcal A=dPhi+
egin{pmatrix}sin c\-cos cend{pmatrix} da
}
]

with

[
Phi(a,b,c)=
egin{pmatrix}
(1-	frac12sin a)sin bcos c+	frac12cos asin c\
(1-	frac12sin a)sin bsin c-	frac12cos acos c
end{pmatrix}.
]

The identity is verified componentwise:

[
A_a=partial_aPhi+(sin c,-cos c)^T,quad
A_b=partial_bPhi,quad
A_c=partial_cPhi.
]

It is consistent with the curvature (F_{ac}=(-cos c,-sin c)^T), (F_{ab}=F_{bc}=0). It is a local chart identity, not a new physical law.

## Consequence for every coordinate path

For any admissible path (gamma) in the chart,

[
Delta p=
Phi(a_f,b_f,c_f)-Phi(a_0,b_0,c_0)
+int_gamma
egin{pmatrix}sin c\-cos cend{pmatrix}da.
]

Break the path into its (a)-coordinate edges. If the (j)-th such edge starts at half-angle parameter (a_j), ends at (a_{j+1}), and has current (c)-parameter (c_j), then

[
Delta p=DeltaPhi+
sum_j
egin{pmatrix}sin(2arctan c_j)\-cos(2arctan c_j)end{pmatrix}
left[2arctan(a_{j+1})-2arctan(a_j)ight].
]

Thus the path-dependent part depends only on the net angular change in (a) accumulated at each (c)-level. The order of operations that does not change those level-wise sums is irrelevant to the endpoint. In particular, (b)-motion contributes only through the endpoint potential; it carries no independent path-history term.

## Implementation

`rolling_path_gauge_signature(start, controls)` returns:

- the final rational Euler state;
- the exact symbolic horizontal translation computed from (DeltaPhi) plus the weighted angular sums;
- a dictionary mapping each (c)-level to its accumulated exact formal (a)-angle change.

The implementation uses rational sine/cosine values derived from half-angle parameters and exact `ExactScalar` arctangent terms. It does not use floating-point equality.

## Regression tests

The tests compare the gauge-reduced signature against the independent coordinate-edge integration in `path_endpoint` for all length-three words in the six-control alphabet. They also check two distinct path orderings with identical final state and level-wise angular sums, and require exact endpoint equality.

## Cryptanalytic interpretation

This is a stronger structural description than the DP alone. It shows that the continuous path integral on this chart factors through a much smaller signature: final orientation plus a finite collection of weighted (a)-increments indexed by (c)-levels. For a fixed finite alphabet, the number of possible (c)-levels is bounded by the number of allowed coordinate targets plus the initial value.

This factorization creates a concrete route to algebraic/linear reconstruction attacks. It does **not** by itself prove that every finite endpoint can be inverted efficiently: fixed-point quantization, allowed path length, exact input distribution, and the constraints on realizable level-wise sums still matter. No one-wayness or post-quantum conclusion is claimed.

## Reproduction

```bash
python -m pytest tests/test_rolling_path_words.py
```

## Decision

The gauge identity is a mathematically meaningful simplification of the current candidate. It increases the burden on any future security argument: raw path-word count is not a valid measure of the effective secret space. The next step is to turn the level-wise signature into an explicit reconstruction algorithm and measure it against the fixed-point endpoint map.


## Validation result

Exact-head workflow [47754575003](https://github.com/AssayFlux/Sabnam/actions/runs/47754575003) completed successfully across Python 3.10, 3.11, 3.12 and 3.13. Python 3.12 reported **240 passed in 3.50 seconds**. The exhaustive gauge-signature comparison, same-level reordering equivalence, Step 2 DP attack and Step 3 scaling benchmark all completed successfully on Python 3.12.
