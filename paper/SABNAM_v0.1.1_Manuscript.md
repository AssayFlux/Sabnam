# SABNAM v0.1.1: Mathematical Foundations and Bounded Adversarial Assessment of a Finite Rolling-Path Encoding

**Md Safarujjaman** · Independent researcher · ORCID: 0009-0003-0132-332X  
Repository snapshot: `Publication/Cryptographic-Capabilities/v0.1.1`  
Manuscript version 1.0 · 7 December 2026

**Research preprint — not peer reviewed.** This manuscript reports mathematical derivations, a bounded internal cryptanalysis campaign and software evidence. It does not present a cryptographic primitive and does not claim post-quantum security.

## Abstract

**Background:** SABNAM (Spatial Algebra and Bidirectional Nonlinear Analytical Mechanics) is a mathematical and computational framework based on an oloid convex body, rigid-body contact kinematics, a local rolling connection, and standard SU(2)/SO(3) transport. A finite rolling-path endpoint encoding was investigated as a possible source of cryptographic hardness.

**Methods:** We audited the unchanged mathematical model and finite endpoint interface, specified equivalent-preimage reconstruction as the adversarial objective, revalidated an orientation-encoding correction, and examined exhaustive small-instance collisions, gauge-signature reconstruction and state-aware dynamic programming. Positive mathematical results, including a corrected pairwise hybrid homotopy theorem, were documented separately from cryptographic claims.

**Results:** The current finite interface is bounded (maximum path length 64; fixed-width 288-byte endpoint) and does not define an asymptotic security family. After correcting an orientation field that previously represented twice the declared Euler angle, the exact rational SO(3) endpoint encoding was revalidated. A six-control census found 6, 22, 46 and 70 distinct endpoints from 6, 36, 216 and 1,296 words at lengths one through four. Gauge-signature reconstruction verified equivalent preimages for all 70 distinct length-four endpoints and 18/18 deterministic targets at lengths five through eight. State-aware dynamic programming also produced verified equivalent preimages in reported 12-control/length-five and 18-control/length-four cases. A constructive proof establishes that the specified strict point-mode loops of fibre winding 1 and 3 are homotopic with their complete SE(3) endpoint fixed under a prescribed-control, piecewise-C1 convention permitting isolated transversal point-to-point switches with one-sided translational-velocity corners.

**Conclusions:** The examined finite candidate receives an internal NO-GO decision: tested families admit equivalent-preimage reconstruction, and no mechanics-justified scalable hardness family, security reduction, average-case sampler or candidate-specific quantum resource analysis is established. The homotopy theorem is a positive kinematic/topological result, not a cryptographic result. No encryption, KEM, signature, one-way function, collision-resistant hash or post-quantum capability is claimed. External specialist review remains outstanding.

**Keywords:** oloid; rolling kinematics; geometric phase; holonomy; SU(2); SO(3); hybrid paths; equivalent preimage; cryptanalysis; post-quantum cryptography; reproducible research.

## 1. Introduction

The oloid is the convex hull of two congruent circles in perpendicular planes, each passing through the centre of the other. Its geometry and classical rolling motion have been studied previously [1,2]. SABNAM consolidates a declared oloid construction, support geometry, ideal point/segment no-slip kinematics, selected reduced mechanical models, compliant-contact and impact models, and matrix transport in a reproducible software and research framework. The earlier mathematical-foundations manuscript (SABNAM v0.1.0) explicitly described its scope as mathematical and computational, distinguished model-specific proofs from simulations, and disclaimed a cryptographic system [3].

The later cryptographic-capabilities branch examined whether the existing rolling connection and its finite endpoint representation could define a useful computational problem. Path dependence, nonzero curvature, a large state representation, noncommutativity or numerical expense do not by themselves imply one-wayness or computational hardness. Cryptographic claims require a precisely specified adversarial task, public and secret information boundaries, an instance distribution and security parameter, and a defensible security argument [4].

This paper records both positive mathematical results and negative cryptanalytic evidence. It does not make the negative result stronger than the evidence permits. It delimits what was tested, what was reconstructed, what remains untested and what cannot currently be claimed.

