# SABNAM — Worked Examples, Operation and Intended Use

**Document ID:** SABNAM-GUIDE-01  
**Date:** 2026-12-05  
**Status:** Explanatory guide to the current reference construction  
**Author:** Md Safarujjaman

## 1. What problem is SABNAM trying to study?

SABNAM asks whether spatial motion and an internal algebraic state can be described together in a precise mathematical model.

The geometric part describes where a rigid body is and how it is oriented. The internal part stores mathematical data associated with that body. A transformation rule specifies how that data changes when the body moves.

The oloid is the chosen geometric reference because its shape and rolling contact are richer than those of a sphere or a cylinder. The project is not trying to rediscover the oloid. It is investigating whether the oloid's contact geometry can motivate a useful coupling to an internal state.

The current equations form a reference model. They make the question precise enough to test, but they do not yet constitute a new mathematical theory.

## 2. The three layers

### Layer A — Spatial configuration

A pose is \(T=(R,p)\), where \(R\in SO(3)\) is orientation and \(p\in\mathbb R^3\) is translation. A body point \(b\) appears in world coordinates at

\[
x=Rb+p.
\]

The reference oloid is a fixed rigid shape. Its pose changes, but its shape does not deform.

### Layer B — Internal algebra

The reference internal state is a complex \(2\times2\) matrix:

\[
X=\begin{pmatrix}a&b\\c&d\end{pmatrix}.
\]

It can also be expressed in the Pauli basis:

\[
X=a_0I_2+w_1\sigma_1+w_2\sigma_2+w_3\sigma_3.
\]

The four complex coefficients provide the same information as the four complex entries. This is a coordinate description of the standard matrix algebra, not a new algebra.

### Layer C — Transformation

A rotation of the body is lifted to a unitary matrix \(U\in SU(2)\). The internal state transforms by

\[
X_{\mathrm{new}}=UX_{\mathrm{old}}U^\dagger.
\]

This rule is called unitary conjugation. It is compatible with matrix addition and multiplication and preserves the spectrum. In the Pauli coordinates, it rotates the vector \(w\).

## 3. Worked example A — The complex-plane reference flow

The implemented Python baseline uses

\[
\dot z=i\omega z,
\qquad
z(t)=z(0)e^{i\omega t}.
\]

Choose the initial complex value

\[
z(0)=3+4i,
\]

angular velocity \(\omega=2\) radians per second, and elapsed time \(t=0.25\) seconds.

The rotation angle is

\[
\theta=\omega t=0.5\text{ radians}.
\]

Therefore

\[
z(t)=(3+4i)(\cos0.5+i\sin0.5)
\]

and numerically

\[
z(t)\approx0.7150+4.9486i.
\]

The initial magnitude is

\[
|z(0)|=\sqrt{3^2+4^2}=5.
\]

The evolved magnitude is also 5, up to floating-point rounding. Applying the inverse rotation, which uses angle \(-0.5\), returns approximately \(3+4i\).

**What this example demonstrates:** a continuous transformation can be computed in closed form, preserve a known quantity, and be reversed when its parameters are known.

**What it does not demonstrate:** a new equation, a difficult inverse problem, a physical oloid simulation, or a cryptographic security property. This is standard complex rotation and is included as a software reference test.

## 4. Worked example B — Matrix transport under a prescribed rotation

Consider a body whose orientation rotates about the vertical axis at constant angular speed \(\omega=2\) radians per second. Over \(0.25\) seconds, its orientation changes by \(\theta=0.5\) radians.

With the standard Pauli convention, the SU(2) lift is

\[
U=
\begin{pmatrix}
e^{-i\theta/2}&0\\
0&e^{i\theta/2}
\end{pmatrix}.
\]

Choose the initial internal matrix

\[
X_0=\sigma_1=
\begin{pmatrix}0&1\\1&0\end{pmatrix}.
\]

The transported matrix is

