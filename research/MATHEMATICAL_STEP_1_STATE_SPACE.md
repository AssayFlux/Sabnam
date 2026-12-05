# SABNAM Step 1 — Mathematical State Space

**Document ID:** SABNAM-MATH-STEP-01  
**Version:** 1.0  
**Date:** 2026-12-05  
**Status:** Formal proposed definition; not a novelty claim  
**Scope:** Define the instantaneous state on which later SABNAM operations and dynamics may be built.

## 1. Purpose and boundary

Step 1 defines what a SABNAM state contains and the mathematical space in which it lives. It does **not** define an evolution equation, a new algebra, a conserved quantity, or a cryptographic problem. Those belong to later steps.

The initial model separates:

1. the pose of a fixed spatial body, inspired by the oloid; and
2. an internal complex-valued state.

This separation is a modelling choice. The product construction below uses standard geometry and linear algebra. Its use here is a proposed SABNAM framework, not a claim that the product space itself is new.

## 2. Reference body: unit oloid

Let the ambient body-coordinate space be Euclidean three-space, \(\mathbb R^3\), with coordinates \((x,y,z)\). For unit radius, define two circles:

\[
\begin{aligned}
C_1 &= \{(x,y,z)\in\mathbb R^3:
x^2+(y+\tfrac12)^2=1,\ z=0\},\\
C_2 &= \{(x,y,z)\in\mathbb R^3:
x=0,\ (y-\tfrac12)^2+z^2=1\}.
\end{aligned}
\]

The first circle lies in the plane \(z=0\); the second lies in the plane \(x=0\). Their planes are perpendicular. Their centres are separated by one unit, so each circle passes through the centre of the other.

Define the reference solid as the convex hull

\[
B=\operatorname{conv}(C_1\cup C_2)\subset\mathbb R^3.
\]

For radius \(r>0\), the scaled construction is obtained by replacing each \(1\) on the right-hand side of the circle equations by \(r^2\), and each offset \(\tfrac12\) by \(\tfrac r2\). The unit model is used for notation unless a scale is needed.

**Status:** The oloid construction is established geometry used as a reference object. It is not a SABNAM invention. The chosen coordinates are a convention; rotations or translations of the body-coordinate frame describe the same shape.

## 3. Spatial pose space

A pose of a rigid body in three-dimensional Euclidean space consists of:

- a rotation \(R\in SO(3)\), where
  \[
  SO(3)=\{R\in\mathbb R^{3\times3}:R^TR=I_3,\ \det R=1\};
  \]
- a translation \(p\in\mathbb R^3\).

The pose space is the special Euclidean group

\[
SE(3)=SO(3)\ltimes\mathbb R^3.
\]

We write a pose as \(T=(R,p)\). A body-coordinate point \(b\in B\) is mapped to world coordinates by

\[
\boxed{\quad x_{\mathrm{world}}=Rb+p.\quad}
\]

Thus the occupied world-space body at pose \(T\) is

\[
T(B)=\{Rb+p:b\in B\}.
\]

The group composition and inverse, in this representation, are

\[
(R_1,p_1)(R_2,p_2)
=(R_1R_2,\ p_1+R_1p_2),
\]

\[
(R,p)^{-1}=(R^T,-R^Tp).
\]

These are standard rigid-motion formulas. They are included to fix conventions and make later transformations unambiguous; they are not proposed as new SABNAM operations.

The manifold \(SO(3)\) has real dimension 3, and translation contributes 3 more dimensions. Therefore

\[
\dim_{\mathbb R}SE(3)=6.
\]

## 4. Internal complex-valued state

For a fixed positive integer \(m\), choose the internal state space

\[
\mathcal A_m=\mathbb C^m.
\]

Write an internal state as

\[
z=(z_1,\ldots,z_m),\qquad z_j\in\mathbb C.
\]

At this stage, \(\mathbb C^m\) is used only as a complex vector space, with its ordinary componentwise addition and scalar multiplication. We do **not** introduce a new multiplication between internal states, a new norm, or a new algebraic law in Step 1. Those choices must be explicitly defined and tested in a later algebraic step.

Since each complex coordinate contains two real coordinates,

\[
\dim_{\mathbb R}\mathbb C^m=2m.
\]

The minimal exploratory case is \(m=1\), but keeping \(m\) explicit prevents the framework from being unnecessarily restricted to one complex coordinate. No physical interpretation is assigned to \(z\) yet.

## 5. Proposed SABNAM state space

For the fixed reference body \(B\) and a chosen internal dimension \(m\geq1\), define the candidate state space

\[
\boxed{
\mathcal M_m=SE(3)\times\mathbb C^m.
}
\]

An instantaneous state is

\[
\boxed{
\mathsf X=(T,z)=((R,p),z)\in\mathcal M_m.
}
\]