## 2. Mathematical and computational model

### 2.1 Oloid support geometry and contact

Let R > 0 be the generating-circle radius. In body coordinates define

C1 = {(x,y,0) : x² + (y + R/2)² = R²},

C2 = {(0,y,z) : (y − R/2)² + z² = R²},

and B = conv(C1 ∪ C2).

For q = (qx,qy,qz), let rho1 = sqrt(qx² + qy²) and rho2 = sqrt(qy² + qz²). The two circle minima are

m1(q) = −(R/2)qy − R rho1,   m2(q) = +(R/2)qy − R rho2,

so h-minus_B(q) = min{m1(q),m2(q)}. For nonzero q, the exposed minimizing face is a point or a segment; a tie selects the segment joining the two circle minimizers when both projected directions are nonzero. The segment length is sqrt(3) R, a known oloid property rather than a new discovery [2,3].

For pose T = (Q,p) in SE(3), fixed plane normal n and spatial angular velocity omega_s = (Qdot Q-transpose) vee, a body point b has world position x = Qb + p. Ideal point no-slip gives

p_dot = −omega_s cross Qb.

For a nondegenerate straight segment with world endpoints x0 and x1, d = x1 − x0, a single spatial twist enforces no-slip along the entire segment if and only if

omega_s cross d = 0,   v_s = −omega_s cross x0.

These are kinematic constraints. They do not determine omega_s(t), contact forces or a force-driven frictional trajectory.

### 2.2 Local rolling connection and gauge reduction

On the declared smooth point-contact chart, horizontal translation is represented by an R2-valued local connection. The branch records the gauge decomposition

A = dPhi + u(c) da,   u(c) = (sin c, −cos c) transpose.

The local curvature is nonzero in the stated chart, with F_ac = (−cos c,−sin c) transpose and the other coordinate components zero. Nonzero curvature establishes local path-dependent translational holonomy; it does not establish that the path integral is hard to invert.

For a coordinate-edge path W, the gauge term means translation can be expressed through the endpoint potential Phi(qf) − Phi(q0) and weighted net a-increments grouped by the c-levels at which those increments occur. The ordered path history is therefore compressed by the public endpoint map. This factorization is the central structural observation behind the reconstruction attacks. It is scoped to the documented chart and coordinate-edge family, not every possible hybrid contact path.

### 2.3 Matrix transport and topology

The internal matrix state uses the Pauli basis and the standard SU(2) adjoint action. For a known propagator U,

X1 = U X0 U-dagger,   X0 = U-dagger X1 U.

Thus the operation is explicitly reversible when U is known. The conjugation action also identifies U and −U, so it does not retain the sign of the fundamental SU(2) lift.

A contact-axis winding number is defined only for a closed, continuous, nondegenerate planar contact-axis loop. It is the standard degree of a map S1 to S1 and is homotopy invariant only while those hypotheses are preserved [5]. It is a public path descriptor, not a secret or a demonstrated hardness measure.

## 3. Cryptographic candidate and threat model

### 3.1 Finite endpoint interface

The candidate under examination is a deterministic finite encoding of a bounded coordinate-control word. Its current interface uses a maximum word length of 64, bounded rational half-angle controls, a prescribed finite arctangent approximation, fixed-point rounding and a canonical endpoint consisting of twelve signed 192-bit integers (288 bytes). These constants describe a finite software interface. They do not constitute an asymptotic security parameter or a family with a mechanics-justified scaling rule.

The attack objective is equivalent-preimage reconstruction. Given the public initial chart state, control alphabet, target length and complete encoded endpoint, an attacker succeeds by returning any word of the required length that evaluates to exactly the same canonical endpoint bytes. Recovery of the originally sampled word is not required. Equality in this finite experiment means exact equality of the encoded 288-byte record, not equality of ideal real-valued endpoints.

### 3.2 Public information and missing security specification

The examined model treats the control alphabet, initial state, word length, endpoint rules and endpoint output as public. No secret key or hidden propagator is supplied by the mechanics. No approved instance sampler defines an average-case distribution over alphabets, lengths and target words. Consequently, success rates cannot be generalized from the reported target sets to an unspecified distribution.

