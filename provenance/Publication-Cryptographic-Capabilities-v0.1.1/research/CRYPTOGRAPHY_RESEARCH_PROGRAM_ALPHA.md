# SABNAM Cryptography Research Programme — Alpha

**Status:** research foundation and experimental specification  
**Branch:** Alpha  
**Security status:** NOT A CRYPTOGRAPHIC PRIMITIVE; NOT POST-QUANTUM

## 1. Purpose

This programme organises the existing SABNAM mathematics into a disciplined cryptography investigation. It does not retrofit a security claim onto the mechanical model. The first deliverable is an exact finite computational object that can be independently implemented and attacked.

The oloid geometry, rigid-body mechanics, Pauli algebra, and SU(2) transport remain distinct layers. Only the transport algebra is used in the first finite experiment. No change to the physical equations is implied.

## 2. Existing mathematical base

### Geometry

The reference body is the convex hull of its two perpendicular generating circles:
\[
B=\operatorname{conv}(C_1\cup C_2).
\]
The support function, exposed contact face, and signed support gap are documented in the consolidated mathematical reference. They provide deterministic geometric queries, not a hardness assumption.

### Mechanics

The pose is \(T=(R,p)\in SE(3)\), with spatial angular velocity \(\omega_s\):
\[
\dot R=\widehat{\omega_s}R.
\]
No-slip and segment-contact constraints restrict admissible motion. They do not alone specify a unique trajectory or a computationally hard inverse.

### Internal algebra and transport

The internal state is \(X\in M_2(\mathbb C)\), with Pauli decomposition
\[
X=aI_2+w_1\sigma_1+w_2\sigma_2+w_3\sigma_3.
\]
For an SU(2) lift \(U\),
\[
\dot U=-\frac{i}{2}(\omega_s\cdot\sigma)U,
\qquad X_1=QX_0Q^\dagger.
\]
For known \(Q\), the inverse is \(X_0=Q^\dagger X_1Q\). This exact reversibility is a proved boundary: existing endpoint transport is not a one-way function when its propagator is known.

### Topology

The contact-axis winding number is a standard degree invariant for a closed, nondegenerate loop. It may be useful as a consistency descriptor. It is not presumed secret or hard to compute.

## 3. First finite experiment: exact rational SU(2) path words

Represent SU(2) elements as unit quaternions
\[
q=(q_0,q_1,q_2,q_3)\in\mathbb Q^4,
\qquad \sum_{j=0}^3q_j^2=1.
\]
A finite alphabet is generated from a published finite set of rational triples \((a,b,c)\):
\[
s=a^2+b^2+c^2,\quad
q=\left(\frac{1-s}{1+s},\frac{2a}{1+s},
\frac{2b}{1+s},\frac{2c}{1+s}\right).
\]
Each quaternion has rational coordinates and unit norm exactly. Quaternion multiplication is the group operation. A path is a finite word \(w=(i_1,\ldots,i_L)\), and its endpoint is
\[
Q(w)=q_{i_L}\cdots q_{i_2}q_{i_1}.
\]

This is an exact finite computational problem with canonical inputs and outputs. It is a research testbed, **not a proposed cryptosystem**.

## 3.1 Mechanics-derived path dependence now established locally

A separate result is now derived from the actual oloid no-slip equations. On a smooth point-contact chart with
\[
R(a,b,c)=R_z(c)R_y(b)R_x(a),\qquad n=e_3,
\]
the horizontal translational one-form has curvature
\[
F_{ac}=(-\cos c,-\sin c)^T.
\]
For a small closed orientation rectangle in the (a,c)-plane with b=0, the exact horizontal displacement is
\[
\Delta p_\parallel=(-\epsilon\sin\delta,-\epsilon(1-\cos\delta)).
\]
The orientation returns to its initial value, but the rolling centre does not. The derivation and local chart assumptions are recorded in research/MECHANICS_DERIVED_ROLLING_CONNECTION_ALPHA.md; the reference implementation is src/sabnam/rolling_holonomy.py. The a=0 subchart is flat in (b,c): its one-form has an explicit endpoint potential, so paths confined there reveal no additional history. The two-generator closed-loop translation-only restriction is also broken by an exact count-recovery attack in src/sabnam/crypto_attacks.py.

This is a genuine mechanics-derived holonomy result, but it is not yet a cryptographic problem. In particular, loops that all return to the same orientation produce pure translations; these translations commute and add. A construction using only such closed-loop blocks is an obvious weak candidate and must be treated as a negative-control attack target, not presented as a cipher.

