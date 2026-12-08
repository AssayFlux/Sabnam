# SABNAM Security Foundations — Mathematical Readiness Gate

**Document ID:** SABNAM-SEC-FOUND-01  
**Author:** Md Safarujjaman  
**Working branch:** `Alpha`  
**Status:** Research specification; no cryptographic primitive or hardness claim  
**Purpose:** Separate the current geometric–algebraic research model from the additional mathematics required for a defensible security construction.

---

## 1. Executive finding

The current SABNAM equations define a reversible transport of a complex matrix along a prescribed spatial rotation path. They do **not** define a cryptographic one-way function, encryption scheme, key exchange, digital signature, or hard computational problem.

The present transport is

\[
\dot X=[\Omega(t),X],\qquad
\Omega(t)=-\frac{i}{2}\,\omega_s(t)\cdot\sigma,
\]

with solution

\[
X(t_1)=Q(t_1,t_0)X(t_0)Q(t_1,t_0)^\dagger.
\]

When the path and its parameters are known, the inverse is obtained by conjugation with \(Q^\dagger\). This is a useful mathematical reference model, but its reversibility is not a source of secrecy or computational hardness.

**Decision:** do not derive encryption or claim quantum resistance from the current equations. First define and analyze a precise finite computational problem.

## 2. Keep three mathematical objects separate

SABNAM should distinguish:

1. **Mechanical state:** the pose and admissible motion of the oloid.
2. **Internal mathematical state:** the matrix transported along that motion.
3. **Cryptographic state:** a finite, exactly encoded set of keys, messages, ciphertexts, and public parameters.

The current product space

\[
\mathcal M_{\mathrm{alg}}=SE(3)\times M_2(\mathbb C)
\]

is a continuous real manifold of dimension 14. It is not a finite cryptographic message space or key space. A cryptographic construction would require a separately defined finite family, for example

\[
\mathcal X_\lambda\subseteq\{0,1\}^{n(\lambda)},
\]

where \(\lambda\) is a security parameter and \(n(\lambda)\) is a specified bit length. The encoding, arithmetic, parameter generation, and failure behavior must be exact and canonical.

Do not silently identify floating-point matrices or physical coordinates with cryptographic bit strings.

## 3. Correct reference equations and conventions

### 3.1 Oloid geometry

Use body coordinates \((x,y,z)\) and the two unit generating circles

\[
C_1:\ x^2+(y+\tfrac12)^2=1,\ z=0,
\qquad
C_2:\ x=0,\ (y-\tfrac12)^2+z^2=1.
\]

The reference solid is

\[
B=\operatorname{conv}(C_1\cup C_2).
\]

This coordinate convention agrees with the construction in Dirnböck and Stachel (1997). It defines the reference body; it does not by itself define a rolling trajectory.

### 3.2 Pose and spatial twist

Write

\[
T(t)=\begin{pmatrix}R(t)&p(t)\\0&1\end{pmatrix}\in SE(3),
\qquad
\widehat\xi_s=\dot T T^{-1}
=\begin{pmatrix}\widehat\omega_s&v_s\\0&0\end{pmatrix}.
\]

The spatial-frame equations are

\[
\dot R=\widehat\omega_sR,
\qquad
\dot p=\omega_s\times p+v_s.
\]

For a body-fixed point \(b\in B\),

\[
x_b=Rb+p,
\qquad
\dot x_b=\omega_s\times(Rb+p)+v_s.
\]

These equations use the **spatial twist** convention. A body-twist convention must not be mixed into these formulas without the appropriate adjoint transformation.

### 3.3 Contact and no-slip constraints

For a fixed supporting plane \(n\cdot x=0\), with unit normal \(n\), define the gap

\[
h(T)=\min_{b\in B} n\cdot(Rb+p).
\]

Non-penetration requires \(h(T)\geq0\). Contact occurs when \(h(T)=0\), with material contact set

\[
C(T)=\operatorname*{argmin}_{b\in B} n\cdot(Rb+p).
\]

Ideal instantaneous no-slip requires

\[
v_s+\omega_s\times(Rb+p)=0
\qquad\text{for every }b\in C(T).
\]

This is a kinematic constraint, not a complete equation of motion. It does not determine \(\omega_s\) and \(v_s\) without the reduced contact geometry, initial conditions, and (for a physical prediction) a mechanical model. If the contact set contains more than one point, all pointwise constraints must be checked for compatibility.

Kuleshov, Hubbard, Peterson and Gede (2011) already analyze the oloid rolling on a horizontal plane and report integrable no-slip constraints. SABNAM must reproduce and compare with that work before claiming a new rolling law.

