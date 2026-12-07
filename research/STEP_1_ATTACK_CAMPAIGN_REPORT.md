> **Historical-evidence warning (2026-12-07):** This report's finite-endpoint details and attack measurements refer to the earlier seven-field/168-byte endpoint whose orientation quaternion encoded twice the declared Euler angle. The active implementation now stores the exact rational SO(3) rotation matrix in a 12-field/288-byte endpoint. Treat prior finite-endpoint collision counts, test results and reconstruction campaigns as historical until rerun against the corrected implementation. The underlying local rolling one-form and gauge identity are not changed by this correction.

# SABNAM Cryptographic Research — Step 1 Attack Campaign and Gate Report

**Branch:** `Publication/Cryptographic-Capabilities/v0.1.1`  
**Assessment date:** 2026-12-07  
**Scope:** attack-driven audit of the current finite rolling-path endpoint model and the related SU(2)/translation restrictions  
**Status:** four-length exhaustive baseline executed; no candidate passes the cryptographic suitability gate  
**Security claim:** none; no cryptographic primitive or post-quantum security established

## Executive decision

Step 1 produces a **no-go decision for treating the current SABNAM transport or finite rolling-path endpoint map as a cryptographic primitive**. This is a positive research outcome: the current constructions have explicit reversibility, algebraic reconstruction, path-equivalence and many-to-one weaknesses that must be addressed before any primitive design.

The work does not prove that every possible future SABNAM-derived construction is insecure. It does establish that the currently implemented restricted constructions are unsuitable as one-way candidates and that the present finite path map has not demonstrated average-case hardness.

## 1. Candidate maps and security games

Three distinct objects must not be conflated:

1. **SU(2) conjugation transport:** for a known propagator U, X ↦ UXU† is a bijection with inverse Y ↦ U†YU. It is a reversible state transformation, not a one-way map under that information model.
2. **Closed-loop translation blocks:** when each block returns to the same orientation, translations compose by vector addition in Q². The two-generator restriction reduces to integer count recovery.
3. **Finite coordinate-path endpoint map:** a bounded sequence of coordinate-target controls is mapped to a seven-integer endpoint. The relevant reconstruction game is equivalence-based: given the public start, alphabet, length and target, find *any* admissible word with that same endpoint. Recovering the original sampled word is not required.

The third object is a finite, approximate computational map, not the exact-real mechanics map. It uses rational half-angle inputs, a fixed 12-term rational arctangent polynomial, a 128-fractional-bit grid, nearest/ties-to-even rounding and a 168-byte canonical endpoint encoding.

## 2. Implemented attack results

### 2.1 Exact algebraic/reversibility attacks

| Target | Attack | Result |
|---|---|---|
| Known-U SU(2) conjugation | Apply U† on the left and U on the right | Exact inverse; candidate rejected as one-way under known-U model |
| Two-generator closed-loop translations | Solve the rational linear count equations | Polynomial-time exact equivalent-preimage reconstruction |
| One-axis coordinate path | Replace intermediate waypoint by direct edge with same final coordinate | Exact endpoint equivalence; four length-two words collapse to two endpoints |
| Consecutive same-axis controls | Telescope the coordinate-edge integral to the final target | Exact normal-form reduction implemented and regression-tested |

For the one-axis negative control, start at (0,0,0), use controls (a,+t),(a,-t) with t=1/5000, and fix length two. The four words produce two endpoints, each with multiplicity two. The equality is already present in the exact symbolic endpoint, before fixed-point rounding.

### 2.2 Mixed-axis finite endpoint collision census

The six-control alphabet is:
[
S={(a,+t),(a,-t),(b,+t),(b,-t),(c,+t),(c,-t)},quad t=1/5000.
]

The recorded exhaustive results are:

| Length | Words | Adjacent-axis normal forms | Distinct finite endpoints | Collision excess | Maximum multiplicity |
|---:|---:|---:|---:|---:|---:|
| 1 | 6 | 6 | 6 | 0 | 1 |
| 2 | 36 | 30 | 22 | 14 | 2 |
| 3 | 216 | 126 | 46 | 170 | 12 |
| 4 | 1,296 | 510 | 70 | 1,226 | 56 |

At lengths one through three, formal symbolic-key counts and fixed-point endpoint counts agreed. No additional quantization merges were observed in this finite sample. This does not prove that the formal symbolic key is a complete equality test for arbitrary real arctangent expressions.

The length-three result is particularly adverse: 216 input words map to 46 finite endpoint records. Removing adjacent same-axis controls leaves 126 normal forms, which still map to 46 endpoint records. Thus the first local rewrite does not explain all collisions.

### 2.3 Existing quaternion-word attack harness

The repository also implements exact rational unit-quaternion exhaustive preimage search, a balanced meet-in-the-middle attack, endpoint multiplicity reporting and bounded generator-order checks. These apply to the separate quaternion-word endpoint model in `crypto_attacks.py`; they must not be represented as a meet-in-the-middle attack on the rolling coordinate-path map.

The rolling coordinate-path map is state-dependent: the displacement and next state of a suffix depend on the state reached by its prefix. The simple group-endpoint join formula used by the quaternion-word attack therefore cannot be copied over without deriving and validating a correct state-aware join.

## 3. Attack coverage and remaining gaps