A future cryptographic candidate would require a security parameter, a scalable instance family, explicit public/secret setup, an exact correctness relation, a formal security game, an adversarial cost model and either a reduction or a clearly stated and independently scrutinized hardness assumption [4]. None is currently established for the SABNAM finite endpoint.

## 4. Methods

### 4.1 Orientation-encoding correction

An implementation audit identified that the former quaternion endpoint field used (cos theta, sin theta) for a declared Euler angle theta = 2 arctan(t). Under the standard unit-quaternion convention, that pair represents an SO(3) rotation by 2 theta rather than theta. The previous test checked unit norm but did not compare the represented rotation with the declared Euler matrix.

The endpoint orientation was corrected to store the exact rational SO(3) matrix for Rz(c) Ry(b) Rx(a). The canonical endpoint was expanded from seven to twelve signed 192-bit integers, increasing the fixed record from 168 to 288 bytes. The mechanics equations and local rolling one-form were not changed. Exact matrix orthogonality, determinant and closed-form rotation tests were added.

### 4.2 Exhaustive collision census

For the six-control mixed-axis alphabet (a, plus/minus t), (b, plus/minus t), (c, plus/minus t), with t = 1/5000, the finite endpoint was evaluated over every word for lengths one through four. Distinct endpoint records and endpoint multiplicities were counted. These are exhaustive observations for this specific finite alphabet and lengths only.

### 4.3 Gauge-signature reconstruction

The gauge decomposition yields a reduced signature in which net a-increments are grouped by c-level. In the restricted three-level family {−t, 0, +t}, the weighted translation equations form a rational 3 by 3 linear system for the level sums. The reconstruction implementation solves this system, propagates fixed-point uncertainty, decodes the terminal Euler state and constructs a same-length witness with a bounded layered dynamic program. Every candidate witness is checked by the actual finite endpoint implementation and accepted only if all twelve serialized fields match exactly.

### 4.4 Generic state-aware dynamic programming

A second attack merges prefixes only when both their current Euler state and exact formal accumulated-translation state agree. It retains a witness and verifies the final candidate against the actual finite endpoint. This attack is distinct from the repository's pure quaternion meet-in-the-middle baseline: the latter omits state-dependent path translation and is not treated as a full-map attack.

### 4.5 Hybrid homotopy proof audit

The positive homotopy result was assessed separately from cryptographic security. It uses the original support geometry and point no-slip law. It does not insert positive-duration segment-flow arcs. Its admissible category permits continuous pose paths that are piecewise C1, with no-slip on open mode intervals and isolated transversal point-to-point tie crossings at which one-sided translational derivatives may have a corner. A prior construction using positive-duration segment-flow arcs at arbitrary tie points was withdrawn because those points had not been shown to lie on a common segment-flow integral curve.

## 5. Results

### 5.1 Corrected finite endpoint revalidation

The corrected endpoint campaign was recorded on code/test commit `35f6194a5a690025d01320e7e694fe0863b9d542`, with GitHub Actions run 47782488640 passing 271 tests on Python 3.10–3.13. The run also recorded successful worked examples, attack re-execution, figure generation, package builds and distribution validation. These are software and finite-experiment results, not proofs of security or independent mathematical review.

| Word length | Candidate words | Distinct endpoints |
|---:|---:|---:|
| 1 | 6 | 6 |
| 2 | 36 | 22 |
| 3 | 216 | 46 |
| 4 | 1,296 | 70 |

At length four, the maximum observed endpoint multiplicity was 56. These results demonstrate collisions in the tested finite map. They do not establish an asymptotic collision rate.

### 5.2 Equivalent-preimage reconstruction

Gauge-signature reconstruction verified same-length witnesses for all 70 distinct length-four endpoints and for 18 deterministic targets at lengths five through eight (88/88 reported targets). The longer-path campaign was sampled, not exhaustive.

| Alphabet size | Word length | Candidate words | Final DP states | Result |
|---:|---:|---:|---:|---|
| 12 | 5 | 248,832 | 2,988 | Exact endpoint match |
| 18 | 4 | 104,976 | 4,914 | Exact endpoint match |

