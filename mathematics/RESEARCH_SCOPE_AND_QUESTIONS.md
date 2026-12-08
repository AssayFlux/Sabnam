# Research scope and core questions

**Working title:** SABNAM Hybrid Path Classification Theorem  
**Programme expansion:** Spatial Algebra and Bidirectional Nonlinear Analytical Mechanics  
**Author:** Md Safarujjaman  
**Dedication:** Sabnam Sultana  
**Status:** Research problem; Theorem IV is not proved.

## 1. Objective

Determine the path components of the space of prescribed-control, no-slip hybrid contact paths for the oloid support model, with both complete endpoint poses fixed in \(SE(3)\).

The research is not to prove \(\mathbb Z_2\) at all costs. It is to determine the correct classification, including any additional invariants caused by segment-flow intervals, switching rules, regularity, or translation holonomy.

## 2. Mathematical object

For unit radius, let
\[
C_1=\{(x,y,0):x^2+(y+\tfrac12)^2=1\},\qquad
C_2=\{(0,y,z):(y-\tfrac12)^2+z^2=1\},
\]
and \(B=\operatorname{conv}(C_1\cup C_2)\). For radius \(r>0\), let \(B_r=rB\).

Fix a unit world support normal \(n\). A pose is \(g=(R,p)\in SE(3)\), with body-to-world rotation \(R\), and \(q=R^Tn\). Define the lower support function
\[
h^-_{B_r}(q)=\min_{b\in B_r}q\cdot b.
\]
The unrestricted contact-pose set is
\[
\mathcal C_n=\{(R,p):n\cdot p+h^-_{B_r}(R^Tn)=0\}.
\]
For each \(R\), the contact equation fixes the normal component of \(p\), leaving two tangential translation coordinates free. Thus, as an ordinary topological space,
\[
\mathcal C_n\cong SO(3)\times\mathbb R^2.
\]
This ordinary contact-pose manifold is not the constrained no-slip trajectory space.

## 3. Mode structure

Write \(q=(x,y,z)\),
\[
A=\sqrt{x^2+y^2},\qquad B_*=\sqrt{y^2+z^2},
\]
\[
m_1=-\frac y2-A,\qquad m_2=\frac y2-B_*,
\qquad \Delta=m_1-m_2=B_*-A-y.
\]
The strict regions \(\Delta<0\) and \(\Delta>0\) have distinct active point-support branches. On the tie set \(\Sigma=\{\Delta=0\}\), the exposed support face is the segment joining the two active minimizers, subject to the separately audited degeneracy cases.

On a strict point mode with active body point \(b_i(q)\), use the spatial convention
\[
\dot R=\widehat{\omega_s}R,\qquad
\dot p=-\omega_s\times Rb_i(q).
\]
On a segment mode, let \(d=b_2-b_1\) be the unit-radius segment vector. Simultaneous no-slip at both endpoints gives
\[
\omega_s\times R(rd)=0,\qquad
\omega_s=\kappa(t)R(rd),\qquad
\dot p=-\omega_s\times R(rb_1).
\]
The scalar \(\kappa\) is a prescribed kinematic control, not a force law or friction-selection rule.

## 4. Chosen Theorem IV path space

The active Theorem IV target is no longer left as an undefined symbol. It is the finite-schedule, globally \(C^1\) path space
\[
\mathcal P^{\mathrm{fin},C^1}_{\mathrm{hyb}}(g_0,g_1),
\]
with:
- strict point intervals and positive-duration segment intervals;
- finitely many mode intervals for each path;
- the segment instantaneous no-slip constraint at every tie time;
- exact contact with the fixed support plane;
- complete \(SE(3)\) endpoints fixed throughout a homotopy; and
- the uniform \(C^0\) topology on pose paths.

The complete formal definition and the proof gates are in research/theorem/FULL_HYBRID_PATH_SPACE_AND_CLASSIFICATION_GATE_2026-12-08.md. This is one carefully selected class. It does not include velocity-corner paths, infinitely accumulating switches, or every possible hybrid Skorohod convention.

## 5. Necessary invariant and candidate classification

For any fixed reference orientation path between \(R_0\) and \(R_1\), concatenate an admissible orientation path with the reverse reference path. Its class in
\[
\pi_1(SO(3))\cong\mathbb Z_2
\]
is invariant under every fixed-endpoint hybrid homotopy in the chosen path space. The proof is recorded in the path-space audit.

This is only a necessary invariant. Positive-duration segment intervals are now removable by a fixed-endpoint normal push-off homotopy; arbitrary-base translation correction and representation of both parities when the space is nonempty are proved. A conditional translation-lift continuity lemma is also proved for jointly continuous tie-compatible velocity families. The candidate that parity is complete, giving exactly two components, remains a conjecture. Equal-parity injectivity remains unresolved.

## 6. Final research questions

**RQ1 — Segment-interval removal.** Can arbitrary positive-duration segment-flow intervals be removed by a fixed-endpoint admissible homotopy?

**RQ2 — Translation lift.** Does the point-mode translation lift vary continuously as a path approaches a segment interval, and can this be proved uniformly over a homotopy?

**RQ3 — Endpoint correction.** Can exact local point-mode rectangle holonomies correct every translation discrepancy at arbitrary endpoint orientations?

**RQ4 — Completeness.** Is relative orientation parity sufficient for hybrid path homotopy, or do segment-flow phase, schedule, or translation effects give additional components?

**RQ5 — Representation.** Are both relative orientation parities represented for every nonempty complete-endpoint path space?

**RQ6 — Regularity sensitivity.** Does the classification change for velocity-corner paths, infinitely many switches, or other path-space topologies?

**RQ7 — Generalization.** Which hypotheses on a stratified convex support body guarantee the same classification, and which conclusions are special to the oloid?

## 7. Primary theorem target

> **SABNAM Hybrid Path Classification Theorem IV (proposed).** Give necessary and sufficient conditions for two admissible finite-schedule hybrid no-slip paths in the declared path space to be homotopic while their complete \(SE(3)\) endpoints remain fixed.

A two-component \(\mathbb Z_2\) classification is a conjectural possible answer, not part of the theorem's definition.

## 8. Falsification programme

Before attempting a completeness proof, search for pairs of paths with:
- equal complete \(SE(3)\) endpoints and equal orientation parity but distinct hybrid path components;
- equal complete endpoints but different orientation parity;
- the same orientation lift but incompatible translation holonomy;
- positive-duration segment circuits that cannot be removed by admissible homotopy;
- junctions that exist piecewise \(C^1\) but not globally \(C^1\);
- Zeno or grazing sequences that obstruct compactness or homotopy extension.

A single rigorously verified counterexample disproves the proposed two-component conjecture for the stated class and may reveal the correct finer invariant.
