> **Historical-evidence warning (2026-12-07):** Finite endpoint attack results in this report refer to the previous mechanically inconsistent quaternion orientation encoding. Revalidate them against the active exact rational SO(3) matrix endpoint before treating them as current results.

# SABNAM Alpha — Exact Classical Attack Baselines

**Status:** attack harness specification; code and selected CI checks implemented, broader attack study pending  
**Branch:** Alpha  
**Security status:** no primitive and no post-quantum claim

## 1. Objective

The first finite experiment maps a word over a finite alphabet of exact rational unit quaternions to its group endpoint. This document defines the first reproducible attacks against that map.

For alphabet S=(q_0,...,q_{m-1}) and word w=(i_1,...,i_L), the endpoint convention is
\[
Q(w)=q_{i_L}\cdots q_{i_1}.
\]

The reconstruction objective is equivalence-based: given Q, find any word w' of the declared length with Q(w')=Q. Recovering the originally sampled word is not required if multiple words collide.

## 2. Exact exhaustive search

Enumerate all m^L words and evaluate each endpoint using exact rational arithmetic.

- Time: O(m^L L) group multiplications with the straightforward evaluator.
- Memory: output-sensitive; a streaming implementation can reduce memory to the number of matches.
- Use: correctness oracle for small instances and collision statistics.

This is the baseline, not a security argument.

## 3. Exact meet-in-the-middle attack

Split a word into prefix u of length a=floor(L/2) and suffix v of length b=L-a. Let P=Q(u), S=Q(v), so Q(w)=SP.

For target Q, the required suffix is
\[
S=QP^{-1}=Q\overline P,
\]
because every endpoint is a unit quaternion and its inverse is its quaternion conjugate.

Enumerate all m^a prefixes and all m^b suffixes, index one side by exact endpoint, and join on the required endpoint. For balanced splits:

- Time: approximately O(m^ceil(L/2) L) group operations plus hash-table work.
- Memory: approximately O(m^ceil(L/2)) exact endpoints and associated words.
- Output: one or more equivalent preimages; collisions can increase output multiplicity.

The asymptotic reduction from exhaustive search is substantial. It is also a direct warning: a candidate whose security rests only on long words is immediately exposed to this generic attack.

## 4. Collision and subgroup diagnostics

The attack module also reports:

- total words at a fixed length;
- distinct exact endpoints;
- collision excess m^L - |{Q(w)}|;
- maximum endpoint preimage multiplicity;
- exact generator order when found within a declared bound.

A bounded order result of None means only that no identity power was found up to the bound. It does not prove infinite order.

These measurements are necessary but insufficient. Next analyses must investigate generated subgroup structure, relations among generators, normal forms, and whether the endpoint representation admits an efficient algebraic reconstruction algorithm.

## 4.1 Direct algebraic inversion of two closed-loop translation generators

The mechanics-derived rational rectangle blocks return to the same orientation. Their endpoints are vectors in Q^2, and composition is addition. For two fixed generators v_0,v_1 and a known word length L, an endpoint y satisfies
\[
y=n_0v_0+n_1v_1,\qquad n_0+n_1=L.
\]
Therefore
\[
y-Lv_1=n_0(v_0-v_1).
\]
Choose a coordinate where v_0-v_1 is nonzero, divide exactly in Q, and check that n_0 is an integer in [0,L] and that the other coordinate also matches. Then output the canonical equivalent word consisting of n_0 copies of symbol 0 followed by n_1 copies of symbol 1.

If L is not supplied and v_0,v_1 are linearly independent, solve the 2x2 rational linear system for n_0,n_1 and check nonnegative integrality.

This is polynomial-time exact reconstruction for the two-generator closed-loop translation restriction. The implementation is recover_two_translation_generator_preimage in src/sabnam/crypto_attacks.py, with tests using the rational holonomy blocks from src/sabnam/rolling_holonomy.py.

**Conclusion:** closed-loop-only translation blocks are broken as a candidate one-way map under this natural equivalent-preimage game. This is a useful negative result and does not constitute an attack on a future, separately specified mixed open-path construction.


## 4.2 Finite symbolic rolling-path reconstruction