The two dynamic-programming examples are bounded benchmarks, not exhaustive searches over their entire word spaces. For each fixed finite rational alphabet, the formal coefficient-state argument gives a polynomial-in-length upper bound O(L^(2d)), where d depends on the fixed alphabet's independent rational parameters. This is not a uniform polynomial bound when d grows with a security parameter, and it is not a lower bound against all possible algorithms.

### 5.3 Attacks not demonstrated

The current evidence does not include a validated lattice reduction, integer-optimization, SAT/SMT or full-map state-aware meet-in-the-middle attack. These methods are unimplemented or not demonstrated; they must not be described as successful attacks. Their absence also does not establish security.

For an ideal unstructured search space of N legal words with M accepted preimages, Grover search gives a generic query baseline of order O(sqrt(N/M)) [6]. This is not a candidate-specific quantum attack or a resource estimate. No reversible circuit for the exact fixed-point evaluator, logical-qubit count, gate count/depth or error-correction estimate has been produced. A generic Grover expression cannot establish post-quantum security, particularly where classical reconstruction already succeeds on the tested finite families.

### 5.4 Pairwise hybrid homotopy theorem

The mathematical branch also proves a positive result that must not be confused with a cryptographic result. Let n = e3 and let S(x,y,z) = (z,−y,x), so S is in SO(3), S squared = I and R0 = S. For each integer k, define Rk(t) = Zn(2 pi k t) R0, 0 <= t <= 1. The support direction is constant and each loop remains in strict C1 point mode. The original point no-slip law gives zero net translation for these integer-turn loops.

**Theorem (pairwise, model-scoped).** The specified strict point-mode loops with fibre winding 1 and 3 are homotopic through admissible contact paths while the complete SE(3) endpoint remains fixed, under the prescribed-control, piecewise-C1 convention allowing isolated transversal point-to-point tie crossings with one-sided translational-velocity corners.

The construction contracts a based 4 pi orientation bubble using a unit-quaternion homotopy, makes the orientation homotopy transverse to the tie hypersurface, integrates the original point no-slip law on open point-mode intervals, and corrects the continuous endpoint translation error exactly using two independent strict point-mode rectangle holonomies. It does not use positive-duration segment-flow intervals.

The result does not classify arbitrary hybrid paths, positive-duration segment intervals, globally C1 twist-continuous paths or force-driven frictional dynamics. Under a stricter regularity convention, the theorem does not apply. Integer winding remains invariant for homotopies confined to the strict point-mode domain, but not for this explicit full-hybrid pair. This is a positive kinematic/topological result only.

### 5.5 Proof architecture and exact translation closure

The pairwise theorem uses the original support discriminator and no-slip law. Let n = e3 and define the proper rotation S(x,y,z) = (z,−y,x). Then S² = I, det(S) = 1, R0 = S and q0 = R0-transpose n = e1. At this base point the documented discriminator satisfies Delta(q0) = −1, so the boundary loops lie strictly in point mode C1. Define Rk(t) = Zn(2 pi k t)R0 for k = 1,3. The support direction is constant, and integrating the original point no-slip law gives zero net translation for each integer-turn loop.

The winding-three loop differs from the winding-one loop by a based 4 pi orientation bubble. Its unit-quaternion lift is

    Q(t) = (cos(2 pi t), 0, 0, sin(2 pi t)).

A based contraction is obtained by taking e0 = (1,0,0,0), m = (0,1,0,0), x_s(t) = (1−s)Q(t)+s e0 and

    Q_s(t) = [2 x_s(t) + (||x_s(t)||²−1)m] / (||x_s(t)||²+1).

This remains on S3, fixes the endpoints and contracts the 4 pi bubble. Projecting to SO(3) and concatenating after the first 2 pi turn gives the based orientation homotopy.

The tie set Sigma = {R : Delta(R-transpose n)=0} is a smooth embedded hypersurface. The projection R -> R-transpose n is a submersion and the previously derived tie identity grad_q Delta = −d, with ||d|| = sqrt(3), makes zero a regular value. Relative transversality, fixing tie-free boundary collars, and a generic Morse perturbation of the homotopy parameter make each slice meet Sigma at finitely many isolated times. No slice contains a positive-duration tie interval.