Its two projections are

\[
\pi_{\mathrm{geo}}(T,z)=T,
\qquad
\pi_{\mathrm{int}}(T,z)=z.
\]

The geometric projection specifies the body's spatial pose. The internal projection specifies the attached complex-valued data. The product state space records both without yet asserting how they influence one another.

As a real smooth manifold,

\[
\boxed{\dim_{\mathbb R}\mathcal M_m=6+2m.}
\]

In the minimal case \(m=1\), the candidate state space has real dimension 8.

**Proposed definition P1.1:** The ordered pair \((T,z)\) in \(SE(3)\times\mathbb C^m\) is called a *SABNAM candidate state* for a fixed reference body and internal dimension \(m\).

This is a definition for the research programme. It is not, by itself, a theorem or evidence of mathematical novelty.

## 6. What Step 1 does and does not establish

### Established mathematical ingredients

- The rigid pose space \(SE(3)\).
- The rotation group \(SO(3)\).
- The complex vector space \(\mathbb C^m\).
- The product-manifold dimension \(6+2m\).
- The standard action of a rigid pose on body coordinates.

### SABNAM modelling choices

- Pairing the oloid-inspired rigid pose with an internal complex-valued state.
- Treating the internal state as attached data while leaving its interpretation open.
- Using \(\mathcal M_m\) as the candidate state space for subsequent research.

### Not established in Step 1

- That this product space is novel.
- That the internal state interacts nontrivially with geometry.
- That any evolution on this space is reversible.
- That any nontrivial invariant exists.
- That the model is suitable for cryptography or quantum-resistant security.

## 7. Modelling assumptions and extensions

1. **Fixed shape:** The oloid body \(B\) is fixed. Deformation is not included.
2. **Rigid-body pose:** \(T\) records position and orientation only.
3. **No contact constraint yet:** Rolling, contact, and no-slip conditions have not been imposed. They restrict allowable motions and must be formulated separately.
4. **Configuration, not full second-order mechanical state:** \(\mathcal M_m\) is an instantaneous configuration/internal-state space. If later equations require velocities or momenta, the state must be extended, for example using a suitable tangent or phase space.
5. **No coupling yet:** The product structure does not mean the geometric and internal components are dynamically independent forever; it simply avoids assuming a coupling before defining one.
6. **Coordinate convention:** The chosen body coordinates are fixed for reproducibility. A change of body frame must be handled consistently and must not change physical conclusions.

## 8. Checks required before Step 1 can be treated as a validated model

- Verify the reference-circle construction and scaling convention against primary oloid geometry literature.
- Check that every later geometric quantity is independent of arbitrary coordinate-frame choices, or state the frame dependence explicitly.
- Confirm that any proposed rolling constraint is compatible with the chosen pose representation.
- Decide whether the intended internal state really needs \(\mathbb C^m\), or whether a different vector space or algebra is justified by the research question.
- Compare the product-state construction with established configuration spaces, fibre bundles, state-space models, and geometric mechanics before making a novelty claim.

## 9. Step 1 outcome

Step 1 provides a precise candidate domain for future mathematics:

\[
\boxed{\mathcal M_m=SE(3)\times\mathbb C^m.}
\]

This was the initial formal starting point, not the finished SABNAM theory. Step 2 subsequently specialized the internal factor to the established algebra M₂(ℂ) and defined a standard rotation action; Step 3 then derived prescribed-path transport. Those later steps are documented in their respective specifications. No new algebra or theorem is claimed.

## 10. References for the established foundations

1. H. Dirnböck and H. Stachel, “The Development of the Oloid,” *Journal for Geometry and Graphics* (1997). Reference for oloid geometry and rolling properties.
2. A. S. Kuleshov, M. Hubbard, D. L. Peterson, and G. Gede, “Motion of the Oloid-toy,” ENOC 2011. Reference for oloid motion and kinematic modelling.
3. Standard references on Lie groups and rigid-body kinematics for \(SO(3)\) and \(SE(3)\).
4. Standard references on complex vector spaces and smooth product manifolds for the algebraic and dimension statements.

The bibliography is a starting point. Full bibliographic metadata and page-level support should be verified during the literature-audit work package.


## 11. Step 2 refinement of the internal factor

Step 2 specializes the general internal vector space to \(\mathcal A=M_2(\mathbb C)\cong\mathbb C^4\). This is a four-dimensional complex vector space equipped with standard matrix addition, scalar multiplication, multiplication and conjugate transpose. The working state space is \(SE(3)\times M_2(\mathbb C)\), of real dimension 14. The orientation action is defined in [Step 2 — Internal Algebra and Spatial Action](MATHEMATICAL_STEP_2_ALGEBRA_AND_ACTION.md). This is a standard matrix-algebra construction and does not make the original Step 1 template a novelty claim.
