> **Historical-evidence warning (2026-12-07):** This report's finite-endpoint details and attack measurements refer to the earlier seven-field/168-byte endpoint whose orientation quaternion encoded twice the declared Euler angle. The active implementation now stores the exact rational SO(3) rotation matrix in a 12-field/288-byte endpoint. Treat prior finite-endpoint collision counts, test results and reconstruction campaigns as historical until rerun against the corrected implementation. The underlying local rolling one-form and gauge identity are not changed by this correction.

# SABNAM and Future Cryptographic Research: Potential, Limits, and Proof Obligations

**Status:** research assessment; not a cryptographic design or security proof  
**Target foundation:** SABNAM v0.1.0 Mathematics Foundation  
**Assessment date:** 2026-12-06  
**Scope:** mathematical and computational potential only; physical specimen validation remains out of scope

## Executive conclusion

SABNAM can reasonably be presented as a **potential research substrate** for future computational-security research because it brings together (i) explicit geometric state construction, (ii) constrained nonlinear evolution, (iii) path-dependent transport as a possible extension, (iv) numerical simulation and reproducibility infrastructure, and (v) a framework in which forward computation, inverse reconstruction, sensitivity and information loss can be studied separately.

That is a statement about research potential, not cryptographic security. The current v0.1.0 mathematics does **not** define a cryptographic primitive, a key-generation procedure, a ciphertext format, a security game, a hardness assumption, a reduction, a parameter set or an attack cost. It therefore does not establish resistance to classical computers, quantum computers or AI-assisted cryptanalysis.

The strongest honest conclusion is:

> SABNAM provides a testable mathematical-computational environment in which candidate geometric and path-dependent problems may be investigated for cryptographic suitability. Whether any such problem is one-way, hard on average, efficiently parameterizable and secure against quantum adversaries is an open research question.

A geometric model is not secure merely because it is complicated, nonlinear, reversible, high-dimensional or expensive to simulate. Cryptographic security requires a precisely defined problem and evidence that the best known attacks are infeasible at stated parameters.

## 1. What the existing foundation actually supplies

The current implementation contains the following components, each with a different security relevance.

| Existing component | Mathematical capability | Security relevance | Current limitation |
|---|---|---|---|
| Oloid convex-hull geometry and support functions | Deterministic geometric queries and exposed-face classification | A structured state space and geometric feature map | Public geometry is not a secret and does not create hardness |
| SE(3) poses and spatial twists | Rigid transformations and constrained kinematics | A language for composing state transformations | Standard, efficiently computable group operations |
| Point/segment no-slip constraints | Algebraic constraints on admissible motion | Candidate constraints for defining valid trajectories | Constraints alone do not define a hard inverse problem |
| Reduced mechanics and finite-site contact models | Forward numerical evolution under declared assumptions | A platform for studying nonlinear state evolution | Current models are idealized and finite; numerical cost is not a hardness proof |
| Pauli coordinates and SU(2) transport | Compact complex-matrix representation of rotations | A reversible state-transport mechanism | Standard representation theory; inverse is efficient when the path or propagator is known |
| Winding/degree descriptor | Topological invariant of a valid closed nondegenerate planar loop | Potential invariant or consistency check | Invariants are generally public and are not automatically secret or hard to compute |
| Reproducible tests and benchmarks | Repeatable implementation evidence | Enables attack benchmarking and independent replication | Tests verify selected behaviours, not security |

This separation matters: the geometric and mechanical models may supply candidate inputs or state transitions, while a future cryptographic construction would still need a distinct, formal security layer.

## 2. A precise result: current SU(2) transport is reversible, not one-way

Let (U(t)in SU(2)) satisfy a prescribed evolution and let (X_0) be a complex (2\times2) matrix. The current transport is

\[
X_1=U X_0 U^\dagger.
\]

Since (U\in SU(2)), it is unitary and (U^{-1}=U^\dagger). Therefore

\[
X_0=U^\dagger X_1 U.
\]

**Proposition 1 (efficient inverse when the propagator is known).**  
For any (U\in SU(2)) and any (X_0\in\mathbb C^{2\times2}), the map
\(\Phi_U(X)=UXU^\dagger\) is a bijection on the matrix space, with inverse
\(\Phi_U^{-1}(Y)=U^\dagger YU\).