### 3.4 Matrix action and transport

Use the Pauli basis and write

\[
X=aI_2+\sigma(w),\qquad a\in\mathbb C,\quad w\in\mathbb C^3.
\]

For a lift \(U(t)\in SU(2)\) of \(R(t)\), fix

\[
\dot U=\Omega U,
\qquad
\Omega=-\frac{i}{2}\,\omega_s\cdot\sigma.
\]

Define the co-moving state \(Y=U^\dagger XU\). Direct differentiation gives the exact identity

\[
\boxed{\dot X=[\Omega,X]+U\dot YU^\dagger.}
\]

The current baseline chooses \(\dot Y=0\), giving

\[
\boxed{\dot X=-\frac{i}{2}[\omega_s\cdot\sigma,X],}
\qquad
\boxed{\dot a=0,\quad\dot w=\omega_s\times w.}
\]

For \(Q(t_1,t_0)=U(t_1)U(t_0)^\dagger\),

\[
X(t_1)=QX(t_0)Q^\dagger,
\qquad
X(t_0)=Q^\dagger X(t_1)Q.
\]

Trace, determinant, characteristic polynomial, eigenvalues, singular values, and Frobenius norm are preserved. These are standard unitary-similarity invariants, not new SABNAM invariants.

A general co-moving law would have the form

\[
\dot Y=F(t,Y;\mathcal G),
\]

where \(\mathcal G\) denotes explicitly defined geometric/contact data. In the world frame,

\[
\dot X=[\Omega,X]+U F(t,U^\dagger XU;\mathcal G)U^\dagger.
\]

This is only a **template**. It is not a proposed new law until \(F\), its domain, assumptions, physical/geometric derivation, and frame covariance are specified. Choosing an arbitrary nonlinear term merely to make the equation look novel is not acceptable.

## 4. Why the current equations do not provide cryptographic hardness

The baseline flow is explicitly invertible when its driving path is known. The inverse has essentially the same mathematical structure as the forward map. Standard invariants also constrain the output to the same unitary-conjugacy class.

Even a more complicated, chaotic, nonlinear, or high-dimensional reversible flow would not automatically be one-way. Sensitivity to initial conditions, numerical instability, a large state space, and a visually complicated trajectory are not proofs of computational hardness.

A security claim must be about a precisely specified adversarial task, not about how complicated a trajectory appears.

## 5. Minimum formal definition of a candidate hard problem

Before implementing a cryptographic primitive, specify a parameterized family of finite instances. A minimal public-key one-wayness experiment can be written:

1. \((pk,sk)\leftarrow\operatorname{KeyGen}(1^\lambda)\).
2. \(x\leftarrow D_\lambda\), where \(D_\lambda\) is an explicitly defined distribution.
3. \(y\leftarrow f_{pk}(x)\).
4. A classical or quantum adversary \(A\), given \((1^\lambda,pk,y)\), outputs \(x'\).
5. The adversary wins if \(x'\in D_\lambda\) and \(f_{pk}(x')=y\).

The required one-wayness statement is that, for every allowed efficient adversary \(A\), its success probability is negligible in \(\lambda\):

