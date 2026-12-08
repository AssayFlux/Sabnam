# Full hybrid path space: definition, candidate invariant and proof gate

**Series:** SABNAM Hybrid Path Classification Theorem IV  
**Author:** Md Safarujjaman  
**Dedication:** Sabnam Sultana (SABNAM)  
**Date:** 2026-12-08  
**Status:** Path space formally specified for a finite-schedule \(C^1\) model; orientation-parity invariance proved; completeness of the proposed classification remains open.

## 1. Purpose and scope

Theorem III concerns one particular pair of strict point-mode loops. It does not classify paths that contain positive-duration segment-contact intervals. This document fixes a precise admissible path space in which that missing case can be studied.

The definition below is a deliberate mathematical convention, not a claim that every possible physical or nonsmooth rolling trajectory is included. In particular, it excludes velocity-corner paths and schedules with infinitely many mode switches. Those require separate theorems.

## 2. Fixed geometric model

Let \(r>0\) and let the body be the convex hull of the two perpendicular generating circles
\[
C_{1,r}=\{(x,y,0):x^2+(y+r/2)^2=r^2\},\qquad
C_{2,r}=\{(0,y,z):(y-r/2)^2+z^2=r^2\},
\]
\[
\mathcal B_r=\operatorname{conv}(C_{1,r}\cup C_{2,r}).
\]

Fix a world support plane \(n\cdot x=0\), with \(\|n\|=1\). A pose is \(g=(R,p)\in SE(3)\), with \(R\in SO(3)\), and the body support direction is
\[
q=R^Tn=(x,y,z)\in S^2.
\]
For unit radius define
\[
A=(x^2+y^2)^{1/2},\quad B=(y^2+z^2)^{1/2},\quad
\Delta(q)=B-A-y.
\]
The support mode is \(C_1\) when \(\Delta<0\), \(C_2\) when \(\Delta>0\), and the joining segment when \(\Delta=0\).

For \(A,B>0\), the unit-radius support points are
\[
b_1=(-x/A,-1/2-y/A,0),\qquad
b_2=(0,1/2-y/B,-z/B),
\]
and \(d=b_2-b_1\). At radius \(r\), write \(b_{i,r}=rb_i\), \(d_r=rd\). On the tie set, \(d\cdot q=0\) and \(\|d\|=\sqrt3\). Degenerate projection cases are interpreted using the unique active support point, as proved in Theorem I.

The lower support function is \(h^-_{\mathcal B_r}(q)=\min_{b\in\mathcal B_r}q\cdot b\). Exact contact with the plane is
\[
n\cdot p+h^-_{\mathcal B_r}(R^Tn)=0.
\]

## 3. Admissible finite-schedule paths

Fix complete endpoint poses \(g_0=(R_0,p_0)\) and \(g_1=(R_1,p_1)\). An admissible path is a \(C^1\) map
\[
g(t)=(R(t),p(t)):[0,1]\to SE(3)
\]
satisfying all of the following.

### 3.1 Finite mode schedule

There is a finite partition
\[
0=t_0<t_1<\cdots<t_N=1
\]
such that each open interval \((t_{j-1},t_j)\) is either:

- a strict point interval, on which \(\Delta(q(t))<0\) throughout or \(\Delta(q(t))>0\) throughout; or
- a segment interval, on which \(\Delta(q(t))=0\) throughout.

An isolated tie instant may occur at a partition endpoint. The number \(N\) is finite for each path but is not fixed uniformly across the path space. This admits positive-duration segment-flow arcs and finitely many point/segment switches. It excludes infinitely accumulating switches and Cantor-type tie sets.

### 3.2 Spatial twist and point-mode no-slip

Use the spatial angular velocity convention
\[
\dot R=\widehat{\omega_s}R.
\]
On a strict point interval, with active support point \(b_{i,r}(q)\),
\[
\dot p=-\omega_s\times Rb_{i,r}(q).
\]
This is a prescribed-control kinematic constraint: it does not determine \(\omega_s\), and it is not a force law.

### 3.3 Segment-mode no-slip