The rational-quaternion word experiment above is a separate generic algebraic attack testbed. Its current generator alphabet is not derived from oloid rolling controls. The finite local coordinate-edge bridge is now implemented. A canonical fixed-point endpoint map is now specified for a bounded finite domain. The next task is to measure quantization collisions and attack endpoint reconstruction on that exact finite map, then expand the path domain beyond this smooth point-contact chart.



## 3.2 Finite mechanics-derived coordinate-edge path experiment

Alpha now implements a finite family of paths on the smooth point-contact chart. Each control changes one of the Euler coordinates in R=R_z(c)R_y(b)R_x(a), using a rational half-angle parameter t=tan(theta/2). The exact edge integrals are recorded in research/FINITE_ROLLING_PATH_ENCODING_ALPHA.md and implemented in src/sabnam/rolling_path_words.py.

The endpoint record contains the exact rational quaternion lift of the final orientation, the two horizontal displacement expressions, and the exact rational contact height. The a-edge integral necessarily includes named 2 arctan(t) terms; these are retained symbolically rather than approximated with floating point.

This closes the gap between a single rectangle calculation and a finite family of mechanically derived path blocks. The exact symbolic endpoint remains noncanonical as a real-number expression, but the new finite endpoint map uses a specified 12-term rational arctangent polynomial, 128-bit fixed-point rounding, ties-to-even, and explicit input/word bounds. Equality in that finite model is exact integer-tuple equality. Quantization collisions are part of the defined map and must be measured. The bounded exhaustive preimage routine is an attack baseline, not a hardness result.

### Initial adversarial task

Given the alphabet, length bound \(L\), and endpoint \(Q\), find any word \(w'\) with \(Q(w')=Q\). Success means endpoint equality, not recovery of the original word, because different words may represent the same group element.

Record search-space size, distinct endpoints, collision multiplicities, exhaustive-search work, meet-in-the-middle work and memory, subgroup structure, and compact normal forms.

### First fixed-point endpoint attack result

The bounded one-axis control family is now explicitly broken as a hard-problem candidate. With alphabet `((0,+t),(0,-t))`, (t=1/5000), and word length two, the four words map to two endpoint tuples, each with multiplicity two. The equivalence is exact at the symbolic mechanics level because the path stays on a single coordinate with the other Euler coordinates fixed; it is not a floating-point or quantization artifact. The test is `test_fixed_point_attack_exposes_same_coordinate_endpoint_equivalence`, and the attack record is `research/FINITE_ENDPOINT_ATTACK_REPORT_ALPHA.md`.

This is a negative-control result only. The first six-control mixed-axis census (±1/5000 on each Euler axis) produced 6, 22 and 46 distinct endpoints from 6, 36 and 216 words at lengths 1, 2 and 3. Maximum multiplicity reached 12 at length three. Formal symbolic-key and fixed-point distinct counts matched, so no additional quantization merges were observed in this small experiment. These results are recorded in research/FINITE_ENDPOINT_ATTACK_REPORT_ALPHA.md. Mixed-axis families beyond this tiny alphabet need further exhaustive and structural analysis.

### Immediate warning

A finite word-reconstruction problem is not automatically hard. A small generated subgroup, exploitable structure, or efficient decomposition defeats the candidate. Generic meet-in-the-middle search can reduce a length-\(L\) search from roughly \(|S|^L\) to roughly \(|S|^{L/2}\) time and memory. Parameter growth, honest evaluation cost, and quantum search costs must be measured.

## 4. Why exact arithmetic comes first

Floating-point matrix arithmetic is unsuitable as a cryptographic definition. It introduces tolerance choices, platform variation, and precision leakage. The first experiment uses exact rational arithmetic and canonical tuples. This makes the problem unambiguous; it does not make it secure.

The exact mathematical core is src/sabnam/crypto_research.py. The classical attack harness is src/sabnam/crypto_attacks.py, specified in research/CRYPTOGRAPHY_ATTACK_BASELINES_ALPHA.md. These modules intentionally contain no key generation, encryption, signing, KEM, or claim of one-wayness.

## 5. Research gates