**Proof.** Direct substitution gives
\[
\Phi_U^{-1}(\Phi_U(X))
=U^\dagger(UXU^\dagger)U
=(U^\dagger U)X(U^\dagger U)=X.
\]
The reverse composition is identical. The inverse requires a constant number of (2\times2) matrix multiplications, hence constant arithmetic cost. \(\square\)

This is a useful and rigorous boundary result: the implemented transport is suitable for reversible computation and consistency checks, but it is **not** a one-way function when (U) is available. Hiding (U) is not enough to claim security; a future design would have to define exactly what is public, what is secret, and why recovering the secret from public data is hard.

The same flow preserves similarity invariants:
\[
\operatorname{tr}(X_1)=\operatorname{tr}(X_0),\qquad
\det(X_1)=\det(X_0),
\]
and preserves the eigenvalue multiset. These invariants may be useful for verification, but they also expose information and must be included in any future leakage analysis.

## 3. Why geometric complexity is not a hardness assumption

A computational-security claim must not substitute any of the following for a hardness argument:

- a complicated-looking shape;
- a nonlinear differential equation;
- chaotic or sensitive numerical trajectories;
- a large number of simulation steps;
- floating-point instability;
- a long runtime on one implementation;
- an enormous continuous state space;
- a reversible physical or mathematical process;
- a winding number or other topological invariant;
- a claim that an attacker would need to search every possible trajectory.

For example, a system may be expensive to simulate forward while admitting a compact analytic inverse. Conversely, a numerically ill-conditioned inverse is not necessarily computationally hard: higher precision, symbolic elimination, lattice reduction, algebraic attacks or a different formulation may remove the apparent difficulty. Floating-point error and physical uncertainty are not cryptographic entropy.

Any proposed SABNAM-based problem must be expressed over finite, explicitly encoded objects. A cryptographic algorithm cannot rely on an ideal real number with infinitely many bits of precision. It must specify finite encodings, rounding rules, admissible states, parameter sizes and error handling.

## 4. A plausible research path, not a claimed primitive

A defensible future investigation is to study whether **constrained path reconstruction** or **path-sensitive transport reconstruction** can yield a well-defined computational problem.

One abstract research template is:

1. Publish a finite encoding of a geometric/mechanical model and all public parameters.
2. Define a secret input, such as a bounded discrete control sequence or a finite path description.
3. Define a deterministic forward map from that input to a public transcript.
4. Specify exactly what the transcript reveals, including endpoint transforms, invariants, contact events, tolerances and metadata.
5. Define the adversary's task: recover the secret, find any equivalent preimage, distinguish distributions, or predict a challenge bit.
6. Search for efficient classical and quantum algorithms, algebraic reductions, meet-in-the-middle methods, optimization attacks, differential attacks and side-channel leakage.
7. Reject the construction if the inverse is polynomial-time, if a low-dimensional invariant leaks the secret, or if parameter growth makes honest evaluation impractical.

A mechanics-derived path-dependent object has now been obtained locally from the existing no-slip equations, without inventing an SU(2) connection. For a smooth point-contact chart, the horizontal centre displacement is governed by the R^2-valued one-form
\[
\mathcal A_R(\dot R)
=-\Pi_n\left((\dot R R^T)^\vee\times Rb(R^Tn)\right),
\]
where b is the unique body support point and Pi_n projects onto the contact plane. In the chart R=R_z(c)R_y(b)R_x(a), n=e_3, its curvature includes
\[
F_{ac}=(-\cos c,-\sin c)^T
e0.
\]
A closed orientation rectangle with b=0 has exact horizontal displacement
\[
\Delta p_\parallel=(-\epsilon\sin\delta,-\epsilon(1-\cos\delta)).
\]
The orientation returns to its initial value but the centre is translated. This is a proved local mechanical holonomy result, documented in research/MECHANICS_DERIVED_ROLLING_CONNECTION_ALPHA.md and implemented in src/sabnam/rolling_holonomy.py.

