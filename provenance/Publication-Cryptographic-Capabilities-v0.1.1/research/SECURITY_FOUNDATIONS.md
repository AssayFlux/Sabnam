# SABNAM Security Foundations and Cryptographic Research Boundary

**Project:** SABNAM — Spatial Algebra and Bidirectional Nonlinear Analytical Mechanics  
**Branch:** Alpha  
**Status:** security research specification; no cryptographic primitive is implemented or claimed secure  
**Purpose:** define a defensible route from the mechanics research to a separately testable security programme.

## 1. Executive decision

SABNAM's current oloid geometry, complex-valued variables, SU(2) transport, reversible dynamics and numerical solvers are **not** a cryptographic primitive. They do not establish one-wayness, collision resistance, indistinguishability, quantum resistance or a computational lower bound. A reversible map with a known inverse is not a one-way function. A long runtime or a large continuous state space is not a security proof.

The security programme therefore has two independent tracks:

1. **Research track:** investigate whether a precisely defined, finite, average-case computational problem can be derived from a physical/geometric structure and shown hard under a defensible assumption or reduction.
2. **Deployment track:** use established, reviewed cryptographic standards for any real protection until a new construction has survived independent cryptanalysis and formal review.

No experimental, physical or mathematical result from the mechanics track transfers automatically into the security track.

## 2. Adversary and security goals

The long-term design target is a classical and quantum probabilistic polynomial-time adversary. The adversary may know all algorithms and public parameters, obtain public transcripts, choose inputs, adapt queries to the permitted interface, and exploit implementation side channels unless a narrower model is explicitly justified.

Every future proposal must specify:
- security parameter lambda and a concrete parameter schedule;
- public parameter distribution and exact key-generation distribution;
- public and secret inputs, including their bit-level encodings;
- correctness and failure probabilities;
- adversarial success event and advantage definition;
- classical and quantum oracle/query model;
- time, memory, query and preprocessing costs;
- leakage and side-channel assumptions;
- multi-user, multi-session and protocol-composition scope.

A statement such as "requires millions of years" is not meaningful without a reproducible attack model, hardware model, operation count, parallelism assumptions, energy/cost model and uncertainty range. Asymptotic hardness alone is not a concrete security estimate.

## 3. Required finite mathematical problem

A candidate SABNAM-derived primitive must not operate directly on floating-point trajectories. It must define a finite family of efficiently sampled instances indexed by lambda.

A generic one-wayness candidate would need:
- an efficiently sampled public instance pk;
- a secret witness w sampled from a specified distribution;
- a deterministic or explicitly randomized finite map F_lambda(pk, w);
- a public output y = F_lambda(pk, w);
- a precise inversion success event, including whether any valid preimage is accepted.

The intended one-wayness claim would have the form