On every segment interval, no-slip at both segment endpoints is equivalent to
\[
\omega_s\times Rd_r(q)=0,\qquad
\dot p=-\omega_s\times Rb_{1,r}(q).
\]
Equivalently, \(\omega_s=\kappa(t)Rd_r(q)\) for a scalar control \(\kappa(t)\). The translation equation is independent of which endpoint is selected because the cross product with \(Rd_r\) vanishes.

The support direction therefore obeys
\[
\dot q=-\kappa(t)r\,d(q)\times q
\]
on a segment interval. A positive-duration segment interval is not an arbitrary curve in the tie set: it is a scalar reparameterization of the derived tie-stratum flow.

### 3.4 Junction rule

The pose is globally \(C^1\). At every time \(t\) with \(\Delta(q(t))=0\), including an isolated tie instant, impose the segment instantaneous constraint
\[
\omega_s(t)\times Rd_r(q(t))=0,\qquad
\dot p(t)=-\omega_s(t)\times Rb_{1,r}(q(t)).
\]
Thus transversal point-to-point crossings with nonzero tie-normal velocity are not admitted as \(C^1\) paths. Isolated tie instants can be made admissible by tie-stopping reparameterization, as in the Theorem III audit. This convention is intentionally stricter than a piecewise-\(C^1\) convention allowing velocity corners.

### 3.5 Endpoints

The complete endpoint conditions are
\[
g(0)=g_0,\qquad g(1)=g_1
\]
as equalities in \(SE(3)\). Matching only orientation, contact point, or spinor lift is insufficient.

## 4. Topology on the path space

Denote this space by
\[
\mathcal P^{\mathrm{fin},C^1}_{\mathrm{hyb}}(g_0,g_1).
\]
Each member is \(C^1\), but the path space is equipped with the uniform \(C^0\) (compact-open) topology on pose paths:
\[
d_0(g,\widetilde g)=
\sup_{t\in[0,1]}
\big(\|R(t)-\widetilde R(t)\|_F+\|p(t)-\widetilde p(t)\|\big).
\]
A homotopy is a continuous map \(s\mapsto g_s\) in this topology, every slice of which is an admissible finite-schedule \(C^1\) path with the same complete endpoints.

This choice is explicit. It does not silently identify the \(C^0\), \(C^1\), \(W^{1,p}\), or hybrid Skorohod topologies. A classification in one topology need not automatically hold in another.

## 5. A rigorous necessary invariant: relative orientation parity

Fix any continuous reference path \(\bar R:[0,1]\to SO(3)\) from \(R_0\) to \(R_1\). For an admissible path \(g=(R,p)\), concatenate \(R\) with the reverse of \(\bar R\):
\[
\ell_R=R*\bar R^{-1}.
\]
This is a based loop at \(R_0\), so it determines
\[
\varepsilon(g)=[\ell_R]\in\pi_1(SO(3))\cong\mathbb Z_2.
\]

**Proposition.** \(\varepsilon\) is invariant under every fixed-endpoint homotopy in the defined hybrid path space.

**Proof.** If \(g_s=(R_s,p_s)\) is a homotopy in the path space, then \((s,t)\mapsto R_s(t)\) is a continuous homotopy of paths in \(SO(3)\), with \(R_s(0)=R_0\) and \(R_s(1)=R_1\) for all \(s\). Concatenating each path with the fixed reverse reference path gives a based homotopy of loops. Their elements of \(\pi_1(SO(3))\) are therefore equal. Since \(\pi_1(SO(3))\cong\mathbb Z_2\), the parity is unchanged. \(\square\)

This proves only that different relative orientation parities cannot be hybrid-homotopic. It does **not** prove that equal parity implies hybrid homotopy. There may be additional components inside one parity class.

## 6. Candidate classification — explicitly a conjecture

The natural candidate is
\[
\left|\pi_0\!\left(\mathcal P^{\mathrm{fin},C^1}_{\mathrm{hyb}}(g_0,g_1)\right)\right|
\stackrel{?}{=}2,
\]
provided the path space is nonempty and both relative orientation parities are represented.

This is **not Theorem IV** and is not currently proved. It is a research conjecture for the exact path space in §§2–4. It must not be quoted as a result.