On each open point-mode interval, set omega_s = (partial_t R_s R_s-transpose) vee and integrate the original law p_dot_s = −omega_s cross (R_s b_active). At an isolated tie time the value of the integrand is immaterial. The pose is continuous and piecewise C1; one-sided translational derivatives may have a corner at a transversal point-to-point switch. Dominated convergence away from the finite tie-time set proves continuity of the integrated translation family. The intermediate endpoint error D(s) is continuous, bounded and lies in the support plane because the orientation endpoints and contact height are fixed.

For exact endpoint correction, use the already-derived local connection in the symmetry-transformed strict point chart. A closed b=0 rectangle in (a,c) has holonomy

    H(alpha,delta) = alpha [u(0)−u(delta)]
                   = alpha (−sin(delta), cos(delta)−1).

Choose epsilon = 0.04, v1 = H(1,epsilon), and v2 = H(1,2 epsilon). Then

    det[v1 v2] = 2 sin(epsilon)(1−cos(epsilon)) > 0.

Thus v1 and v2 span the two-dimensional contact plane. Solve (alpha(s),beta(s)) = −[v1 v2]^{-1}D(s). The coefficients are continuous and bounded. Choose a finite N large enough that |alpha(s)|/N and |beta(s)|/N are below 0.1 for every s, and append N small rectangles of each type. Their total displacement is exactly −D(s). Each correction remains in the strict transformed point chart, and the correction widths vanish at the two homotopy boundaries. The complete SE(3) endpoint is therefore fixed throughout.

This proof depends essentially on the Stage 2 piecewise-C1 transversal-switch convention. It does not prove a homotopy through globally C1 twists or through paths with positive-duration segment-flow intervals.


## 6. Discussion

The evidence supports a bounded negative conclusion about the current finite endpoint candidate. The gauge decomposition compresses path information into endpoint and level-wise aggregate data. The corrected implementation removes an orientation-representation defect, but the corrected endpoint remains reconstructible on the reported attack sets. The finite output size and maximum path length do not supply an asymptotic security family. The absence of an instance sampler prevents meaningful average-case success estimates. The absence of a candidate-specific quantum circuit prevents resource estimates. No reduction or defensible hardness assumption has been stated.

The positive mathematical results remain valuable independently of cryptography. The local rolling connection has nonzero curvature in its declared chart. The oloid support and point/segment kinematic results remain model-scoped. The pairwise hybrid homotopy theorem resolves a specific endpoint-preserving question under a precise piecewise-C1 convention. None of these facts creates a secret, a one-way map or a hard inversion problem.

The SU(2) transport must be interpreted accurately. When its propagator is known, conjugation has an explicit inverse. The fundamental lift sign is erased by the adjoint action. Similarly, contact-axis winding is a standard topological degree and is directly computable from a valid sampled loop. These objects may be useful mathematical descriptors, but their existence is not a cryptographic security argument.

Post-quantum cryptography is not a synonym for complicated mathematics. Contemporary standards specify concrete algorithms and relate their security to explicit computational problems, such as the module-LWE basis for ML-KEM [7]. SABNAM currently has no analogous parameterized problem, reduction or candidate-specific analysis. Therefore this manuscript makes no claim that SABNAM is quantum-resistant or suitable for deployment.

## 7. Limitations

1. Endpoint experiments concern a fixed finite interface and specific finite control alphabets.
2. Reported longer-path reconstructions are deterministic samples, not exhaustive enumeration.
3. No average-case sampler, formal security game or candidate-specific hardness reduction is available.
4. Lattice, integer-optimization, SAT/SMT and full-map meet-in-the-middle attacks are not demonstrated.
5. No candidate-specific quantum circuit or resource estimate exists.
6. The pairwise hybrid homotopy theorem applies only to the specified winding-1/3 pair and stated piecewise-C1 transversal-switch convention.
7. Positive-duration segment intervals, globally C1 twist continuity and force-driven frictional hybrid dynamics remain outside that theorem.
8. Independent external mathematical review, cryptographic review and novelty review have not been completed.
9. Reported CI and tests establish software execution for identified snapshots, not theorem validity, novelty, security or physical validation.