\[
X_1=UX_0U^\dagger
=\cos\theta\,\sigma_1+\sin\theta\,\sigma_2.
\]

For \(\theta=0.5\),

\[
X_1\approx
\begin{pmatrix}
0&0.8776-0.4794i\\
0.8776+0.4794i&0
\end{pmatrix}.
\]

Applying \(U^\dagger\) on the left and \(U\) on the right recovers \(X_0\).

The trace, determinant and eigenvalues are unchanged. In this example, the eigenvalues remain \(+1\) and \(-1\).

**What this example demonstrates:** the internal matrix co-rotates with a prescribed spatial orientation, and the transformation has an explicit inverse.

**What it does not demonstrate:** that the oloid itself follows this constant-speed path. A physical rolling path must be obtained from the body's contact geometry and mechanical assumptions. The equation is a standard unitary-conjugation flow, also a special case of an isospectral commutator flow.

## 5. Worked example C — What no-slip means for a rolling body

Let the supporting plane be fixed, with unit normal \(n\). A body point \(b\) has world position

\[
x_b(t)=R(t)b+p(t).
\]

Under the spatial-twist convention, its instantaneous velocity is

\[
\dot x_b=\omega_s\times x_b+v_s.
\]

For ideal no-slip rolling, every material point that is instantaneously in contact with the plane must have zero velocity relative to the plane:

\[
v_s+\omega_s\times(Rb+p)=0,
\qquad b\in C_t.
\]

Here \(C_t\) is the actual contact set in body coordinates. Non-penetration and contact determine that set from the shape and pose.

This equation is a general rigid-body kinematic condition. It is not enough on its own to determine the motion. A complete physical prediction also requires the correct contact geometry, initial conditions, mass distribution, forces, gravity, and a consistent mechanical model.

For the oloid, published work already analyzes horizontal-plane rolling and its no-slip constraints. SABNAM must reproduce that known model before attempting a new coupling.

## 6. What the current model is useful for

At this stage, the reference construction can support:

- learning and checking how rigid-body pose and internal matrix data can be represented together;
- deriving and testing coordinate conventions for rotations;
- verifying inverse transport along a known path;
- checking standard invariants under unitary conjugation;
- building a future numerical framework once the physical rolling path is properly specified;
- identifying limitations that a future model would need to address.

These are research and educational uses, not claims of a validated new application.

## 7. What is not implemented yet

The current Python package implements only the scalar complex-rotation reference flow. It does not yet implement the matrix example, the \(SE(3)\) pose evolution, the oloid contact set, or a rolling solver.

The equations for matrix transport are documented mathematically but are not yet exposed as tested software APIs. The worked matrix example above is an analytic derivation, not a report of a package execution.

## 8. The next meaningful research question

The reference matrix action depends only on orientation. It does not use the oloid's actual contact curve, contact point, translation, or no-slip geometry to drive the internal state. Its closed-loop matrix transport is trivial because the two possible SU(2) lifts differ only by a sign, which disappears under conjugation.

The next research question is therefore:

**Can the oloid's exact contact geometry define a principled internal-state transport that has a mathematically meaningful property not reducible to standard rigid-body kinematics, group representations, or known matrix flows?**

A candidate must be derived from explicit geometric or physical assumptions, compared with prior work, and proved or refuted. No arbitrary coupling term should be introduced merely to make the equation look new.

## 9. Reading order

1. Read the repository README for the project overview and status.
2. Read Step 1 for the reference body and state space.
3. Read Step 2 for the matrix algebra and rotation action.
4. Read Step 3 for the time-dependent transport and invariant proof.
5. Read the literature and novelty audit before proposing a new law.
6. Use the research notebook to record assumptions, failed ideas, experiments and proofs.

## 10. Final interpretation

SABNAM currently provides a structured way to ask a research question. It has a precise reference state, a standard internal algebra, and a reversible transport rule for prescribed orientation paths. The value of the project will depend on whether the next phase discovers and proves something that the established theories do not already provide.