## 7. What Theorem III establishes, and what it does not

Theorem III constructs one fixed-endpoint homotopy between two specific strict point-mode loops of fibre winding 1 and 3. It establishes that this particular integer winding is not invariant under the stated hybrid equivalence.

The existing Theorem III audit uses tie-stopping at isolated tie instants. That construction appears compatible with the globally \(C^1\) convention above, but the audit has not yet been formally checked line by line against every clause of this newly defined finite-schedule path space. That inclusion check is part of Gate A below.

Theorem III does not establish:
- that every pair of paths with equal relative orientation parity are homotopic;
- that a path with a positive-duration segment interval can be homotoped to a point-mode path;
- that arbitrary segment intervals can be removed while preserving the complete translation endpoint;
- that no further invariant is carried by the finite mode schedule or segment-flow phase;
- that the candidate two-component classification holds in \(C^1\), \(W^{1,p}\), or hybrid Skorohod topologies.

## 8. Required proof gates for Theorem IV

The candidate classification can be accepted only after the following lemmas are proved for the exact path space above.

### Gate A — boundary-path genericization and theorem-III inclusion

Given an admissible path containing one or more positive-duration segment intervals, construct a fixed-endpoint homotopy whose interior slices have only finitely many isolated tie instants, while preserving admissibility and continuity in the \(C^0\) path topology. The homotopy must be relative to the original boundary paths, including segment intervals at either boundary. Also verify that the existing Theorem III construction belongs to this path space.

### Gate B — continuous translation lift through segment intervals

The local continuity lemma is proved for homotopy families whose orientation and spatial angular velocity depend jointly continuously on \((s,t)\), and whose every tie-time velocity satisfies the segment constraint.

On a strict mode define
\[
\nu(R,\omega_s)=-\omega_s\times Rb_{i,r}(R^Tn),
\]
using the active support point. At a tie, define the same quantity using \(b_{1,r}\). The segment condition gives
\[
\omega_s\times R(b_{2,r}-b_{1,r})=0,
\]
so the two limiting branch values agree exactly:
\[
-\omega_s\times Rb_{1,r}
=-\omega_s\times Rb_{2,r}.
\]
The active support point is continuous up to the tie from its own strict side; at the zero-projection degeneracies the inactive circle is not selected. Therefore \(\nu\) extends continuously to the admissible tie-compatible tangent set.

For a jointly continuous admissible family \((R_s(t),\omega_s(t))\), the image of the compact parameter square is compact, so \(\nu(R_s(t),\omega_s(t))\) is uniformly continuous and bounded. Hence
\[
p_s(t)=p_0+\int_0^t\nu(R_s(u),\omega_s(u))\,du
\]
depends continuously on \((s,t)\). This proves the translation-lift continuity needed once such a regular orientation family has been constructed.

**Remaining part of Gate B:** the path-space topology is only uniform \(C^0\), and that topology alone does not control angular velocities. A genericizing homotopy with the required joint velocity continuity must still be constructed for arbitrary boundary paths containing positive-duration segment intervals. The lemma above does not assert continuity for every abstract \(C^0\)-continuous family.

### Gate C — endpoint-translation correction at an arbitrary base pose

**Lemma (arbitrary-base translation correction).** Under the audited strict-chart rectangle-holonomy calculation, every vector \(v\in n^\perp\) is the exact translation displacement of a no-slip contact loop based at any prescribed orientation \(R_b\), while the loop returns to \(R_b\).

**Proof.** Choose a fixed rotation \(Q\in SO(3)\) with \(Qe_3=n\), and put \(R_*=QS\), where \(S(x,y,z)=(z,-y,x)\). Then \(R_*^Tn=e_1\), a strict support direction with the audited local point-mode rectangle chart. The two independent rectangle holonomy vectors in that chart span \(n^\perp\); signed widths and finite subdivision realize any prescribed vector exactly while keeping every rectangle inside the strict chart.