This result improves the mathematical research substrate: path dependence is no longer merely a proposed extension. It still does not define a cryptographic primitive. In particular, closed-loop blocks based at the same orientation yield pure translations in the plane; these commute and add, so that restricted construction is structurally weak and should be used as a negative control. The a=0 subchart is even simpler: its translational one-form is exact, so displacement depends only on orientation endpoints. For two fixed rational closed-loop translation generators, an exact linear count-recovery attack reconstructs an equivalent path in polynomial time; this attack is implemented and tested on Alpha.

The earlier abstract SU(2)-connection template
\[
\dot U(t)=-A_{q(t)}(\dot q(t))U(t),\qquad
U(T)=\mathcal P\exp\left(-\int_0^T A_{q(t)}(\dot q(t))\,dt\right)
\]
remains a generic mathematical template, not a uniquely derived SABNAM SU(2) law. The new translational one-form is a different object. A coupling between translational holonomy and internal matrix transport would require its own physical or mathematical justification.

A finite local path family has now been implemented: coordinate-edge paths on the smooth point-contact chart, with rational half-angle controls, exact edge integration, a rational quaternion orientation endpoint, and a formal symbolic translation endpoint. See research/FINITE_ROLLING_PATH_ENCODING_ALPHA.md and src/sabnam/rolling_path_words.py. The exact symbolic endpoint still contains named arctangent terms and is not a canonical real-number representation. Alpha now also defines a separate bounded finite endpoint function: 16-bit rational half-angle tokens, at most 64 controls, a fixed 12-term rational arctangent polynomial, and a seven-integer 128-fractional-bit output with nearest/ties-to-even rounding. An exact rational alternating-series guard bounds the translation approximation error. Equality for this finite function is exact integer-tuple equality; quantization collisions and reconstruction complexity now become the attack questions. Its canonical byte encoding is exactly 168 bytes, consisting of seven signed 192-bit big-endian integers. A one-coordinate negative-control attack is demonstrated: four length-two words in the ±1/5000 a-axis alphabet collapse to two endpoints with multiplicity two each, due to exact one-dimensional path integration rather than quantization. See research/FINITE_ENDPOINT_ATTACK_REPORT_ALPHA.md.

The first collision/multiplicity census is now implemented and reproducible: for the six-control ±1/5000 mixed-axis alphabet, lengths 1, 2 and 3 yielded 6, 22 and 46 distinct endpoints from 6, 36 and 216 words, with maximum multiplicity 12 at length three. The exact adjacent-same-axis rewrite reduces the length-three word set to 126 normal forms, but these still map to 46 endpoints, so that elementary reduction does not explain the remaining collisions. Formal-key and fixed-point endpoint counts agreed, so no extra quantization merges appeared in this small sample. The next defensible investigation is to increase alphabet/word sizes, identify path-reduction normal forms, implement meet-in-the-middle and graph attacks, and then expand the local path domain only through certified contact modes. The adversary's task must distinguish recovering the original path from finding any equivalent preimage. All endpoint pose data, contact modes, winding information, precision choices and metadata count as potential leakage. Efficient classical and quantum reconstruction, subgroup structure, graph algorithms and meet-in-the-middle attacks must be tested before any hardness claim.
## 5. Formal requirements for a future candidate

Before calling any SABNAM-derived object a cryptographic primitive, the project must provide all of the following.

### 5.1 Finite mathematical definition

- A finite parameter set and security parameter (\lambda).
- Canonical bit-string encodings for keys, messages, states and outputs.
- A total, deterministic or explicitly randomized algorithm specification.
- Exact admissibility and rejection rules.
- Complexity bounds for honest key generation, evaluation and verification.
- A precise treatment of numerical approximation and implementation variance.

### 5.2 Security definition

Choose the primitive first. Examples include a one-way function, collision-resistant hash, commitment, signature, key encapsulation mechanism or authenticated encryption scheme. Each has a different security game. State the adversary's oracle access, success condition, resources, advantage and whether the attacker is classical or quantum.

A vague goal such as “cannot be broken” is not a security definition. A meaningful claim is parameterized, for example: every adversary in a stated resource class has advantage at most a stated bound, subject to an explicit assumption.

### 5.3 Hardness and reductions

- Identify a precise underlying computational problem.
- State whether the problem is worst-case or average-case and define the input distribution.
- Give a reduction from breaking the proposed primitive to solving the underlying problem, with quantitative loss.
- Analyze known classical and quantum algorithms.
- Explain why the problem is not reducible to a standard easy group, matrix, optimization or differential-equation computation.
- Do not describe a problem as post-quantum merely because it uses complex numbers, geometry, nonlinear mechanics or SU(2).