A second, mechanics-derived path family is implemented in src/sabnam/rolling_path_words.py. Its controls change one Euler coordinate at a time on the local point-contact chart, and each edge is integrated exactly as a rational expression plus named arctangent terms. The endpoint includes the final rational orientation quaternion, horizontal displacement expression and contact height.

The bounded exhaustive routines enumerate a finite control alphabet and return words matching the target's **formal symbolic key**. This is a reproducible first attack baseline, but its equality model is incomplete: distinct arctangent expressions may denote the same real number even when their syntax differs. Therefore a reported lack of formal-key collisions is only a lower bound on semantic collisions, and the current attack may miss equivalent real preimages.

The full derivation, encoding and caveat are in research/FINITE_ROLLING_PATH_ENCODING_ALPHA.md. Tests compare each exact edge formula against independent midpoint quadrature and verify the closed (a,c) rectangle, edge reversal and deterministic endpoint serialization.

**Interpretation:** the bounded fixed-point model now has a complete integer equality relation. It is a finite computational problem, but not yet a cryptographic candidate: collision structure, efficient reconstruction, average-case distributions and quantum attacks remain open.

## 4.3 Canonical fixed-point rolling endpoint attack target

The finite path module now exposes `finite_path_endpoint` and `finite_coordinate_path_preimages`. The endpoint consists of seven signed integers on the (2^{-128}) grid: four orientation components, two horizontal translation components and contact height. Its canonical encoding is exactly 168 bytes: seven signed 192-bit two's-complement integers in big-endian order; overflow is rejected. The input domain is bounded to 64 controls and rational half-angle tokens with at most 16-bit numerator and denominator, each strictly inside ((-1/100,1/100)).

Arctangent terms are evaluated by the fixed 12-term rational Taylor polynomial, followed by nearest/ties-to-even integer rounding. The implementation computes a rational alternating-series error bound and rejects any endpoint whose translation approximation bound reaches half an output unit. This makes endpoint equality exact integer equality for the specified finite map. It does not make the map equal to the exact real-valued mechanics map.

The attacker's task is: given the public finite alphabet, start state, word length and encoded target endpoint, find **any** word in the declared domain with the same seven-integer endpoint. Count:
- total words and distinct endpoint tuples;
- endpoint multiplicity histogram and maximum multiplicity;
- exhaustive work and memory;
- meet-in-the-middle work and memory;
- reconstruction success for randomly sampled words;
- sensitivity to grid precision, alphabet design and word length.

