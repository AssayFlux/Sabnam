# Research scope and core questions

**Working title:** Md Safarujjaman–SABNAM Hybrid Path Classification Theorem  
**Subtitle:** Endpoint-preserving homotopy of hybrid contact paths in an oloid support model  
**Status:** Research problem; global theorem not proved.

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

## 4. Required path-space definition

The notation \(\mathcal P_{\mathrm{hyb}}(g_0,g_1)\) is provisional until the topology and admissibility conventions are fixed completely. A final definition must specify:

1. The pose regularity and whether paths are absolutely continuous, piecewise \(C^1\), or globally \(C^1\).
2. Whether the number of switches is finite, locally finite, or may be infinite (including possible Zeno accumulation).
3. Whether tie points may be isolated, traversed for positive time, or both.
4. The exact matching conditions for pose and one-sided twists at each junction.
5. The allowed sign and regularity of \(\kappa\) on segment intervals.
6. The topology on paths and controls (for example a suitable \(W^{1,p}\), uniform, or hybrid Skorohod topology), and why homotopies are continuous in that topology.
7. Whether homotopies preserve the mode schedule, may create/cancel switches, and may pass through degenerate contact configurations.
8. Whether the complete pose endpoints are fixed pointwise for every homotopy parameter.

The final theorem must choose one class and state it in the theorem hypotheses. Results for different classes must be separate.

## 5. Central classification problem

For a fully specified admissible path space, determine
\[
\pi_0\big(\mathcal P_{\mathrm{hyb}}(g_0,g_1)\big).
\]
Here \(\pi_0\) denotes path components of the chosen topological path space, not merely the fundamental group of the unrestricted contact-pose manifold.

The continuous lift of the orientation path through \(SU(2)\to SO(3)\), with its initial lift fixed, gives a terminal sheet sign. This sign is invariant under a homotopy that fixes the orientation endpoints. It is a necessary invariant for ordinary orientation-path homotopy. It is not yet proved to be a complete invariant for the constrained hybrid path space.

## 6. Final research questions

**RQ1 — Path-space foundations.** What is the correct topology and precise admissibility definition for the fixed-\(SE(3)\)-endpoint hybrid no-slip path space?

**RQ2 — Contact stratification.** What are all exposed support faces of the oloid model, including degenerate directions, and what are the exact kinematic distributions or admissible velocity sets on each stratum?

**RQ3 — Junction theory.** What are necessary and sufficient conditions for point-to-segment, segment-to-point, and same-stratum junctions under piecewise-\(C^1\), absolutely continuous, and globally-\(C^1\) conventions?

**RQ4 — Segment dynamics as kinematics.** What are all segment-stratum orbits and their complete \(SE(3)\) holonomies, including reversals, repeated circuits and radius scaling?

**RQ5 — Endpoint-preserving classification.** What is \(\pi_0(\mathcal P_{\mathrm{hyb}}(g_0,g_1))\)? Is the \(SU(2)\) terminal sheet sign complete, or do hybrid/translation invariants refine it?

**RQ6 — Regularity sensitivity.** Does the classification change when isolated tie instants are allowed versus positive-duration segment intervals, or when velocity corners are forbidden?

**RQ7 — Generalization.** Which hypotheses on a stratified convex support body guarantee the same classification, and which conclusions are special to the oloid?

## 7. Primary theorem target

The intended theorem, once the path space has been defined, is:

> **Md Safarujjaman–SABNAM Hybrid Path Classification Theorem (proposed).** Give necessary and sufficient conditions for two admissible hybrid no-slip paths with the same complete \(SE(3)\) endpoints to be homotopic through admissible paths, under the explicitly stated topology, switching and regularity rules.

A \(\mathbb Z_2\) classification is a conjectural possible answer, not part of the theorem's definition.

## 8. Falsification programme

Before attempting a completeness proof, search for pairs of paths with:
- equal complete \(SE(3)\) endpoints and equal spinor parity but distinct hybrid path components;
- equal complete endpoints but different spinor parity;
- the same orientation lift but incompatible translation holonomy;
- positive-duration segment circuits that cannot be removed by admissible homotopy;
- junctions that exist piecewise \(C^1\) but not globally \(C^1\);
- Zeno or grazing sequences that obstruct compactness or homotopy extension.

A single rigorously verified counterexample disproves the proposed \(\mathbb Z_2\)-completeness conjecture for the stated class and may reveal the correct finer invariant.
