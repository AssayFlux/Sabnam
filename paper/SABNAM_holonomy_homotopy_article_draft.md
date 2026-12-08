# The rolling cycle of the oloid: holonomy and a hybrid path homotopy

**Md Safarujjaman**  
*Dedicated to Sabnam Sultana (SABNAM)*  
**Working mathematical draft — 8 December 2026**

## Abstract

We study the convex hull of two perpendicular unit circles in contact with a plane. We classify its support faces and derive the constrained motion on the segment-contact stratum. The tie curve is a single closed orbit with an elliptic period. One prescribed segment-contact cycle returns the orientation to its initial value, has a continuous \\(SU(2)\\) lift that changes sign over one cycle. We also prove that two specified strict point-contact loops with fibre winding numbers \(1\) and \(3\) are homotopic through globally \(C^1\), finite-schedule no-slip contact paths with the complete \(SE(3)\) endpoints fixed. This is a restricted pairwise result; the classification of all admissible hybrid paths remains open.

**Prior-work boundary.** A line-by-line comparison with Dirnböck–Stachel (1997) and Kuleshov et al. (2011) is recorded in \`research/theorem/PRIOR_WORK_COMPARISON_THEOREM_II_2026-12-08.md\`. The support-circle geometry, constant \(\sqrt3\) ruling length, two-point no-slip constraint, and rolling-direction angle are established classical results. The tie-orbit coordinates and angle formulas below are reparameterizations of the earlier explicit rolling description. The closed-orbit \(SO(3)\)/\(SU(2)\) lift and the integrated full-cycle translation are presented as an extraction for the declared conventions, not as a claim of a new rolling law or a priority claim; broader holonomy literature must still be checked before novelty can be asserted.

## 1. Setting and conventions

Let
\[
C_1=\{(x,y,0):x^2+(y+\tfrac12)^2=1\},\qquad
C_2=\{(0,y,z):(y-\tfrac12)^2+z^2=1\},
\]
and let \(\mathcal B=\operatorname{conv}(C_1\cup C_2)\). A pose is \((R,p)\in SE(3)\), acting by \(b\mapsto Rb+p\). The support plane has fixed unit normal \(n\), and
\[
q=R^Tn=(x,y,z)\in S^2,\qquad
A=\sqrt{x^2+y^2},\quad B=\sqrt{y^2+z^2}.
\]
Use the spatial angular-velocity convention
\[
\dot R=\widehat{\omega_s}R,\qquad \widehat{\omega_s}a=\omega_s\times a,
\]
and write \(w=R^T\omega_s\). Then
\[
\dot q=-w\times q.
\]
The lower support value is \(h^-_{\mathcal B}(q)=\min_{b\in\mathcal B}q\cdot b\); exact contact is
\[
g=n\cdot p+h^-_{\mathcal B}(q)=0.
\]
At a point contact \(b_i(q)\), no-slip is
\[
\dot p=-\omega_s\times Rb_i(q).
\]
At a segment contact with endpoints \(Rb_1+p,Rb_2+p\), no-slip at every point of the segment is equivalent to
\[
\dot p=-\omega_s\times Rb_1,\qquad
\omega_s\times R(b_2-b_1)=0.
\]
These are prescribed-control kinematic constraints; no forces or friction-selection law are modelled.

## 2. Support faces and tie geometry

### Theorem 1 — Point-or-segment support-face classification

For \(A,B>0\), minimizing \(q\cdot b\) over the two generating circles gives
\[
m_1=-\frac y2-A,\qquad m_2=\frac y2-B,
\]
with unique minimizers
\[
b_1=\left(-\frac xA,-\frac12-\frac yA,0\right),\qquad
b_2=\left(0,\frac12-\frac yB,-\frac zB\right).
\]
Put
\[
\Delta=m_1-m_2=B-A-y.
\]
The exposed face is \(b_1\) if \(\Delta<0\), \(b_2\) if \(\Delta>0\), and the segment \([b_1,b_2]\) if \(\Delta=0\). If \(A=0\), then \(m_1=0\) and \(m_2=-1\), so only the unique \(C_2\) minimizer is active; the \(B=0\) case is symmetric. Thus the exposed face is always a point or the segment joining the two unique generating-circle minimizers. \(\square\)

### Lemma 2 — Tie identities

On \(\Sigma=\{q\in S^2:\Delta(q)=0\}\), let \(d=b_2-b_1\). Then
\[
B-A=y,\qquad AB=\frac12,\qquad A+B=\sqrt{2+y^2},\qquad |y|\le\frac12,
\]
and
\[
d\cdot q=0,\qquad \|d\|=\sqrt3.
\]

**Proof.** The tie equation gives \(B-A=y\). Since \(A^2+B^2=1+y^2\),
\[
2AB=A^2+B^2-(B-A)^2=1,
\]
and hence \((A+B)^2=2+y^2\). For \(y\ge0\), one has \(B=A+y\) and \(A\ge y\), so \(1/2=AB=A(A+y)\ge2y^2\). For \(y\le0\), one has \(A=B+|y|\) and \(B\ge|y|\), giving the same bound. Thus \(|y|\le1/2\). Direct substitution of
\[
d=\left(\frac xA,1+2y^2,-\frac zB\right)
\]
gives \(d\cdot q=A+y-B=0\). Finally,
\[
\|d\|^2=
\left(1-\frac{y^2}{A^2}\right)+(1+2y^2)^2+
\left(1-\frac{y^2}{B^2}\right)=3,
\]
using \(A^2B^2=1/4\) and \(A^2+B^2=1+y^2\). \(\square\)

The correct coordinate gradient is
\[
\boxed{\nabla\Delta=
\left(-\frac xA,\frac yB-\frac yA-1,\frac zB\right)=-d.}
\]
This is written in \((x,y,z)\) order. The earlier proof ledger had the last two components transposed; that ledger error is corrected in this branch.

## 3. Segment-contact flow and its period

### Proposition 3 — Segment no-slip condition

For a rigid-body velocity field \(v+\omega_s\times x\), no-slip at every point of a segment \([x_0,x_1]\) is equivalent to
\[
v+\omega_s\times x_0=0,\qquad
\omega_s\times(x_1-x_0)=0.
\]
This follows by evaluating at both endpoints and using affine dependence along the segment. In body coordinates, the angular velocity is therefore parallel to \(d\).

Choose normalized orbit time \(d\tau=\kappa\,dt\) for unit radius. Then
\[
\frac{dq}{d\tau}=-d(q)\times q=q\times d(q).
\]
The segment direction is tangent to \(S^2\), has constant norm \(\sqrt3\), and the induced vector field is nonzero on the tie curve.

### Lemma 4 — Global tie-curve parametrization

Define
\[
y=\frac12\sin\theta,\qquad xz=\frac12\cos\theta.
\]
Then
\[
\frac{d\theta}{d\tau}=\sqrt{8+\sin^2\theta}>0,
\]
and \(\Sigma\) is a simple closed curve traversed once as \(\theta\) runs from \(0\) to \(4\pi\).

**Proof.** From the tie identities,
\[
x^2z^2=(A^2-y^2)(B^2-y^2)=\frac14-y^2.
\]
The \(y\)-component of \(q'=q\times d\) is
\[
y'=xz\left(\frac1A+\frac1B\right)=2xz(A+B).
\]
Substituting the parametrization and \(A+B=\sqrt{2+y^2}\) yields
\[
y'=\cos\theta\sqrt{2+y^2},
\quad
\theta'=2\sqrt{2+y^2}=\sqrt{8+\sin^2\theta}.
\]
The coordinate \(x\) changes sign at \(y=1/2\), and \(z\) changes sign at \(y=-1/2\). Thus the four sign arcs of \((x,z)\) join in the order \((+,+),(-,+),(-,-),(+,-)\) and close first at \(4\pi\). \(\square\)

### Corollary 5 — Segment-orbit period

With the elliptic parameter convention
\[
K(m)=\int_0^{\pi/2}(1-m\sin^2\phi)^{-1/2}\,d\phi,
\]
the normalized period is
\[
P=\int_0^{4\pi}\frac{d\theta}{\sqrt{8+\sin^2\theta}}
=2\sqrt2\,K(-1/8).
\]

## 4. One-cycle orientation and translation holonomy

Let \(e=Rd\), which lies in the support plane and has length \(\sqrt3\). Write \(e=\sqrt3e^{i\alpha}\) in oriented complex coordinates on \(n^\perp\).

### Lemma 6 — Ruling-direction angular rate

Along normalized segment time,
\[
\boxed{\frac{d\alpha}{d\tau}=4y.}
\]
Indeed, \(e'=Rd'\), and
\[
\alpha'=\frac{q\cdot(d\times d')}{3}.
\]
With \(v=q\times d\), differentiation of \(d=\nabla A-\nabla B+(0,1,0)\) gives
\[
d'\cdot v=\operatorname{Hess}A(v,v)-\operatorname{Hess}B(v,v).
\]
The identities
\[
v=\left(-\frac{zB}{A},2xz(A+B),\frac{xA}{B}\right),\quad
xv_y-yv_x=2Az,\quad yv_z-zv_y=-2Bx
\]
reduce this to \(d'\cdot v=12y\), proving the claim. In the parameter \(\theta\),
\[
\alpha(\theta)=\alpha_*-2\arcsin\!\left(\frac{\cos\theta}{3}\right).
\]

### Theorem 7 — Exact one-cycle holonomy

After one normalized segment orbit:
1. \(q\) and \(R\) return to their initial values;
2. the continuous \(SU(2)\) lift changes sign, \(U(P)=-U(0)\);
3. the translation is horizontal and
\[
\boxed{\Delta p_\parallel=-i\frac{8\sqrt3\pi}{9}e^{i\alpha_*}},
\qquad
\boxed{\|\Delta p_\parallel\|=\frac{8\sqrt3\pi}{9}}.
\]

**Proof.** In normalized time the body angular velocity is \(w=d\), and \(d\cdot q=0\). Since \(\dot q=-w\times q\), the pose path \(R\) is the horizontal lift of the support-direction curve under \(SO(3)\to S^2\). The symmetry \(S(x,y,z)=(z,-y,x)\) exchanges the two sides of the tie curve, so each side has spherical area \(2\pi\). The spherical holonomy theorem therefore gives \(R(P)=R(0)\) in \(SO(3)\), while the continuous \(SU(2)\) lift accumulates a signed \(2\pi\) rotation and ends at \(-U(0)\). Independently, \(\alpha\) is periodic and \(q,d\) return, so the adapted frame
\[
F=(q,d/\sqrt3,q\times d/\sqrt3)
\]
also returns, consistently with the pose closure.

For translation, write \(b_1=hq+t\), \(t\perp q\), where
\[
h=-\frac12\sqrt{2+y^2}.
\]
Since \(d\times t\) is parallel to \(q\), the horizontal part of the no-slip law is
\[
\dot p_\parallel=h(n\times e)=i\sqrt3h e^{i\alpha}.
\]
Also \(h=-\theta'/4\), so \(h\,d\tau=-d\theta/4\). Thus
\[
\Delta p_\parallel=-\frac{i\sqrt3}{4}
\int_0^{4\pi}e^{i\alpha(\theta)}\,d\theta.
\]
Using the formula for \(\alpha\), the odd imaginary term integrates to zero and
\[
\int_0^{4\pi}\left(1-\frac{2\cos^2\theta}{9}\right)d\theta
=\frac{32\pi}{9}.
\]
This gives the displayed translation. The contact height is periodic, so there is no vertical displacement. \(\square\)



### Classical rolling-parameter cross-check

Let \(u\) be the unit-circle arc parameter used by Dirnböck–Stachel and Kuleshov et al., and put
\[
a=\frac{1}{\sqrt{2(1+\cos u)}}.
\]
On the regular branch, their contact-point coordinates are equivalent to
\[
q=(-a\sin u,\ a\cos u,\ a\sqrt{1+2\cos u}).
\]
Consequently the present global tie parameter \(\theta\) is related by
\[
\sin\theta=\frac{\sqrt2\cos u}{\sqrt{1+\cos u}},\qquad
\cos\theta=-\frac{\sin u\sqrt{1+2\cos u}}{1+\cos u},
\qquad
\frac{d\tau}{du}=\frac{1}{2\sqrt{1+2\cos u}}.
\]
The interval in \(u\) maps to a \(2\pi\)-long half of the \(4\pi\) tie orbit. With phase chosen so that the ruling angle is \(\pi/2\) at \(u=0\), the present angle formula gives
\[
\sin\alpha=\frac{7+7c+4c^2}{9(1+c)},\qquad
\cos\alpha=-\frac{4(2+c)\sin(u/2)\sqrt{1+2c}}{9(1+c)},
\quad c=\cos u.
\]
These are the signed angle-sum formulas for the developed generator direction \(e_{AB}=\alpha_{\rm dev}+\gamma\) in Kuleshov et al.; on the positive-\(u\) branch the cosine expression is also Dirnböck–Stachel's equation (17). Thus the tie-orbit parametrization and ruling-direction evolution are not new rolling kinematics. The normalized period is the full closed continuation of the same classical branch, expressed in the \(\theta\)-parameter.

The independent comparison audit also differentiates the centre-path formula in Dirnböck–Stachel's Theorem 4 and checks its horizontal velocity against the present no-slip translation integrand on the regular positive-\(u\) branch. Their paper already gives an explicit rigid-motion formula; the closed-orbit translation below is an integrated holonomy extraction from that known motion, not a new local rolling law.

For radius \(r\), the translation is multiplied by \(r\). Here \(\alpha_*\) is the integration constant, not the ruling angle at \(\theta=0\): \(\alpha(0)=\alpha_*-2\arcsin(1/3)\). For
\[
q_0=(1,0,1)/\sqrt2,\qquad R_0=R_y(-\pi/4),
\]
the initial ruling direction is \(e_0=(\sqrt2,1,0)\), so
\[
\alpha_*=\arg(\sqrt2+i)+2\arcsin(1/3).
\]
Substitution gives
\[
\Delta p=\left(\frac{40\pi}{27},-\frac{8\sqrt2\pi}{27},0\right).
\]
This phase relation is essential: using \(\arg(e_0)\) directly as \(\alpha_*\) would give the wrong direction. The exact four-lobe phase assembly in the independent segment-stratum audit gives the same vector in the equivalent angle convention.

## 5. A restricted hybrid path homotopy

Let \(S(x,y,z)=(z,-y,x)\), \(n=e_3\), \(p_0=n\), and
\[
R_k(t)=Z(2\pi kt)S,\qquad
p_k(t)=n+\frac12\bigl(\sin(2\pi kt),1-\cos(2\pi kt),0\bigr),
\quad 0\le t\le1.
\]
The translation is the integral of the point no-slip law, whose velocity is \(\dot p_k=(\pi k\cos(2\pi kt),\pi k\sin(2\pi kt),0)\). Thus \(g_k(t)=(R_k(t),p_k(t))\) are strict point-contact loops with complete pose endpoints \((S,n)\). Their fibre winding numbers are \(k\).

### Theorem 8 — Winding-1 and winding-3 endpoint-preserving homotopy

The specified loops \(k=1\) and \(k=3\) are homotopic through admissible no-slip contact paths with the complete \(SE(3)\) endpoints fixed, in the globally \(C^1\), finite-schedule path space defined in the Theorem IV path-space document.

**Proof outline with the controlling corrections.**

1. **Based orientation homotopy.** Put
   \[
   Q(t)=(\cos2\pi t,0,0,\sin2\pi t)\in S^3,\quad
   e_0=(1,0,0,0),\quad m=(0,1,0,0),
   \]
   \[
   x_s=(1-s)Q+se_0,\qquad
   Q_s=\frac{2x_s+(\|x_s\|^2-1)m}{\|x_s\|^2+1}.
   \]
   Then \(Q_s\in S^3\). For the quaternion covering \(\rho:S^3\to SO(3)\),
   \[
   H(s,t)=Z(2\pi t)\rho(Q_s(t))S
   \]
   joins \(R_3\) to \(R_1\), with both endpoint edges fixed at \(S\).

2. **Generic isolated ties.** Perturb the interior of \(H\), fixing a strict boundary collar, to be transverse to the tie hypersurface; make the projection of its tie preimage to \(s\) Morse. Every slice has finitely many simple or fold tie zeros and no positive-duration tie interval.

3. **Zero-twist tie stopping.** For
   \[
   f(s,u)=\Delta(H(s,u)^Tn),
   \]
   use the integrable density \(w_s(u)=|f(s,u)|^{-1/4}\), its normalized cumulative \(T_s\), and its inverse \(\eta_s=T_s^{-1}\). Under the simple/fold-zero and relative-Morse hypotheses, \(\eta_s\) is \(C^1\), varies continuously through folds, and satisfies
   \[
   \eta_s'(t)=C(s)|f(s,\eta_s(t))|^{1/4}=0
   \]
   at the actual tie preimages. A cutoff in the tie-free boundary collar leaves the original endpoint loops unchanged. The composed pose has zero twist at every isolated tie and is globally \(C^1\).

4. **Point-mode translation lift.** Integrate the active-point no-slip law on strict intervals. The contact gap remains zero; bounded velocities and dominated convergence give a continuous translation family. The intermediate endpoint error \(D(s)\) lies in \(n^\perp\).

5. **Exact translation correction.** In a strict point-mode chart, a rectangle in \((a,c)\) has exact displacement
   \[
   H(\alpha,\delta)=\alpha(-\sin\delta,\cos\delta-1).
   \]
   The two per-unit-width vectors for \(\delta=\epsilon\) and \(2\epsilon\), with \(\epsilon=0.04\), have determinant
   \[
   2\sin\epsilon(1-\cos\epsilon)>0.
   \]
   They span \(n^\perp\). Solve for the signed widths that produce \(-D(s)\), subdivide every width to remain inside the strict chart, and append the resulting rectangles. Reparameterize every edge and the base/correction concatenation to have zero endpoint twist. The complete translation endpoint is then exact for every \(s\).

6. **Boundary loops.** At \(s=0,1\), zero-width rectangles are retraced chart paths; contract them by shrinking their heights. The endpoint-flat connector retrace is contracted within the strict chart. Thus the original boundary loops, not merely their endpoints, are fixed.

The detailed \(L^1\)-continuity at folds, point-mode lift, exact rectangle one-form, subdivision, and boundary contractions are given in the independent proof audits. The theorem is pairwise; it does not classify all hybrid paths. \(\square\)

### Proposition 9 — Relative orientation parity

For fixed endpoints \(R_0,R_1\), choose a reference path \(\bar R\). The class of \(R*\bar R^{-1}\) in
\[
\pi_1(SO(3))\cong\mathbb Z_2
\]
is invariant under every fixed-endpoint homotopy in the declared path space. Indeed, a homotopy \(R_s(t)\) with fixed endpoints gives a based homotopy of the loops \(R_s*\bar R^{-1}\). This is a necessary invariant, not yet a complete classification invariant.

## 6. Open classification problem

Let \(\mathcal P^{\mathrm{fin},C^1}_{\mathrm{hyb}}(g_0,g_1)\) be the finite-schedule, globally \(C^1\) path space with point intervals, positive-duration segment intervals, instantaneous segment compatibility at every tie, complete \(SE(3)\) endpoints fixed, and uniform \(C^0\) topology.

Theorem IV asks whether relative orientation parity is a complete invariant of
\[
\pi_0\!\left(\mathcal P^{\mathrm{fin},C^1}_{\mathrm{hyb}}(g_0,g_1)\right).
\]
Parity invariance, removal of positive-duration segment intervals, translation correction, and representation of both parities when the space is nonempty have been established in the current proof programme. Equal-parity injectivity remains open. The conjectured two-component result must not be stated as a theorem.

## 7. Prior work and mathematical boundary

1. H. Dirnböck and H. Stachel, “The development of the oloid,” *Journal of Geometry and Graphics* 1 (1997), 105–118.
2. A. S. Kuleshov, M. Hubbard, D. L. Peterson and G. Gede, “Motion of the oloid on the horizontal plane,” *Russian Journal of Nonlinear Dynamics* 7 (2011), 825–835.
3. F. Boarotto and A. Lerario, “Homotopy properties of horizontal path spaces and a theorem of Serre in subriemannian geometry,” *Communications in Analysis and Geometry* 25 (2017), 269–301.
4. U. Bäsel and H. Dirnböck, “The extended oloid and its inscribed quadrics,” arXiv:1503.07399.
5. M. Levi, “Geometric phases in the motion of rigid bodies,” *Archive for Rational Mechanics and Analysis* 122 (1993), 213–229, doi:10.1007/BF00380255.

The oloid geometry, its known ruling length, ordinary \\(SO(3)/SU(2)\\) covering theory, and standard spherical holonomy are not claimed as new. General geometric-phase theory for convex surfaces rolling on a fixed plane, including its relation to parallel transport and Gauss–Bonnet, predates this work (Levi, 1993). The candidate contribution in Theorem II is therefore limited to the exact closed-orbit calculation for this specified support curve; its priority remains unestablished. The candidate contribution in Theorem III is the specific endpoint-preserving homotopy result for the stated hybrid no-slip path space, subject to its own prior-art comparison. No force-driven reachability, cryptographic hardness, or security property follows from these geometric results.

**Disclosure note.** An AI assistant contributed to drafting and checking this working text. Before submission, the author should follow the target journal's authorship, assistance and disclosure policies and independently verify every proof.