| Gate | Required evidence | Status |
|---|---|---|
| R0 — Mathematical inventory | Existing objects and conventions mapped | Initial map recorded |
| R1 — Exact finite encoding | Canonical finite domain, endpoint equality and deterministic bit-level encoding | Bounded finite endpoint map specified: at most 64 controls, bounded rational half-angle tokens, fixed 12-term rational arctangent approximation, seven 128-fractional-bit integers and 168-byte encoding; equality is exact integer-tuple equality. The separate symbolic real-expression form remains noncanonical; hardness is unestablished |
| R2 — Correctness | Unit norm, closure, inverse, composition, deterministic encoding tests | Full Alpha CI passed on Python 3.10–3.13 after the finite rolling-path tests were added; all four matrix jobs passed |
| R3 — Structural attack | Subgroup, order, normal-form, collision analysis | Three illustrative generators proved infinite-order; no positive-word collisions through length 8; full subgroup/normal-form analysis pending |
| R4 — Classical attack | Exhaustive, meet-in-the-middle, algebraic and optimization baselines | Small-instance exhaustive endpoint census, one-axis equivalent-path collision, exact adjacent-axis reduction and two-generator translation inversion are implemented; six-control mixed-axis census measured at lengths 1–3. Larger scaling, optimized path reconstruction and broader normal-form attacks remain pending |
| R5 — Quantum analysis | Quantum search and applicable hidden-structure algorithms | Not started |
| R6 — Primitive design | Select primitive and formal security game after R0–R5 | Blocked |
| R7 — Independent review | External cryptanalysis and implementation review | Not started |

A failed gate is a valid research result. Do not conceal a polynomial-time attack or a small generated subgroup.

## 6. Claims prohibited at this stage

Do not claim post-quantum security, a one-way function, trapdoor, hash, commitment, signature, encryption scheme, KEM, hardness theorem, or reduction. Do not claim security based on geometric complexity, chaos, numerical instability, or large state spaces. Do not claim floating-point uncertainty supplies entropy.

For real-world protection, use established, correctly implemented and protocol-reviewed cryptography.

## 7. Next technical sequence

1. Finish subgroup and relation analysis for the illustrative rational-quaternion alphabet; no collisions through length 8 is not a hardness result.
2. Extend the initial six-control collision census to larger alphabets and word lengths; quantify endpoint multiplicities and reconstruction complexity.
3. Extend the exact adjacent same-axis path reduction to a broader normal-form analysis, then expand the local coordinate-edge family only through justified contact modes.
4. Determine whether a justified non-abelian internal coupling exists; do not invent an SU(2) connection to obtain noncommutativity.
5. Independently reproduce the fixed-point arithmetic, approximation/error bounds and decoder behaviour; specify all public leakage and test alternate parameters before treating the map as a candidate computational problem.
6. Compare exhaustive, meet-in-the-middle, algebraic and optimization attacks over increasing parameters.
7. Only if a meaningful hard average-case problem survives, specify a security parameter and quantum adversary model. Do not design encryption before then.

## 8. Traceability

- Existing definitions: research/SABNAM_COMPLETE_MATHEMATICAL_REFERENCE.md
- Existing cryptographic limits: research/CRYPTOGRAPHIC_POTENTIAL_ASSESSMENT.md
- Security requirements: research/SECURITY_FOUNDATIONS_AND_MATHEMATICAL_GATES.md
- Exact finite experiment: src/sabnam/crypto_research.py
- Classical attack harness: src/sabnam/crypto_attacks.py
- Attack specification: research/CRYPTOGRAPHY_ATTACK_BASELINES_ALPHA.md
- Mechanics-derived holonomy: research/MECHANICS_DERIVED_ROLLING_CONNECTION_ALPHA.md
- Finite coordinate-edge path encoding: research/FINITE_ROLLING_PATH_ENCODING_ALPHA.md
- Finite path implementation: src/sabnam/rolling_path_words.py
- Finite path tests: tests/test_rolling_path_words.py
- Holonomy implementation: src/sabnam/rolling_holonomy.py
- Rational quaternion experiment: research/QUATERNION_WORD_EXPERIMENT_ALPHA.md
- Reproducible word benchmark: benchmarks/crypto_word_experiment.py
- Tests: tests/test_crypto_research.py

**Current conclusion:** Alpha now has (i) an exact rational quaternion word testbed with classical attack baselines, (ii) mechanics-derived local rolling holonomy, and (iii) finite symbolic coordinate-edge path blocks with exact local integration. The fixed-point endpoint map now has exact integer equality on a bounded input domain. Initial one-axis and mixed-axis structural attacks show substantial many-to-one behaviour; larger alphabets and optimized reconstruction attacks remain open. No cryptographic security or post-quantum property has been established.