## 8. Reproducibility and availability

The repository preserves the implementation, tests, attack drivers, mathematical proofs, benchmark records, provenance and dated research reports. The corrected endpoint test campaign is associated with commit `35f6194a5a690025d01320e7e694fe0863b9d542` and workflow run 47782488640. The documentation-only branch head used for this manuscript preparation is `426f7f3ef3bfd0b7fc4e6261b8d1c474f6343f16`, whose workflow run 47809957471 completed successfully. The latter run verifies the repository snapshot's CI workflow; it does not mean every historical experiment was re-executed at that documentation-only head.

Reproduction commands from a clean checkout:

```bash
python -m pip install -e ".[dev]"
python -m pytest
python scripts/reproduce_examples.py
python -m build
python -m twine check dist/*
```

The exact attack-specific drivers and assumptions are listed in `research/STAGE_5_ADVERSARIAL_CRYPTANALYSIS.md`. Any re-run should record the exact commit, Python version, dependency versions, platform, command, output and random seed where applicable.

## 9. Conclusion

SABNAM v0.1.1 records a mathematical and computational framework, a positive pairwise hybrid homotopy theorem under explicit assumptions, and a bounded negative cryptanalysis of the current finite rolling-path endpoint candidate. The tested finite candidates admit equivalent-preimage reconstruction. No scalable hardness family, reduction, cryptographic primitive or post-quantum security property is established. The appropriate conclusion is a bounded internal NO-GO for the examined candidate, not a universal impossibility theorem for every future SABNAM-derived construction.

## Declarations

**Author contributions:** Md Safarujjaman conceived and developed the SABNAM framework, mathematical models, software, experiments and manuscript. Sole author.

**Funding:** No external funding is recorded for this work.

**Competing interests:** None declared by the author; confirmation is required before formal deposit.

**Data and code availability:** Source code, tests, mathematical research records, attack implementations and benchmark drivers are available in the SABNAM repository. The archived release should identify the exact immutable Git commit and include reproducibility files.

**Ethics and experimental data:** No human or animal subjects were involved. No physical specimen measurements or laboratory data are reported.

**AI assistance:** An AI assistant (ChatGPT, OpenAI) was used to assist with document organization, editing, formatting and research-audit preparation. The author is responsible for checking all mathematical statements, references, code claims and final wording, and should confirm this disclosure before deposit.

**Review status:** Research preprint; not peer reviewed. Independent specialist mathematical review, cryptographic review and novelty assessment remain outstanding.

## References (Vancouver style)

1. Dirnböck H, Stachel H. The development of the oloid. J Geom Graph. 1997;1(2):105-118.
2. Kuleshov AS, Hubbard M, Peterson DL, Gede G. Motion of the oloid on the horizontal plane. Russ J Nonlinear Dyn. 2011;7(4):825-835. doi:10.20537/nd1104006.
3. Safarujjaman M. SABNAM v0.1.0: Mathematical foundations, computational formulations, and reproducible numerical studies [preprint]. 2026. Repository: https://github.com/AssayFlux/Sabnam.
4. Katz J, Lindell Y. Introduction to modern cryptography. 3rd ed. Boca Raton: CRC Press; 2020.
5. Hatcher A. Algebraic topology. Cambridge: Cambridge University Press; 2002.
6. Grover LK. A fast quantum mechanical algorithm for database search. In: Proceedings of the Twenty-Eighth Annual ACM Symposium on Theory of Computing; 1996 May 22-24; Philadelphia, PA. New York: ACM; 1996. p. 212-219. doi:10.1145/237814.237866.
7. National Institute of Standards and Technology. Module-lattice-based key-encapsulation mechanism standard. FIPS 203. Gaithersburg (MD): NIST; 2024. doi:10.6028/NIST.FIPS.203.
8. Hall BC. Lie groups, Lie algebras, and representations: an elementary introduction. 2nd ed. Cham: Springer; 2015. doi:10.1007/978-3-319-13467-3.
