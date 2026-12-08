# SABNAM mathematical architecture

This document defines the dependency order for the mathematical work. It is an architecture map, not a substitute for proofs in the theorem research records.

## 1. Geometric body and support

The reference oloid is the convex hull of two congruent circles in perpendicular planes. For a fixed unit support normal \(n\) and orientation \(R\), the body-frame support direction is \(q=R^Tn\). The minimum support value determines the support plane and exposed face.

The active face may be a point or, on the tie set, a segment. Degenerate projected radii must be handled directly rather than by division by zero.

## 2. Pose and twist

A pose is \(T=(R,p)\in SE(3)\). Under the spatial convention used in the repository,
\[
\dot R=\widehat{\omega_s}R,\qquad
\dot p=\omega_s\times p+v_s.
\]
For a body-fixed contact point \(b\), its world position is \(x=p+Rb\). No slip at that point is \(v_s+\omega_s\times x=0\), equivalently
\[
\dot p=-\omega_s\times Rb.
\]

Spatial and body twists are different coordinates and are related by the adjoint action. Their symbols and frames must always be explicit.

## 3. Segment contact

For distinct world endpoints \(x_0,x_1\), no slip at both endpoints gives
\[
\omega_s\times(x_1-x_0)=0,\qquad
v_s=-\omega_s\times x_0.
\]
This is an instantaneous kinematic compatibility statement. A positive-duration segment interval must also remain on the support tie stratum.

## 4. Distinct model layers

- Reduced Lagrangian models depend on a declared mass distribution.
- Supplied-wrench Newton–Euler evaluation computes acceleration from a specified wrench.
- Regularized finite-site contact is a locally Lipschitz ODE only under its exact regularization assumptions.
- The finite-contact impact solver is a separate frictionless complementarity model.
- SU(2) conjugation is standard representation theory.
- The rolling translational one-form is a separate kinematic construction on a smooth point-contact chart.

No theorem transfers between these models without explicit hypotheses and proof.

## 5. Evidence dependency

\`\`\`mermaid
flowchart TD
  A[Definitions and conventions] --> B[Derivations]
  B --> C[Independent verification]
  C --> D[Implementation correspondence]
  D --> E[Adversarial tests]
  E --> F[Reproducible computation]
  F --> G[External mathematical review]
  G --> H[Claim or theorem acceptance]
\`\`\`

A test does not replace a proof. Numerical agreement does not establish novelty. External review is distinct from internal checking.