The current code supplies only bounded exhaustive enumeration for this fixed-point equality relation. No meet-in-the-middle or asymptotic security claim is implemented by this change. The fixed-width encoder/decoder, overflow and round-trip tests, exact adjacent-axis reduction, and mixed-axis census passed the Python 3.10–3.13 CI matrix at snapshot `66b36f80843bc1bb2cec5a5353cd8fc9a9804dad` (run [47738245098](https://github.com/AssayFlux/Sabnam/actions/runs/47738245098); 234 tests passed on Python 3.12).

The implementation also exposes `reduce_consecutive_same_axis_controls`, which removes intermediate waypoints from consecutive edges on the same Euler axis. The equality is exact because the one-form restricted to that coordinate line is integrated additively with the other coordinates fixed. A regression test verifies that a mixed-axis word and its reduced form have identical formal symbolic endpoints. This provides an explicit path-reduction rule for the attacker's normal-form search.

## 4.4 First exact structural collision: one-coordinate path family

For start state (0,0,0), alphabet S={(a,+t),(a,-t)} with t=1/5000 and word length two, the four-word search space has exactly two distinct endpoint tuples, each with multiplicity two. In particular, ((a,+t),(a,+t)) and ((a,-t),(a,+t)) have identical exact symbolic endpoints: the path remains on one Euler coordinate with b,c fixed, so the one-form restricted to da is a one-dimensional exact differential and its integral depends only on the initial and final a values. Their fixed-point endpoints therefore agree before quantization.

The regression test `test_fixed_point_attack_exposes_same_coordinate_endpoint_equivalence` checks this pair and verifies the complete two-word preimage set. This is a demonstrated structural weakness of the one-axis restriction, not evidence that every mixed-axis family is efficiently invertible. See [FINITE_ENDPOINT_ATTACK_REPORT_ALPHA.md](FINITE_ENDPOINT_ATTACK_REPORT_ALPHA.md).

## 5. Interpretation rules

1. A collision is not automatically a cryptographic break; the actual security game must specify whether any equivalent preimage is acceptable.
2. If the intended game requires recovering the original word, the distribution and ambiguity of words must be specified.
3. A large endpoint bit length is not a hardness proof.
4. Exact rational arithmetic removes floating-point ambiguity; it does not confer security.
5. The current prototype exposes a finite-group word reconstruction problem, not encryption, key exchange, a signature, a hash, or a KEM.
6. No quantum-hardness conclusion follows from these classical baselines. Quantum search can generically improve unstructured search, and any more specialized structure must be assessed separately.

## 6. Implementation

- Core exact objects: src/sabnam/crypto_research.py
- Classical attack baselines: src/sabnam/crypto_attacks.py
- Unit tests: tests/test_crypto_research.py
- Finite rolling-path model: src/sabnam/rolling_path_words.py
- Finite rolling-path tests: tests/test_rolling_path_words.py

The finite rolling-path implementation and tests passed the full Alpha Python 3.10–3.13 CI matrix at code commit 4e2dbce3ff079224500075c70a64ecacac9f25e9. This verifies the selected edge-integral, rectangle, reversal, quaternion-norm and formal symbolic preimage tests for that earlier code snapshot; it predates the new fixed-point endpoint map.

## 6.1 Reproducible mixed-axis census

Run `python benchmarks/rolling_path_endpoint_attack.py` to exhaustively enumerate the six-control alphabet (±1/5000 on each Euler axis) at word lengths one, two and three. The script reports the search-space size, formal symbolic distinct keys, distinct finite endpoints, additional quantization merges, excess collision count, maximum multiplicity and multiplicity histogram. In the measured run, lengths 1, 2 and 3 yielded respectively 6/6, 22/36 and 46/216 distinct endpoints; maximum multiplicities were 1, 2 and 12. Formal-key and fixed-point distinct counts agreed at all three lengths, so no extra quantization merges were observed in this tiny experiment. The formal key remains syntactic, not a complete real-equality oracle. The exact adjacent-axis rewrite reduces 36 and 216 words to 30 and 126 normal-form words at lengths two and three, yet these still map to 22 and 46 endpoint tuples respectively. Thus the first rewrite does not explain all observed endpoint collisions. It is a tiny negative-control census, not a security estimate.

## 7. Next gates

1. Extend the six-control mixed-axis census to larger alphabets and word lengths; identify path-reduction normal forms and quantify reconstruction success.
2. Implement and benchmark meet-in-the-middle reconstruction; compare it with exhaustive search.
3. Add bounded relation/subgroup analysis with explicit limits and no unsupported infinity claims.
4. Determine whether the selected rational quaternion generators have exploitable algebraic structure.
5. Reject or redesign any candidate if a compact normal form or efficient reconstruction is found.


## 8. Consolidated Step 1 attack-campaign decision

The branch-level attack assessment is now consolidated in [STEP_1_ATTACK_CAMPAIGN_REPORT.md](STEP_1_ATTACK_CAMPAIGN_REPORT.md). The report separates the exact rational quaternion-word MITM from the finite rolling-coordinate path map. The former uses a group product and has a valid inverse-endpoint join; the latter is state-dependent, so that same join cannot be assumed valid without a new derivation.

The current restricted maps fail the inverse audit: known-propagator SU(2) conjugation is directly reversible, two-generator closed-loop translations admit exact rational count recovery, and consecutive same-axis coordinate edges telescope. The mixed-axis six-control finite endpoint census records 6, 22 and 46 distinct endpoints from 6, 36 and 216 words at lengths one, two and three. These results reject those restricted maps as current one-way candidates; they do not prove every future path family is easy.

The finite endpoint attack benchmark has been extended in source to include length four (6^4 = 1296 words). This new length-four execution is not yet covered by a fresh exact-head CI run, so no length-four result is asserted. The prior validated run is SHA-specific and does not verify the new benchmark edit.

Quantum note: generic Grover search is a relevant baseline for an unstructured preimage space, but no candidate-specific quantum circuit, resource estimate or reduction has been produced. No claim about Shor applicability or post-quantum resistance is supported.

**Gate result:** current restricted candidates do not pass C1 (inverse audit); C2 is partial; C3–C6 are not passed. Do not call the current construction a primitive or deploy it for protection.