\[
\Pr\!\left[
f_{pk}(x')=f_{pk}(x)
\right]\leq\operatorname{negl}(\lambda).
\]

The experiment is only a definition scaffold. It does **not** assert that a suitable \(f_{pk}\) exists in SABNAM. A trapdoor construction additionally needs a mathematically specified secret key and an efficient inversion algorithm using that key.

For a real encryption/key-establishment goal, one-wayness alone is insufficient. The intended construction and security notion must be selected explicitly. For a public-key encryption or KEM, a modern target normally includes indistinguishability under adaptive chosen-ciphertext attack (IND-CCA), together with correctness, key validation, failure handling, and a complete protocol-level threat model.

## 6. Quantum-security requirements

A post-quantum claim must quantify over efficient **quantum** adversaries and state the computational problem on which the construction relies. It must include:

- a finite parameterized problem and exact input distribution;
- a reduction or other defensible argument connecting a successful attack to solving that problem;
- concrete parameter choices and estimates against known classical and quantum attacks;
- implementation analysis, including side channels, randomness, parsing, and failure behavior;
- independent cryptanalysis and comparison with standardized alternatives.

NIST's current principal standards include ML-KEM (FIPS 203), ML-DSA (FIPS 204), and SLH-DSA (FIPS 205). NIST describes ML-KEM's security in relation to the Module Learning With Errors problem. These standards are essential comparison points, not evidence that an unrelated geometric construction is secure.

No finite mathematical construction can honestly be labelled “unbreakable” or guaranteed to require millions of years to attack.

## 7. Required research gates

Do not move to an encryption implementation until these gates have been passed.

| Gate | Required result | Current status |
|---|---|---|
| G1 — Mechanics | Reproduce published oloid geometry, contact set, and no-slip motion | Open |
| G2 — Coupling | Define a non-arbitrary, frame-consistent internal coupling from geometric data | Open; a translational no-slip one-form is derived locally, but no coupling to the internal matrix state is established |
| G3 — Mathematics | Prove well-posedness, exact reversibility conditions, and any claimed invariants | Baseline plus a proved nonzero local point-contact translational curvature; global contact-mode analysis remains open |
| G4 — Discrete model | Define exact finite domains, encodings, parameters, and algorithms | Bounded finite endpoint implemented with seven 128-fractional-bit integers and 168-byte signed binary encoding; rational approximation guard tested; one-axis negative-control collision demonstrated; mixed-axis collision analysis, security game and hardness remain open |
| G5 — Hardness | State a concrete problem and analyze classical and quantum attacks | Not started; generic exhaustive and meet-in-the-middle attack harness exists, but no candidate hardness claim |
| G6 — Cryptographic security | Specify and prove an appropriate security notion, then obtain independent review | Not started |

A failed or equivalent-to-known result is useful research and must be recorded rather than hidden.

## 8. Immediate next work

1. Extend the six-control mixed-axis census (6, 22 and 46 distinct endpoints from 6, 36 and 216 words at lengths 1–3) to larger alphabets and word lengths; identify path-reduction normal forms and reconstruction attacks.
2. Reproduce the local path integrals independently and extend the finite control family only within explicitly certified contact-mode charts.
3. Analyse bounded path reconstruction, including exhaustive, meet-in-the-middle, algebraic and graph-based attacks.
4. Determine whether any geometry-derived coupling to the internal matrix state is justified; do not introduce an arbitrary SU(2) connection.
5. Define a security game and quantum adversary model only if a finite semantic problem survives classical attack.

## References

1. H. Dirnböck and H. Stachel, “The Development of the Oloid,” *Journal for Geometry and Graphics*, 1(2), 105–118 (1997). [Publisher PDF](https://www.heldermann-verlag.de/jgg/jgg01_05/jgg0113.pdf).
2. A. S. Kuleshov, M. Hubbard, D. L. Peterson, and G. Gede, “Motion of the oloid on the horizontal plane,” *Russian Journal of Nonlinear Dynamics*, 7(4), 825–835 (2011). [DOI: 10.20537/nd1104006](https://doi.org/10.20537/nd1104006).
3. NIST, *FIPS 203: Module-Lattice-Based Key-Encapsulation Mechanism Standard* (2024). [Publication](https://csrc.nist.gov/pubs/fips/203/final).
4. NIST, “Post-Quantum Cryptography — Security Evaluation Criteria.” [Evaluation criteria](https://csrc.nist.gov/projects/post-quantum-cryptography/post-quantum-cryptography-standardization/evaluation-criteria/security-(evaluation-criteria)).


## 9. Contact-history descriptors do not imply hardness

Alpha has a finite local point-contact path family whose coordinate-edge integrals have exact symbolic expressions, including named arctangent terms. That symbolic expression format is not a complete canonical representation of real values. Separately, the code defines a bounded finite endpoint function using a fixed 12-term rational arctangent approximation, explicit input bounds, a rational error guard, seven 128-fractional-bit integer outputs and a 168-byte canonical encoding. Equality for this finite function is exact integer-tuple equality. Thus the finite-encoding gate is implemented for this approximate function; equality with the exact-real mechanics endpoint is not claimed, and its computational hardness is unestablished. The current Alpha theory also defines a winding number for a closed planar contact-axis loop and proves that the published Kuleshov one-cycle branch has winding zero. The winding number is an ordinary integer degree, not a one-way function. It is efficiently computable from a sufficiently sampled path and provides no secrecy or computational hardness. The continuous matrix transport remains invertible by the inverse unitary. None of these results changes the cryptographic readiness decision in this document.


## 10. Mechanics validation status

The Kuleshov contact parameterization and ground-plane contact trajectories are now implemented and regression-tested. The reconstructed 3D pose is checked at both contacts on the open reduced branch. This does not close the hybrid contact problem or establish an ENOC full-cycle dynamics match. See research/VALIDATION_AND_MILESTONE_GATES.md.
