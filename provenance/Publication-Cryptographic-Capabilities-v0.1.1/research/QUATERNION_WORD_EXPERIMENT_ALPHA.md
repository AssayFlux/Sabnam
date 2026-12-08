# SABNAM Alpha — Rational Quaternion Word Experiment

**Status:** small-instance structural study; no hardness claim  
**Branch:** Alpha  
**Purpose:** make the generic SU(2)/unit-quaternion testbed reproducible and expose its current attack baseline

## 1. Illustrative generator set

Use the integer triples
\[
(1,2,3),\quad(2,3,5),\quad(3,5,7)
\]
in the rational unit-quaternion parametrisation
\[
q(a,b,c)=\left(
\frac{1-s}{1+s},\frac{2a}{1+s},\frac{2b}{1+s},\frac{2c}{1+s}
\right),\qquad s=a^2+b^2+c^2.
\]
The scalar coordinates are respectively
\[
-\frac{13}{15},\quad-\frac{37}{39},\quad-\frac{41}{42}.
\]

Each is a rational unit quaternion. Each generator has infinite order: if a unit quaternion with rational scalar coordinate has finite order, its scalar coordinate is \(\cos(\pi r)\) for rational r, and Niven's theorem restricts rational values of this cosine to \(0,\pm\tfrac12,\pm1\). None of the three scalar coordinates is in that set.

This proves that the individual generators are not finite-order elements. It does not prove that the generated subgroup is free, that there are no longer relations, or that the word reconstruction problem is hard.

## 2. Exact small-instance results

The script benchmarks/crypto_word_experiment.py enumerates all positive words at each length using exact Fraction arithmetic.

| Length L | Words 3^L | Distinct endpoints | Collision excess | Max preimages | Max coordinate bits | MITM half-space |
|---:|---:|---:|---:|---:|---:|---:|
| 1 | 3 | 3 | 0 | 1 | 6 | 3 |
| 2 | 9 | 9 | 0 | 1 | 11 | 3 |
| 3 | 27 | 27 | 0 | 1 | 16 | 9 |
| 4 | 81 | 81 | 0 | 1 | 22 | 9 |
| 5 | 243 | 243 | 0 | 1 | 27 | 27 |
| 6 | 729 | 729 | 0 | 1 | 32 | 27 |
| 7 | 2,187 | 2,187 | 0 | 1 | 38 | 81 |
| 8 | 6,561 | 6,561 | 0 | 1 | 43 | 81 |

There are no positive-word collisions through length 8 for this illustrative alphabet. Endpoint coordinate bit lengths grow approximately linearly with word length in this range. These observations are descriptive only; absence of short collisions is not a lower bound on inversion complexity.

## 3. Classical attack baseline

For a length-L word, balanced meet-in-the-middle stores roughly
\[
3^{\lceil L/2\rceil}
\]
half-word endpoints and joins the two halves exactly. It is implemented in src/sabnam/crypto_attacks.py.

This immediately rules out claims based only on the exponential size of the naive search space. A real candidate would need to survive meet-in-the-middle, algebraic reconstruction, subgroup algorithms, lattice methods where applicable, and optimized implementations. Quantum search and any problem-specific quantum algorithms would need separate analysis.

## 4. Relation to the mechanical model

This rational quaternion alphabet is **not** derived from the oloid no-slip equations. It is a generic finite group-product testbed motivated by the SU(2) representation already used in SABNAM.

The mechanics-derived rolling holonomy is a different object. Its closed-loop rational encoding lies in an additive translation group and has already been shown weak under a two-generator equivalent-preimage game. The quaternion word experiment should not be conflated with that result or presented as a consequence of oloid rolling.

## 5. Next questions

1. Determine whether the three chosen generators satisfy any nontrivial relations at greater word lengths.
2. Investigate subgroup structure and known algorithms for exact word recovery in rational quaternion matrix groups.
3. Compare exhaustive and meet-in-the-middle runtime/memory as L grows, not only operation counts.
4. Determine whether the output representation leaks exploitable arithmetic structure.
5. Define an average-case distribution and formal security game only if the problem survives these attacks.
6. Analyze quantum attacks before considering any post-quantum claim.

**Conclusion:** this is a useful falsifiable mathematical experiment. It is not a cryptographic primitive, and no one-wayness or post-quantum security has been demonstrated.
