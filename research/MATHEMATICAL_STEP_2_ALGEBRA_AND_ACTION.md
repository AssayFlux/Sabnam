# SABNAM Step 2 — Internal Algebra and Spatial Action

**Document ID:** SABNAM-MATH-STEP-02  
**Version:** 1.0  
**Date:** 2026-12-05  
**Status:** Formal baseline construction using established mathematics; no novelty claim

## 1. Purpose

Step 1 paired a rigid spatial pose with an internal complex vector. Step 2 gives the internal state a precise algebraic structure and defines how spatial orientation acts on it. We use an established matrix algebra and the standard SU(2)-SO(3) correspondence as a reference model. This step does not define time evolution, rolling dynamics, a new multiplication law, or a cryptographic primitive.

## 2. Internal algebra

Choose the complex matrix algebra

\[
\mathcal A=M_2(\mathbb C)=
\left\{\begin{pmatrix}a&b\\c&d\end{pmatrix}:a,b,c,d\in\mathbb C\right\}.
\]

As a complex vector space, \(M_2(\mathbb C)\) has dimension four and is linearly isomorphic to \(\mathbb C^4\), for example by \(\operatorname{vec}(X)=(a,b,c,d)^T\). This specializes Step 1 to \(m=4\).

The working state space is

\[
\boxed{\mathcal M_{\mathrm{alg}}=SE(3)\times M_2(\mathbb C).}
\]

Its real dimension is \(6+2(4)=14\).

For \(X,Y\in\mathcal A\), use ordinary matrix addition and multiplication, and for \(\lambda\in\mathbb C\), ordinary scalar multiplication. The identity is \(I_2\). Matrix multiplication is associative and distributive, but generally noncommutative.

Define the adjoint \(X^\dagger=\overline X^{\,T}\), trace \(\operatorname{tr}(X)\), and determinant \(\det(X)\) in their standard matrix meanings. In particular,

\[
(XY)^\dagger=Y^\dagger X^\dagger,\qquad
(X^\dagger)^\dagger=X.
\]

Thus \(\mathcal A\) is the standard associative, unital, noncommutative algebra over \(\mathbb C\). No new algebraic axiom is introduced.

## 3. Pauli coordinates

Use the Pauli matrices

\[
\sigma_1=\begin{pmatrix}0&1\\1&0\end{pmatrix},\quad
\sigma_2=\begin{pmatrix}0&-i\\i&0\end{pmatrix},\quad
\sigma_3=\begin{pmatrix}1&0\\0&-1\end{pmatrix}.
\]

Together with \(I_2\), they form a complex basis of \(M_2(\mathbb C)\). Every \(X\) has a unique decomposition

\[
X=aI_2+\sigma(w),\qquad
\sigma(w)=w_1\sigma_1+w_2\sigma_2+w_3\sigma_3,
\]

where \(a,w_1,w_2,w_3\in\mathbb C\) and \(w\in\mathbb C^3\).

## 4. Spatial rotation action

Define

\[
SU(2)=\{U:U^\dagger U=I_2,\det U=1\},
\quad
SO(3)=\{R:R^TR=I_3,\det R=1\}.
\]

The standard homomorphism \(SU(2)\to SO(3)\) is a double cover: each \(R\in SO(3)\) has two lifts \(U_R\) and \(-U_R\).

For either lift define

\[
\boxed{\alpha_R(X)=U_RXU_R^\dagger.}
\]

This is independent of the lift sign. With the standard Pauli convention,

\[
U_R\sigma(w)U_R^\dagger=\sigma(Rw),
\]

so

\[
\boxed{\alpha_R(aI_2+\sigma(w))=aI_2+\sigma(Rw).}
\]

The real matrix \(R\) acts complex-linearly on \(w\). The maps satisfy

\[
\alpha_{R_1R_2}=\alpha_{R_1}\circ\alpha_{R_2},
\quad \alpha_{I_3}=\operatorname{id},
\quad \alpha_{R^{-1}}=(\alpha_R)^{-1}.
\]