Choose a smooth orientation connector from \(R_b\) to \(R_*\) whose interior meets the tie hypersurface transversely at finitely many times. Reparameterize it to stop at each tie time and at both endpoints. Its point-mode no-slip lift is an admissible contact path. Follow it by the local rectangle loop realizing \(v\), then follow the exact reverse of the connector. The no-slip translation differential depends on orientation and angular velocity, not on the current value of \(p\); reversing the connector therefore cancels its translation displacement exactly. The rectangle loop returns the orientation to \(R_*\) and contributes exactly \(v\). The concatenated loop is based at \(R_b\), has zero net orientation change, and has net translation \(v\). The endpoint pauses make the concatenation globally \(C^1\), and \(v\in n^\perp\) preserves the contact equation. \(\square\)

Thus Gate C is closed for the declared model. This lemma does not by itself close Gate D: the orientation genericization and translation lift still have to be assembled into a homotopy for arbitrary admissible paths.

### Gate D — injectivity

Combine Gates A–C with a based orientation homotopy to prove that any two admissible paths with the same relative orientation parity are connected by an admissible fixed-endpoint homotopy.

### Gate E — both parity classes

Show that whenever the path space is nonempty, both relative orientation parities are represented for the same complete endpoint poses, or state and prove the exact endpoint-dependent alternative if that fails.

### Gate F — topology sensitivity

Compare the result in the chosen \(C^0\) topology with \(C^1\), \(W^{1,p}\), and an explicitly defined hybrid trajectory topology. Do not transfer a theorem between topologies without proof.

## 9. Current disposition

| Item | Status |
|---|---|
| Exact finite-schedule hybrid path space | Defined in this document |
| Complete \(SE(3)\) endpoint condition | Fixed explicitly |
| Positive-duration segment intervals | Included |
| Junction regularity | Global \(C^1\), with instantaneous segment constraint at every tie time |
| Path-space topology | Uniform \(C^0\) topology, explicitly chosen |
| Relative \(SO(3)\) parity invariant | Proved |
| Conditional translation-lift continuity for jointly continuous velocity families | Proved |
| Arbitrary-base exact translation correction | Proved by connector-conjugation |
| Theorem III inclusion in this stricter class | Requires explicit verification |
| Genericization of arbitrary positive-duration segment intervals | Open |
| Continuity for arbitrary \(C^0\)-continuous homotopies | Not claimed; velocity control is absent |
| Completeness of parity | Open |
| Exact number of path components | Open |

**Conclusion.** The main ambiguity that previously blocked Theorem IV—the meaning of “full admissible hybrid path space”—has been replaced by a precise finite-schedule \(C^1\) definition and a specified topology. A necessary \(\mathbb Z_2\) orientation invariant is proved. The proposed two-component classification remains a conjecture. Gate C is now proved by conjugating the known strict-chart translation loops with an admissible connector; the conditional continuity lemma in Gate B is also proved. Gates A, D, and E remain essential, and the construction must still be reconciled with the chosen path-space topology. This is a substantive narrowing of the problem, not a claim that the global theorem is finished.

## 10. Literature boundary

The ordinary oloid and its conventional rolling motion are established. In particular, Dirnböck–Stachel (1997) analyze oloid development and rolling, while Kuleshov–Hubbard–Peterson–Gede (2011) analyze horizontal-plane oloid motion and describe its conventional no-slip constraints as integrable/essentially holonomic. General horizontal path-space homotopy, admissible path families, and hybrid trajectory topologies also have prior literature.

The present theorem target is therefore limited to the exact finite-schedule support-stratified path space defined here. Boarotto–Lerario (2017) prove strong homotopy results for horizontal paths tangent to smooth distributions (and related affine control systems) in \(W^{1,p}\) topologies. The SABNAM admissible velocity set has rank three on strict point strata but rank one on the segment stratum, whose support directions form a lower-dimensional tie set. Their theorem is therefore not automatically applicable as a constant-rank horizontal-distribution result; a precise comparison with their affine-system hypotheses is still required. Lawson–Kizil (2017) provide a broad axiomatic framework for admissible path families and remain a direct conceptual comparison. These observations identify comparison obligations; they do not establish a novelty gap. Also compare Collins (2005), Davoren–Epstein (2008), and geometric hybrid-control literature. See the existing literature and novelty audit for the bibliography and prior-art boundary.