| Attack family | Current status | Interpretation |
|---|---|---|
| Direct inverse / algebraic reconstruction | Implemented for known-U and two-translation restrictions | Restricted candidates fail |
| Exact exhaustive preimage search | Implemented for bounded finite alphabets | Small instances are fully counted |
| Same-axis path normal form | Implemented and tested | Exact reduction, not a complete normal form |
| Mixed-axis collision census | Executed for lengths 1–3 | Strong many-to-one warning |
| Quaternion-word meet-in-the-middle | Implemented for the separate rational quaternion group model | Not a rolling-path MITM result |
| Rolling-path state-aware MITM | Not implemented | Requires a correct prefix-state/suffix-transition representation |
| Dynamic-programming / graph reconstruction | Not implemented | Needs state-space and endpoint-equivalence analysis |
| Broader rational alphabet and parameter sweep | Not completed | Current six-control sample is too small for scaling claims |
| Optimization / algebraic elimination | Not completed | Must be assessed for any frozen candidate |
| Differential / chosen-input analysis | Not completed | No primitive or public/secret interface has been specified |
| Side-channel analysis | Not applicable yet | No production primitive implementation or secret-dependent operation |
| Quantum circuit / resource estimate | Not implemented | No post-quantum conclusion is available |

## 4. Quantum threat assessment

No quantum attack has been implemented and no quantum security claim is justified.

For a genuinely unstructured search over N candidates, Grover amplitude amplification gives a generic query reduction from O(N) classical queries to O(√N) quantum queries, subject to a coherent oracle and its implementation cost. This is a generic bound, not a measured attack on the SABNAM rolling-path map.

Shor's algorithm is relevant to particular algebraic problems such as integer factorization and discrete logarithms. The current rolling-path endpoint construction has not been reduced to such a problem, nor has a hidden subgroup structure been established. It would be incorrect to claim either that Shor breaks it or that it resists Shor.

A quantum assessment for a future candidate must specify the oracle/circuit, input distribution, equivalent-preimage success condition, gate model, depth, logical qubits, error correction assumptions and concrete parameter sizes. Until then, the only defensible conclusion is **post-quantum security unknown and unestablished**.

## 5. Mathematical and implementation caveats

- The local rolling derivation is scoped to one smooth point-contact chart and does not cover segment-contact transitions, global rolling or contact-mode switching.
- The finite endpoint map is an explicitly defined approximation. It is not a canonical encoding of the exact real-valued mechanical endpoint.
- The 12-term alternating Taylor remainder is bounded rationally on the declared small-parameter domain. The endpoint map's equality is integer-tuple equality for that finite algorithm.
- A 168-byte output does not imply 1344 bits of entropy or security. The output is highly structured and may have far fewer reachable values for a chosen alphabet and length.
- The control alphabet, word distribution, public/secret split, key generation, message interface, correctness relation and security game are not yet defined as a cryptographic scheme.
- Test success proves only the tested implementation properties; it is not a hardness proof.

## 6. Gate decisions

| Gate | Decision | Reason |
|---|---|---|
| C0 — finite model and encoding | **Partial pass** | The bounded approximate endpoint function and byte encoding are specified; no cryptographic scheme interface or sampling distribution exists |
| C1 — inverse audit | **Fail for current restricted maps** | Known-U inversion, translation count recovery and exact path-equivalence reductions |
| C2 — attack baseline | **Partial** | Reproducible small exhaustive census and separate quaternion MITM exist; rolling-path scaling and state-aware attacks remain open |
| C3 — complexity / average-case assumption | **Not passed** | No distribution, hardness assumption or reduction |
| C4 — quantum assessment | **Not passed** | Generic threat discussion only; no candidate-specific quantum cost analysis |
| C5 — independent cryptographic review | **Not started** | No candidate proof or primitive to review |
| C6 — standards comparison | **Not started** | No viable primitive or parameter set |

**Overall Step 1 result:** the current candidate family is not cleared to proceed as a cryptographic primitive. The research program may continue only by changing the mathematical problem or by defining a substantially different candidate and subjecting it to the same falsification process.

## 7. Required next research actions

1. Freeze the exact finite map and public-input model before further attack comparisons.
2. Specify whether the adversary receives a fixed alphabet, arbitrary rational controls, a sampled key, or a public transition table.
3. Build a state-aware search representation for rolling paths; do not reuse the quaternion MITM formula without proof.
4. Add larger alphabets, multiple rational step sizes and longer lengths with explicit runtime/memory limits.
5. Test graph/dynamic-programming, meet-in-the-middle where mathematically valid, algebraic and optimization attacks.
6. Publish collision histograms, reconstruction success, time, memory and complete input parameters for each run.
7. Only after a candidate survives these attacks should a primitive-specific security game, reduction and quantum cost model be attempted.

## 8. Reproduction

From the repository root:

```bash
python -m pytest
python benchmarks/rolling_path_endpoint_attack.py
python benchmarks/crypto_word_experiment.py
```

The mixed-axis census records validated length-one-through-four results above. The exact-head workflow run for benchmark execution is [47751809171](https://github.com/AssayFlux/Sabnam/actions/runs/47751809171), tested source SHA `9605341c0ea18e8bcfb15bdbc83fc74e89b69c21`. The exact-head length-four extension was validated in [workflow 47751933024](https://github.com/AssayFlux/Sabnam/actions/runs/47751933024); the reported length-four results are measured for that tested source head.

## Final conclusion

SABNAM currently has useful mathematical mechanics, exact symbolic path integration, a bounded finite endpoint implementation and reproducible attack infrastructure. It does **not** currently have a demonstrated cryptographic primitive. The first attack campaign exposes enough structural weakness to reject the present restricted maps as security candidates. That negative result is the correct basis for any future redesign—not a reason to claim post-quantum capability.