\[
\Pr_{(pk,w),\,A}\!\left[
  F_\lambda(pk,w')=F_\lambda(pk,w)
\right]\leq \operatorname{negl}(\lambda),
\]

where A is any adversary within the declared resource bound and w' is its output. This expression is only a target definition; it is **not** a theorem about any current SABNAM map.

Before this problem can be evaluated, the design must settle:
- canonical integer/ring/field representation;
- exact encoding and decoding, including rejection of malformed values;
- precision, rounding and overflow rules;
- distribution of valid instances and secret witnesses;
- equivalence classes and whether multiple witnesses are acceptable;
- efficient honest evaluation and key generation;
- known classical and quantum attacks;
- reductions to established assumptions, or a clearly isolated new assumption.

Floating-point rounding, chaotic sensitivity, geometric path complexity and numerical non-reversibility must never be treated as cryptographic hardness.

## 4. Primitive-level proof obligations

A hard mathematical problem is not yet a secure protocol. The chosen primitive determines the proof target.

| Primitive | Minimum formal target |
|---|---|
| Key encapsulation | IND-CCA security in a stated classical/quantum model |
| Public-key encryption | IND-CCA security and explicit correctness/failure bounds |
| Digital signatures | EUF-CMA security and exact message/encoding rules |
| Hash function | collision, preimage and second-preimage resistance under explicit definitions |
| Key derivation | domain separation, extraction/expansion assumptions and context binding |
| Authenticated encryption | confidentiality and integrity under nonce/usage constraints |

A candidate construction must include a reduction with concrete loss, or state its new assumption plainly and subject it to independent attack. "Based on geometry" is not an assumption definition.

## 5. Safe deployment baseline

Until a SABNAM-specific design is independently reviewed, deployed systems must use established standards and vetted implementations. For post-quantum key establishment and signatures, evaluate the applicable NIST standards, including ML-KEM (FIPS 203), ML-DSA (FIPS 204) and SLH-DSA (FIPS 205), alongside current implementation guidance and migration requirements.

Do not invent a custom hybrid combiner. If classical and post-quantum mechanisms are combined, use a reviewed combiner and protocol construction with explicit downgrade resistance, transcript binding, key confirmation and domain separation.

Use a standard AEAD for data protection and a standard KDF for key derivation. Never use raw SABNAM matrices, quaternions, contact trajectories, floating-point values or public geometric invariants as secret keys or entropy sources without a separately justified entropy analysis and standardized extraction.

## 6. Research interface with the mechanics programme

The mechanics programme may contribute a candidate finite algebraic structure only if it supplies:
1. a finite representation independent of machine floating-point behaviour;
2. an efficiently computable public operation;
3. a well-defined secret/preimage relation;
4. a proof that honest evaluation is correct under all allowed encodings;
5. a reduction or explicit hardness assumption;
6. attacks against the exact distribution, including quantum algorithms.

The SU(2) transport currently used by SABNAM is standard group transport. Its inverse is available from the inverse propagator, and conjugation preserves standard invariants. A mechanics-derived translational one-form has now been obtained locally from the no-slip equations, and a finite symbolic coordinate-edge path family is implemented. This translational holonomy is not an su(2)-valued internal connection and has not been coupled to the matrix state. Adding a path-dependent internal connection would change the mathematical model, but path dependence alone does not imply one-wayness. Alpha now includes a bounded finite endpoint function for the local coordinate-edge path prototype. It uses at most 64 controls, bounded 16-bit rational half-angle tokens, a fixed 12-term rational arctangent polynomial and a seven-integer 128-fractional-bit output. Equality is exact integer-tuple equality for this approximate finite function; quantization collisions and reconstruction complexity remain open. If a path is public, its transport can generally be recomputed; if the path is hidden, the source and entropy of that secrecy must be specified. A reproducible six-control mixed-axis census found 6, 22 and 46 distinct endpoints from 6, 36 and 216 words at lengths one, two and three, with maximum multiplicity 12. After exact adjacent-axis reduction, 126 length-three normal forms still map to 46 endpoints. These are small-instance negative-control results, not a hardness estimate; larger mixed-axis attacks remain open.

## 7. Security engineering requirements

Any future implementation must include:
- constant-time secret-dependent operations where applicable;
- memory-safe parsing and strict input validation;
- canonical encodings and domain-separated transcripts;
- nonce uniqueness and key lifecycle rules;
- zeroization and secret-handling policy appropriate to the platform;
- side-channel, fault-injection and chosen-input analysis;
- known-answer tests, negative tests, fuzzing and cross-implementation vectors;
- reproducible builds, dependency pinning, provenance and release review;
- protocol-level analysis, not merely primitive-level analysis.

The Python mechanics package is research software and must not be used for production key generation, encryption, signatures or authentication.

## 8. Exit gates

| Gate | Required evidence | Status |
|---|---|---|
| S1 Threat model | adversary, goals, resource model and leakage scope | Specified here; needs review |
| S2 Finite candidate problem | exact bit-level problem and distributions | Not defined |
| S3 Correctness | formal correctness proof and test vectors | Not started |
| S4 Hardness | reduction or explicit assumption with attack analysis | Not started |
| S5 Quantum analysis | best-known quantum attacks and concrete parameters | Not started |
| S6 Protocol | standard composition and formal protocol target | Not started |
| S7 Implementation | constant-time, side-channel and implementation review | Not started |
| S8 Independent review | external cryptanalysis and sign-off | Not started |

## 9. Non-claims

At this stage SABNAM does not claim:
- a new cryptographic primitive;
- post-quantum or quantum-resistant security;
- a one-way function, trapdoor, hard lattice problem or hard group problem;
- a cryptographic key derivation method;
- a security level in bits or a time-to-break estimate;
- independent cryptanalysis or production readiness.

These are deliberate research boundaries, not omissions to hide. The next valid security milestone is to define and analyse a finite candidate problem—not to wrap the existing reversible mechanics equations in an encryption API.