For a rigid pose \(T=(R,p)\in SE(3)\), define \(\rho(T)=\alpha_R\). Translation acts trivially in this reference model. This is an explicit modelling choice, not a physical law derived from oloid rolling.

## 5. Preserved standard structure

Unitary conjugation preserves addition, multiplication, identity, adjoint, trace, determinant, eigenvalues and unitarily invariant norms. In particular,

\[
\operatorname{tr}(\alpha_R(X))=\operatorname{tr}(X),\quad
\det(\alpha_R(X))=\det(X).
\]

It preserves the Frobenius norm

\[
\|X\|_F=\sqrt{\operatorname{tr}(X^\dagger X)}.
\]

These are standard consequences of unitary similarity, not newly discovered SABNAM invariants.

## 6. What Step 2 establishes

**P2.1 — Model choice:** use \(M_2(\mathbb C)\) as the internal algebra for the first geometric–algebraic reference model.

**P2.2 — Spatial action:** let a pose \(T=(R,p)\) act by \(\rho(T)=\alpha_R\).

The state is

\[
\mathsf X=(T,X)\in SE(3)\times M_2(\mathbb C).
\]

In Pauli coordinates, orientation acts by \((a,w)\mapsto(a,Rw)\).

## 7. Limitations and non-claims

- \(M_2(\mathbb C)\), the Pauli basis, the double cover \(SU(2)\to SO(3)\), and unitary conjugation are established mathematics.
- This is not claimed as an original SABNAM algebra or theorem.
- The action is a representation/covariance rule, not a time-evolution equation.
- No oloid rolling or no-slip constraint has yet been coupled to the internal state.
- The preserved quantities above follow from standard unitary conjugation.
- No cryptographic hardness or quantum resistance follows from this construction.

## 8. Verification checklist

1. Verify the convention for the \(SU(2)\to SO(3)\) map and Pauli action.
2. Prove the group-action identities from the double-cover homomorphism.
3. Test independence from the lift sign \(U_R\mapsto -U_R\).
4. Test composition \(\alpha_{R_1R_2}(X)=\alpha_{R_1}(\alpha_{R_2}(X))\).
5. Test preservation of products, adjoints, trace, determinant and Frobenius norm.
6. Compare with representation theory and geometric mechanics.
7. Decide whether this is the best baseline for the research question.

## 9. Step 2 outcome and hand-off

The general Step 1 internal vector space is specialized to

\[
\mathcal A=M_2(\mathbb C)\cong\mathbb C^4.
\]

The working state space is

\[
\boxed{\mathcal M_{\mathrm{alg}}=SE(3)\times M_2(\mathbb C),\quad
\dim_{\mathbb R}=14.}
\]

The orientation action is specified. Step 3 may investigate time-dependent pose \(T(t)\), internal state \(X(t)\), the derivative of the orientation action, and whether additional coupled dynamics or nontrivial properties can be established. No new SABNAM algebra or theorem is claimed.

## References for established mathematics

1. B. C. Hall, *Lie Groups, Lie Algebras, and Representations: An Elementary Introduction*, 2nd ed., Springer, 2015.
2. Standard linear algebra references for matrix algebras, unitary similarity, trace, determinant and matrix norms.
3. Standard references on Pauli matrices and the double cover \(SU(2)\to SO(3)\).
4. H. Dirnböck and H. Stachel, “The Development of the Oloid,” *Journal for Geometry and Graphics* (1997), for the reference oloid geometry.


## 10. Step 3 hand-off

Step 3 defines the time-dependent lift \(U(t)\), co-moving state \(Y=U^\dagger XU\), transport identity \(\dot X-[\dot U U^\dagger,X]=U\dot YU^\dagger\), and baseline choice \(\dot Y=0\). The resulting commutator equation, its inverse and standard invariants are documented in [Step 3 — Dynamics, Reversibility and Invariant Audit](MATHEMATICAL_STEP_3_DYNAMICS_REVERSIBILITY_INVARIANTS.md). These are standard consequences of the Step 2 representation, not novel claims.
