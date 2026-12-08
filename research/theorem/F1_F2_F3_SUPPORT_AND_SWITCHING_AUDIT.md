# F1–F3 Support Geometry, Segment Compatibility and Switching Audit

**Branch:** `Publication/Novel-Theorem/v0.1.2`  
**Source:** archived v0.1.1 mathematical reference and switching audit  
**Source blobs:** `96f8d5874504861e854c48162c36ae4d2847821a`; `4bbbde0ee1381c2295ce7dda8b7d2cbcd92c19eb`  
**Status:** exact geometric and first-order kinematic derivation under the declared oloid model; no global hybrid path classification is claimed.

## 1. Definitions

For radius (r>0), the generating circles are
[
C_1={(x,y,0):x^2+(y+r/2)^2=r^2},
quad
C_2={(0,y,z):(y-r/2)^2+z^2=r^2},
]
and (B=\operatorname{conv}(C_1\cup C_2)). Let (q=(q_x,q_y,q_z)\ne0) be a support covector. Define
[
\rho_1=\sqrt{q_x^2+q_y^2},\qquad
\rho_2=\sqrt{q_y^2+q_z^2}.
]

## 2. Support minima and exposed faces

The centre of (C_1) is ((0,-r/2,0)), and its radius-r circle lies in the (xy)-plane. Minimizing the linear functional (x\mapsto q\cdot x) over this circle gives
[
m_1(q)=-\frac r2q_y-r\rho_1.
]
Similarly, (C_2) has centre ((0,r/2,0)) in the (yz)-plane, giving
[
m_2(q)=\frac r2q_y-r\rho_2.
]
Since a linear functional on a convex hull has the same minimum as on its generating union,
[
h_B^-(q)=\min(m_1(q),m_2(q)).
]

When ρ₁ and ρ₂ are nonzero, each circle has one unique minimizer:
[
b_1=\left(-r\frac{q_x}{\rho_1},-\frac r2-r\frac{q_y}{\rho_1},0\right),
quad
b_2=\left(0,\frac r2-r\frac{q_y}{\rho_2},-r\frac{q_z}{\rho_2}\right).
]
A strict inequality (m_1<m_2) selects (b_1); (m_2<m_1) selects (b_2); equality selects the segment ([b_1,b_2]).

Degenerate projected directions do not expose a whole circle for any nonzero q. If ρ₁=0, then qx=qy=0 and qz≠0, so m₁=0 while m₂=−r|qz|<0. If ρ₂=0, then qy=qz=0 and qx≠0, so m₂=0 while m₁=−r|qx|<0. Thus the active exposed face is always a point or a segment for nonzero q.

## 3. Tie-set identities and segment length

For unit q, write (q=(x,y,z)), (A=\sqrt{x^2+y^2}), (B=\sqrt{y^2+z^2}). The tie equation (m_1=m_2) is
[
B-A=y.
]
On this set, (A,B>0): if A=0, then x=y=0 and B=1, contradicting B−A=y; if B=0, then y=z=0 and A=1, also a contradiction.

Using (x^2+y^2+z^2=1),
[
A^2+B^2=1+y^2.
]
Together with (B-A=y), this gives
[
AB=\frac12,qquad A+B=\sqrt{2+y^2}.
]

The segment vector divided by r is
[
d(q)=\frac{b_2-b_1}{r}
=\left(\frac{x}{A},1+\frac yA-\frac yB,-\frac zB\right).
]
First,
[
d\cdot q
=\frac{x^2+y^2}{A}-\frac{y^2+z^2}{B}+y
=A-B+y=0.
]
Second, since (1+y/A-y/B=1+y(B-A)/(AB)=1+2y^2),
[
\begin{aligned}
\|d\|^2
&=1-\frac{y^2}{A^2}+1-\frac{y^2}{B^2}+(1+2y^2)^2\\
&=2-y^2\frac{A^2+B^2}{A^2B^2}+1+4y^2+4y^4\\
&=2-4y^2(1+y^2)+1+4y^2+4y^4=3.
\end{aligned}
]
Therefore (b_2-b_1=rd) has constant length (\sqrt3r). This is a classical oloid identity and is not claimed as novel.

## 4. Tie stratum regularity and discriminator gradient

Define the support discriminator on the unit sphere:
[
\Delta(q)=m_1(q)-m_2(q)=r(B-A-y).
]
For the unit-radius normalized discriminator (delta=Delta/r), direct differentiation gives, on the tie set,
[
\nabla\delta
=\left(-\frac xA,\frac yB-\frac yA-1,\frac zB\right)
=-d.
]
Since (d\cdot q=0), this Euclidean gradient is already tangent to (S^2). Since (|d|=\sqrt3\ne0), zero is a regular value on the tie locus. The tie locus is therefore a smooth one-dimensional submanifold of (S^2) (with its global connectedness and four-arc parameterization requiring the separate sign-arc analysis).

For radius r, (
ablaDelta=-r d). A source that writes (
ablaDelta=-d) is using the normalized discriminator (delta=Delta/r), or unit radius. The normalization must be explicit.

## 5. Contact-direction derivative and segment tangency

For fixed world normal n and (q=R^Tn), with spatial angular velocity (omega_s) and body angular velocity (w=R^Tomega_s),
[
\dot q=-w\times q.
]
For the normalized discriminator,
[
\dotdelta=\nabla\delta\cdot\dot q
=(-d)\cdot(-w\times q)
=w\cdot(q\times d).
]
For the unnormalized discriminator, multiply the right-hand side by r.

Segment no-slip at both endpoints requires
[
\omega_s\times R(rd)=0,
]
equivalently (w=\kappa d) for a scalar κ. Hence
[
\dotdelta=\kappa d\cdot(q\times d)=0.
]
Thus every segment-compatible twist is tangent to the tie stratum to first order.

This is a necessary tangency statement. It does not by itself prove existence of a segment trajectory, global continuation, or a point-to-segment homotopy.

## 6. Point/segment junction regularity

At a globally C¹ pose junction, angular velocity has a common limiting value. If the segment side occupies a positive-duration interval, that common limit must be parallel to d, so the point-side discriminator derivative must tend to zero. A point-side transversal approach with nonzero limiting δ-dot cannot be joined to the segment interval with continuous angular velocity.

A piecewise-C¹ model may permit a one-sided angular-velocity corner at the junction; this is a different admissibility convention and must not be mixed with the globally C¹ model.

The archived switching analysis also gives a second-order grazing mechanism: a continuous common value (w(0)=\kappa d) can be followed by a transverse derivative of w, which changes the second derivative of the discriminator. This supports local grazing feasibility under prescribed controls, but it is not a general higher-order continuation theorem for every tie state and every chosen control.

## 7. Accepted conclusions and open obligations

**Established under the declared ideal support model:**
1. the two support minima and the point/segment exposed-face rule;
2. the zero-projection degeneracy cases;
3. (B-A=y), (AB=1/2), and (A+B=\sqrt{2+y^2}) on the unit tie set;
4. (d\cdot q=0) and (|d|=\sqrt3);
5. (
abla\delta=-d) and (dot\delta=w\cdot(q\times d));
6. segment-mode first-order tangency;
7. the C¹ obstruction to a transversal point-to-segment entry.

**Still open:**
- independent source/code occurrence mapping across all three frozen branches;
- a complete global proof of tie-curve connectedness and all four sign arcs in the theorem branch;
- a complete higher-order local continuation theorem for every admissible junction type;
- the global topology of the hybrid path space;
- endpoint-preserving homotopy classification with positive-duration segment arcs.

No theorem about all hybrid paths follows from these local identities alone.
