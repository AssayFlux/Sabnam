> **Historical-evidence warning (2026-12-07):** This report's finite-endpoint details and attack measurements refer to the earlier seven-field/168-byte endpoint whose orientation quaternion encoded twice the declared Euler angle. The active implementation now stores the exact rational SO(3) rotation matrix in a 12-field/288-byte endpoint. Treat prior finite-endpoint collision counts, test results and reconstruction campaigns as historical until rerun against the corrected implementation. The underlying local rolling one-form and gauge identity are not changed by this correction.

# SABNAM Alpha — Finite Endpoint Attack Report

**Date:** 2026-12-07  
**Status:** Small-instance structural attack demonstrated; no hardness claim  
**Branch:** Alpha  
**Implementation:** `src/sabnam/rolling_path_words.py`  
**Test:** `test_fixed_point_attack_exposes_same_coordinate_endpoint_equivalence`

## 1. Purpose

This report records the first explicit reconstruction result against the canonical fixed-point endpoint map. It is a deliberately small negative-control instance, not a security benchmark.

## 2. Attack instance

Start at \((a,b,c)=(0,0,0)\). Use the two-control alphabet
\[
S=\{(a,+t),(a,-t)\},\qquad t=1/5000,
\]
and fix the word length to two. The endpoint includes the final orientation, horizontal centre translation and support-plane height, all encoded by the finite 128-fractional-bit map using a canonical 168-byte fixed-width binary record.

Two distinct words are
\[
w_1=((a,+t),(a,+t)),\qquad
w_2=((a,-t),(a,+t)).
\]
Both finish at the same Euler state \((a,b,c)=(2\arctan t,0,0)\). Along this one-coordinate subchart, the translational one-form restricted to \(da\) is an exact one-dimensional differential with fixed \(b,c\). Therefore the accumulated displacement depends only on the initial and final \(a\), not on the intermediate waypoint. The exact symbolic endpoints agree, so their fixed-point integer endpoints agree as well.

The complete length-two search space has four words and two distinct endpoint tuples:

| Final coordinate | Number of words | Endpoint multiplicity |
|---|---:|---:|
| \(a=+2\arctan t\) | 2 | 2 |
| \(a=-2\arctan t\) | 2 | 2 |
| **Total** | **4** | **2 distinct endpoints** |

This is an exact structural equivalence, not a collision caused by numerical rounding.


## 3. Interpretation

The result demonstrates that this particular path encoding does not preserve the full control history. The adversary only needs to find an equivalent path, not the original word; the pair above supplies a trivial equivalent-preimage construction for this restricted alphabet.

This does **not** prove that every richer multi-axis path family is easy to invert. It does show that a one-axis path language is a negative control and must not be used as a security candidate. More broadly, the map exposes endpoint orientation and centre translation, so paths with the same endpoint state and line-integral displacement are intentionally equivalent.

## 4. Mixed-axis exhaustive collision census

The deterministic benchmark `benchmarks/rolling_path_endpoint_attack.py` uses the six-control alphabet
[
S={(a,+t),(a,-t),(b,+t),(b,-t),(c,+t),(c,-t)},qquad t=1/5000,
]
from the zero start state. The finite endpoint map was exhaustively evaluated at lengths one, two and three.

| Word length | Total words | Adjacent-axis reduced words | Formal-key distinct | Fixed-point distinct | Excess colliding words | Max multiplicity | Extra quantization merges |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | 6 | 6 | 6 | 6 | 0 | 1 | 0 |
| 2 | 36 | 30 | 22 | 22 | 14 | 2 | 0 |
| 3 | 216 | 126 | 46 | 46 | 170 | 12 | 0 |

The exact adjacent-same-axis rewrite reduces the 36 and 216 input words to 30 and 126 reduced words at lengths two and three. Even after this reduction, 30 reduced words map to 22 endpoints at length two and 126 reduced words map to 46 endpoints at length three. At length two, the endpoint multiplicity histogram is 8 singleton buckets and 14 doubleton buckets. At length three it is 8 singleton, 16 triple, 6 quadruple, 8 quintuple and 8 twelvefold buckets. The length-three search space therefore collapses to only 46 distinct finite endpoint tuples.

The benchmark also compares the number of distinct formal symbolic keys with the number of distinct fixed-point endpoints. They agree at all three lengths: zero additional quantization merges were observed. Thus all collisions counted in this experiment are already present at the formal symbolic-key level, rather than being introduced by the fixed-point grid. The formal key is still only a syntactic equality test, not a complete decision procedure for all real arctangent identities. The result is a strong warning that this small mixed-axis family has substantial many-to-one structure. It is not an asymptotic attack or a conclusion about every possible path alphabet.

## 5. Next attacks

1. Repeat collision and multiplicity measurements for mixed-axis alphabets.
2. Search for normal forms or path reductions that preserve the complete endpoint.
3. Compare exhaustive search with meet-in-the-middle and dynamic-programming methods.
4. Vary word length, alphabet size, rational token bounds and output precision.
5. Treat quantum search only after classical structure has been measured; no post-quantum claim is supported.

## 6. Reproduction

Run `python benchmarks/rolling_path_endpoint_attack.py` from the repository root. The measured census and test execution are recorded in [TEST_EXECUTION_REPORT.md](TEST_EXECUTION_REPORT.md), Section 13, from GitHub Actions run [47738245098](https://github.com/AssayFlux/Sabnam/actions/runs/47738245098). The benchmark compares formal symbolic keys with fixed-point endpoint tuples and reports any additional quantization merges.

## 7. Conclusion

The finite fixed-point endpoint is now a precisely defined bounded function and its equality relation is executable. A simple one-coordinate family has an explicit two-to-one endpoint map. This is useful negative cryptanalysis: it rules out that restricted family as a hard inverse problem. No cryptographic primitive, reduction or post-quantum security is established.