### 5.4 Cryptanalysis and implementation

- Publish parameter sets and a threat model.
- Provide independent reference implementations and test vectors.
- Measure time, memory, bandwidth and energy for honest operations and attacks.
- Test chosen-input, related-key, differential, algebraic, optimization and side-channel attacks as relevant.
- Obtain independent cryptographic review before making deployment recommendations.

## 6. A staged research programme with falsification gates

| Stage | Work | Pass condition | Falsification / stop condition |
|---|---|---|---|
| C0 — Model freeze | Specify finite state, path, connection, encoding and public leakage | Independent implementation agrees on test vectors | Ambiguous or non-canonical outputs |
| C1 — Inverse audit | Derive analytic and numerical inverse methods for every candidate map | No trivial inverse found under the stated public data | Efficient inverse or low-dimensional recovery |
| C2 — Attack baseline | Implement brute force, algebraic, optimization and structured attacks | Reproducible cost curves over parameter sizes | Attack scales polynomially or practical parameters are too small |
| C3 — Complexity analysis | Formalize the average-case problem and reductions | Defensible assumption and reduction with explicit loss | No meaningful reduction or distribution is easy |
| C4 — Quantum assessment | Analyze quantum query, hidden-structure, amplitude-amplification and applicable algebraic attacks | Conservative parameters with credible quantum cost model | Quantum algorithm defeats the proposed parameter regime |
| C5 — Independent review | External cryptographers review definition, proof and implementation | Written review with issues resolved | Unresolved fundamental flaw |
| C6 — Standardization comparison | Compare against established post-quantum schemes and protocols | Clear advantage beyond novelty of representation | No benefit or unacceptable cost |

Passing one stage does not imply passing later stages. In particular, a successful numerical benchmark is not evidence of computational hardness.

## 7. What v0.1.0 can claim

The current version may claim:

- a reproducible software foundation for declared oloid geometry, selected kinematics and scoped contact models;
- a complex-matrix/SU(2) transport implementation with tested forward/inverse consistency;
- a documented mathematical boundary showing why the current conjugation map is efficiently reversible when its propagator is known;
- a research architecture in which future finite, path-sensitive computational problems can be defined and attacked;
- an explicit cryptographic research roadmap with falsification gates.

The current version must not claim:

- a new cryptographic algorithm or protocol;
- a one-way function, collision-resistant hash, commitment, signature or key exchange;
- a cryptographic hardness theorem;
- resistance to Shor's algorithm, Grover's algorithm or quantum computers generally;
- “millions of years” to crack, light-speed security, unbreakability or equivalent guarantees;
- a unique physically derived SU(2) connection;
- independent cryptanalysis, peer review or post-quantum certification.

## 8. Research references and relation to established cryptography

The project bibliography should be used to support the geometry, mechanics, topology and matrix-transport portions of the mathematics paper. A cryptographic paper will additionally need primary sources for formal security definitions, reductions, complexity theory, quantum algorithms and post-quantum evaluation. Those references must be added and checked when a concrete primitive is selected; this document does not pretend that the existing mechanics bibliography supplies those sources.

A future comparison must include standardized post-quantum constructions and current public cryptanalysis. The relevant question is not whether SABNAM looks different, but whether it offers a precisely defined security problem, a credible reduction, conservative parameters and a measurable advantage over established approaches.

## 9. Final assessment

**Potential as a research direction: yes, conditionally.** The combination of explicit geometric constraints, path evolution, transport and reproducible computational experiments gives SABNAM a coherent place to investigate candidate finite computational problems.

**Potential as a presently supported cryptographic primitive: not demonstrated.** The current SU(2) transport is efficiently invertible when its propagator is known, and no alternative hard problem has yet been specified.

**Post-quantum security: not established.** This remains a separate research objective requiring formal definitions, reductions, attack analysis and independent specialist review.

The scientifically useful result at this stage is not a claim of unbreakability. It is a clear boundary between what has been implemented, what has been proved, what can be investigated next and what evidence would falsify the cryptographic direction.
