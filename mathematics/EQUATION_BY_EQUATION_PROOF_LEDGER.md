# SABNAM equation-by-equation mathematical derivation and proof ledger

**Author:** Md Safarujjaman  
**Dedication:** Sabnam Sultana (SABNAM)  
**Purpose:** Recover mathematical work from historical branches, preserve provenance, reconstruct derivations, and prevent unsupported claims entering the theorem manuscript.

Each item records the formula, its derivation or proof, its provenance, and its epistemic status. “Derived in this repository” does not mean “new to mathematics.” This ledger does not replace the complete source audits.

## A. Geometric definitions and support formulas

### E01. Generating circles and convex body

\[
C_1=\{(x,y,0):x^2+(y+\tfrac12)^2=1\},\quad
C_2=\{(0,y,z):(y-\tfrac12)^2+z^2=1\},
\]
\[
\mathcal B=\operatorname{conv}(C_1\cup C_2).
\]

**Derivation/status.** Chosen unit-radius coordinate definition of the oloid convex-hull model. For radius r, replace unit radii by r and offsets 1/2 by r/2. This is established oloid geometry, not a discovery.

**Source:** Alpha / research/MATHEMATICAL_STEP_1_STATE_SPACE.md; Alpha / research/MATHEMATICAL_FOUNDATION_CONTACT_CLOSURE.md.

### E02. Support direction and projected radii

For a unit plane normal n and pose R in SO(3),
\[
q=R^Tn=(x,y,z),\quad \|q\|=1,\quad
A=\sqrt{x^2+y^2},\quad B=\sqrt{y^2+z^2}.
\]

**Proof/status.** Rotations preserve Euclidean norm, so q is unit. A and B are the lengths of the projections onto the two generating-circle planes. Definitions.

### E03. The two support minima

\[
m_1(q)=-\frac y2-A,\quad m_2(q)=\frac y2-B,\quad
h^-_{\mathcal B}(q)=\min(m_1,m_2).
\]

**Derivation.** A linear functional on a unit circle has minimum equal to its centre contribution minus the norm of its projected coefficient vector. On C1 the centre contribution is -y/2 and the projected norm is A. On C2 these are y/2 and B. A linear functional has the same minimum on a convex hull as on its generating set, so take the smaller value.

**Status.** Exact model-specific derivation; the oloid itself is established prior art.  
**Source:** Alpha / research/MATHEMATICAL_FOUNDATION_CONTACT_CLOSURE.md, §2.

### E04. Active support points

When A,B are positive,
\[
b_1=(-x/A,-1/2-y/A,0),\quad
b_2=(0,1/2-y/B,-z/B).
\]

**Proof.** The unique minimizer of a nonzero linear functional u·s on a unit circle is -u/||u||. Apply this to projected coefficient vectors (x,y) and (y,z), then add circle centres. If A=0, the first circle has minimum 0 while the second has strictly negative minimum; if B=0, the second is inactive. Thus zero-projection degeneracies do not create an active whole circle for nonzero q.

**Status.** Proved for the declared model.  
**Source:** Alpha / research/MATHEMATICAL_FOUNDATION_CONTACT_CLOSURE.md, §§2–3.

### E05. Support discriminator and contact strata

\[
\Delta(q)=m_1-m_2=B-A-y.
\]

Strict Δ<0 selects b1; strict Δ>0 selects b2; Δ=0 selects [b1,b2].

**Proof.** This is direct comparison of the two minima. At equality, the minimizing face of the convex hull is the convex hull of the two active minimizers, hence their joining segment.

**Status.** Proved for the specified support model.

### E06. Point-or-segment exposed-face theorem

**Claim.** Every nonzero support direction exposes either one point or one segment; it never exposes an entire generating circle.

**Proof.** If A,B>0, each generating circle has one unique minimizer. Strict comparison selects one point; equality selects the segment between them. If A=0, then x=y=0 and z≠0, so m1=0 and m2=-|z|<0; C1 is inactive. If B=0, then y=z=0 and x≠0, so m2=0 and m1=-|x|<0; C2 is inactive. These exhaust the degeneracies.

**Status.** Proved model-specific proposition, not a new general convex-geometry theorem.  
**Source:** Alpha / research/MATHEMATICAL_FOUNDATION_CONTACT_CLOSURE.md, Theorem 1.

### E07. Tie-set algebraic identities

On Δ=0,
\[
B-A=y,\qquad AB=\frac12.
\]

**Proof.** The first identity is the tie equation. Since q is unit,
\[
A^2+B^2=x^2+z^2+2y^2=1+y^2.
\]
Substitute B=A+y:
\[
A^2+(A+y)^2=1+y^2
\Rightarrow 2A(A+y)=1
\Rightarrow AB=\frac12.
\]

**Status.** Exact algebraic consequences of the unit-sphere constraint and tie equation.

### E08. Segment direction, orthogonality and length

\[
d=b_2-b_1=
\left(\frac{x}{A},1+\frac yA-\frac yB,-\frac zB\right),
\]
\[
d\cdot q=0,\qquad \|d\|=\sqrt3.
\]

**Orthogonality proof.**
\[
d\cdot q=\frac{x^2}{A}+y+\frac{y^2}{A}
-\frac{y^2}{B}-\frac{z^2}{B}
=A-B+y=0.
\]
Use x²+y²=A², y²+z²=B² and B-A=y.

**Length proof.** Expand ||b2-b1||², substitute x²=A²-y², z²=B²-y², B-A=y and AB=1/2; simplification gives 3. At radius r, length is r√3.

**Status.** Proved; constant segment length is also reported in oloid literature and is not a novelty claim.  
**Source:** Alpha / research/MATHEMATICAL_FOUNDATION_CONTACT_CLOSURE.md, Corollary 1.

### E09. Support gap and contact equation

\[
g(R,p;n)=n\cdot p+h^-_{\mathcal B}(R^Tn).
\]

Contact is g=0; nonpenetration is g≥0 under the declared sign convention.

**Proof.** The lowest world-space height of RB+p in direction n is n·p+min over b in B of (Rᵀn)·b. This is the displayed support expression.

**Status.** Definition derived from the support function.

## B. Rigid-pose and no-slip formulas

### E10. Spatial twist convention

\[
\dot T T^{-1}=
\begin{pmatrix}\widehat{\omega_s}&v_s\\0&0\end{pmatrix},
\quad
\dot R=\widehat{\omega_s}R,\quad
\dot p=\omega_s\times p+v_s.
\]

**Proof.** Differentiate the homogeneous pose matrix and multiply by T⁻¹. This is the spatial, not body, twist convention. A body-twist substitution requires the SE(3) adjoint map.

**Status.** Standard rigid-body kinematics.  
**Source:** Alpha / research/MATHEMATICAL_STEP_3_DYNAMICS_REVERSIBILITY_INVARIANTS.md; F0 convention audit.

### E11. Material-point velocity and point no-slip

For body-fixed b, x=Rb+p and
\[
\dot x=\omega_s\times x+v_s.
\]
At point contact x0,
\[
v_s=-\omega_s\times x_0,\qquad
\dot p=-\omega_s\times Rb_0.
\]

**Proof.** Differentiate x=Rb+p, substitute E10, and impose zero contact-point velocity. Substitute x0=Rb0+p to cancel the p terms.

**Status.** Standard kinematic derivation.  
**Source:** Alpha / research/MATHEMATICAL_FOUNDATION_CONTACT_CLOSURE.md; Alpha / research/MECHANICS_DERIVED_ROLLING_CONNECTION_ALPHA.md.

### E12. Segment no-slip compatibility

For world segment endpoints x0,x1 and dw=x1-x0,
\[
\omega_s\times d_w=0,\qquad v_s=-\omega_s\times x_0.
\]

**Proof.** No-slip at both endpoints gives v_s+ω_s×xj=0. Subtract to obtain ω_s×dw=0. Conversely, for x(λ)=x0+λdw, the residual is
\[
v_s+\omega_s\times x(\lambda)
=(v_s+\omega_s\times x_0)+\lambda(\omega_s\times d_w)=0.
\]
Thus endpoint compatibility is necessary and sufficient on the entire segment.

**Status.** Proved elementary kinematic proposition.  
**Source:** Alpha / research/MATHEMATICAL_FOUNDATION_CONTACT_CLOSURE.md, Theorem 2.

### E13. Segment twist reduction

For a support-plane segment, let d-hat=dw/||dw||:
\[
\omega_s=\nu\hat d,\quad v_s=-\nu\hat d\times x_0,\quad
\omega_s\cdot n=0,\quad v_s\in\operatorname{span}(n).
\]

**Proof.** E12 forces angular velocity parallel to the segment, which lies in n-perp. The cross product of two vectors in n-perp is parallel to n.

**Status.** Proved for the ideal segment-contact model.  
**Source:** Alpha / research/SABNAM_CONTACT_REDUCED_THEORY.md, Proposition 1.

### E14. Translation equation in the spatial convention

\[
\dot p=-\omega_s\times Rb_0.
\]

**Proof.** Combine p-dot=ωs×p+vs with vs=-ωs×(Rb0+p); cancellation gives the result.

**Status.** Exact convention-sensitive identity.  
**Source:** Alpha / research/MECHANICS_DERIVED_ROLLING_CONNECTION_ALPHA.md; F0 audit.

## C. Segment-stratum flow

### E15. Tie-set differential

On Δ=0,
\[
\nabla_q\Delta=-d,\quad \dot q=-w\times q,\quad
\dot\Delta=w\cdot(q\times d),
\]
where w=Rᵀωs.

**Proof.** Differentiate Δ=B-A-y:
\[
\nabla\Delta=\left(-\frac{x}{A},\ \frac{y}{B}-\frac{y}{A}-1,\ \frac{z}{B}\right)=-d.
\]
Differentiate q=Rᵀn using R-dot=ω-hat R to get q-dot=-w×q. The chain rule and scalar triple-product identity give Δ-dot=w·(q×d).

**Correction note (2026-12-08).** The earlier ledger revision transposed the y- and z-components. The displayed gradient above is the corrected (x,y,z)-ordered expression; the independent cycle-holonomy audit records the reconciliation.\n\n**Status.** Exact tie-stratum identity.  
**Source:** Cryptographic-Capabilities/v0.1.1 / research/HYBRID_POINT_SEGMENT_SWITCHING_AUDIT.md.

### E16. First-order switch condition and grazing

For segment-compatible w=κd,
\[
\dot\Delta=\kappa d\cdot(q\times d)=0.
\]

**Proof.** The scalar triple product has two copies of d. A globally C¹ switch must have a common limiting angular velocity, so a transversal point-side approach with Δ-dot≠0 cannot match segment mode as a C¹ path. At a grazing switch w(0)=κd; the component of w-dot along q×d controls the second-order departure. Since ||q×d||²=3, either local quadratic sign can be selected.

**Status.** First-order necessity and local second-order grazing result; not a global reachability theorem. Piecewise-C¹ transversal corners are a different convention.  
**Source:** Cryptographic-Capabilities/v0.1.1 / research/HYBRID_POINT_SEGMENT_SWITCHING_AUDIT.md.

### E17. Segment-mode support-direction flow

For unit radius and normalized segment time τ,
\[
\frac{dq}{d\tau}=-d(q)\times q,\qquad \tau=\int\kappa\,dt.
\]

**Proof.** Segment compatibility gives body angular velocity w=κd. Substitute into q-dot=-w×q and reparameterize. The formula is restricted to the tie stratum.

**Status.** Exact derived vector field.  
**Source:** Cryptographic-Capabilities/v0.1.1 / research/HYBRID_SEGMENT_STRATUM_ORBIT_AUDIT.md; Theorem branch independent segment derivation.

### E18. Segment scalar first integral

\[
\left(\frac{dy}{d\tau}\right)^2
=2-7y^2-4y^4=(1-4y^2)(2+y^2).
\]

**Derivation.** Substitute the tie identities B-A=y and AB=1/2, and x²=A²-y², z²=B²-y², into the y-component of E17. Eliminate x,z,A,B and square. The factorization is direct multiplication.

**Status.** Model-specific first integral recorded in the independent segment derivation. The full source derivation remains the controlling proof; this summary is not a substitute for checking every elimination step.

### E19. Segment orbit period

\[
P=4\int_{-1/2}^{1/2}
\frac{dy}{\sqrt{2-7y^2-4y^4}}
=2\sqrt2K(-1/8),
\]
where K(m)=∫₀^{π/2}(1-m sin²θ)^(-1/2)dθ uses parameter m.

**Proof.** Set y=(1/2)sinθ. Then
\[
2-7y^2-4y^4=\tfrac14\cos^2\theta(8+\sin^2\theta),
\quad
\frac{dy}{\sqrt{2-7y^2-4y^4}}
=\frac{d\theta}{\sqrt{8+\sin^2\theta}}.
\]
Four symmetric arcs give
\[
P=8\int_0^{\pi/2}\frac{d\theta}{\sqrt{8+\sin^2\theta}}
=2\sqrt2K(-1/8).
\]

**Status.** Exact period derivation. Do not confuse elliptic parameter m with modulus k.  
**Source:** Cryptographic-Capabilities/v0.1.1 / research/HYBRID_SEGMENT_TRANSLATION_HOLONOMY_AUDIT.md.

### E20. Segment-direction angular rate

For world segment direction e=Rd with planar angle α,
\[
\dot\alpha=4y
\]
in normalized orbit time.

**Derivation.** Since R-dot=R d-hat and d×d=0, e-dot=R d-dot. Thus
\[
\dot\alpha=\frac{n\cdot(e\times\dot e)}{\|e\|^2}
=\frac{q\cdot(d\times\dot d)}{3}.
\]
Differentiate explicit d(q) along E17 and apply tie identities to obtain q·(d×d-dot)=12y.

**Status.** Exact identity; four-arc sign verification is retained in the source audit.  
**Source:** Cryptographic-Capabilities/v0.1.1 / research/HYBRID_SEGMENT_TRANSLATION_HOLONOMY_AUDIT.md.

## D. Exact segment holonomy

### E21. Horizontal translation integrand

Let h(q)=q·b1=q·b2 on the tie set. Then
\[
\Pi_{n^\perp}\dot p=h(q)R\dot q,\qquad
\Delta p_\parallel=\oint h(q)R(q)\,dq.
\]

**Proof.** Write b1=hq+t with t⊥q. Since d⊥q and t⊥q, d×t is parallel to q, so its projection onto q-perp vanishes. Hence Π(q-perp)(d×b1)=h(d×q). Combine p-dot=-κR(d×b1), q-dot=-κ(d×q), and Rq=n.

On the tie set, h=m1=m2=-(1/2)√(2+y²).

**Status.** Exact reduction to a line integral.  
**Source:** Cryptographic-Capabilities/v0.1.1 / research/HYBRID_SEGMENT_STRATUM_ORBIT_AUDIT.md.

### E22. Exact one-cycle segment translation

For reference frame R0=Ry(-π/4) at q0=(1/√2,0,1/√2),
\[
\Delta p_\parallel=
(40\pi/27,-8\pi\sqrt2/27,0),\qquad
\|\Delta p_\parallel\|=8\pi\sqrt3/9.
\]

**Proof outline.** Combine E18–E21. Put
\[
\beta(y)=\arcsin((8y^2+7)/9),\quad \beta_0=\arcsin(7/9).
\]
Integrating α-dot=4y against the first integral gives the two half-arc angle relations. Their complex exponentials sum to 2i exp(-iβ0) sinβ(y). The quarter-cycle integral reduces to
\[
-2\sqrt3 e^{i(\alpha_0-\beta_0)}
\int_0^{1/2}\frac{h(y)\sin\beta(y)}
{\sqrt{2-7y^2-4y^4}}dy
=\frac{2\pi\sqrt3}{9}e^{i(\alpha_0-\beta_0)}.
\]
Four symmetry-related lobes contribute equally. The resulting magnitude is 8π√3/9; the reference frame simplifies the direction to the vector above.

**Status.** Exact holonomy for this particular segment orbit and frame. It is part of the complete SE(3) endpoint, not an independent hidden path coordinate or a classification theorem.  
**Source:** Cryptographic-Capabilities/v0.1.1 / research/HYBRID_SEGMENT_TRANSLATION_HOLONOMY_AUDIT.md.

### E23. Radius, phase, yaw and reversal

\[
\Delta p_\parallel(r)=r\Delta p_\parallel(1).
\]

A world-yaw change rotates the vector by that yaw; a phase shift along the same periodic horizontal lift leaves the full-cycle integral unchanged; reversal negates it; N repeated same-direction cycles give NΔp.

**Proof.** Body lengths and d scale by r. Normalized support-direction dynamics are unchanged after τ=r∫κdt, while translation differential scales by r in normalized time. Phase invariance follows from periodicity of the full-period integral. Yaw covariance follows by left multiplication. Reversal changes line-integral orientation. Repeated cycles add because SO(3) orientation closes after each cycle.

**Status.** Exact within the one-cycle segment-orbit model.  
**Source:** Cryptographic-Capabilities/v0.1.1 / research/HYBRID_SEGMENT_TRANSLATION_HOLONOMY_AUDIT.md.

## E. Point-mode translation one-form and curvature

### E24. Point-mode translational one-form

On a smooth unique-support-point chart,
\[
\mathcal A_R(\dot R)
=-\Pi_n\left((\dot R R^T)^\vee\times Rb(R)\right).
\]
Then dp-parallel=𝒜_R(dR).

**Proof.** This is the point no-slip equation E14, projected onto the support plane. It is a translational kinematic one-form, not an SU(2) connection.

**Status.** Exact on a strict point-contact chart.  
**Source:** Alpha / research/MECHANICS_DERIVED_ROLLING_CONNECTION_ALPHA.md.

### E25. Local curvature and rectangle holonomy

For the declared local Euler chart R(a,b,c)=Rz(c)Ry(b)Rx(a), within the strict unique-support region,
\[
F_{ab}=0,\quad F_{bc}=0,\quad
F_{ac}=(-\cos c,-\sin c)^T.
\]
Thus F_ac(0,0,0)=(-1,0)ᵀ≠0. For a small positively oriented (a,c)-rectangle at b=0,
\[
\Delta p_\parallel=(-\epsilon\sin\delta,-\epsilon(1-\cos\delta)).
\]

**Proof.** The translation group is abelian, so F=d𝒜. Substitute the active support point into E24, compute the chart coefficients, and differentiate. Integrate curvature over the rectangle. The source audit supplies strict-chart dominance bounds; the rectangle must remain inside that chart.

**Status.** Exact local geometric-phase result. It is not a global classification or cryptographic hardness result.  
**Source:** Alpha / research/MECHANICS_DERIVED_ROLLING_CONNECTION_ALPHA.md, §4.1.

## F. Standard internal matrix baseline

### E26. State space and matrix algebra

The early programme used
\[
\mathcal M_m=SE(3)\times\mathbb C^m,
\]
then specialized to
\[
\mathcal M_{\rm alg}=SE(3)\times M_2(\mathbb C),\quad
X=aI_2+w\cdot\sigma.
\]

**Status.** Definitions and model choices using standard manifolds and matrix algebra; not a new algebra.  
**Source:** Alpha / research/MATHEMATICAL_STEP_1_STATE_SPACE.md and STEP_2_ALGEBRA_AND_ACTION.md.

### E27. SU(2) lift and commutator transport

\[
\dot U=-\frac i2(\omega_s\cdot\sigma)U,\quad
\Omega=\dot U U^\dagger,\quad \dot X=[\Omega,X].
\]
Equivalently, a-dot=0 and w-dot=ωs×w.

**Proof.** Differentiate X=UYU† with Y constant. The Pauli identity [σ(u),σ(w)]=2iσ(u×w) gives the vector equation.

**Status.** Standard SU(2)-SO(3) adjoint transport. It factors through endpoint orientation and does not store detailed contact history.  
**Source:** Alpha / research/MATHEMATICAL_STEP_3_DYNAMICS_REVERSIBILITY_INVARIANTS.md.

### E28. Unitary invariants and reversibility

\[
X(t_1)=QX(t_0)Q^\dagger,\quad Q\in SU(2).
\]
Trace, determinant, characteristic polynomial, eigenvalues, singular values and Frobenius norm are preserved; inverse is conjugation by Q†.

**Proof.** Unitary similarity preserves spectrum and singular values; cyclicity of trace gives trace-power invariants; Q†Q=I gives the inverse.

**Status.** Standard theorem; not a new SABNAM invariant or cryptographic property.  
**Source:** Alpha / research/MATHEMATICAL_STEP_3_DYNAMICS_REVERSIBILITY_INVARIANTS.md.

### E29. Contact-axis winding

For a closed, continuous, nondegenerate segment-axis loop d-hat:S¹→S¹ in the fixed support plane,
\[
W=\frac1{2\pi}\int_0^T n\cdot(\hat d\times\dot{\hat d})dt\in\mathbb Z.
\]

**Proof.** Lift the circle-valued angle continuously to φ:[0,T]→R. Closure gives φ(T)-φ(0)=2πk; the integral equals k. Degree is invariant under homotopies through closed nonzero planar loops.

**Status.** Standard degree invariant, only defined while the axis remains a closed nondegenerate loop in the fixed plane. Not defined across arbitrary mode transitions.  
**Source:** Alpha / research/SABNAM_CONTACT_REDUCED_THEORY.md.

## G. Restricted hybrid homotopy theorem

### E30. Winding-1/winding-3 endpoint-preserving pairwise homotopy

Let R0=S, with S(x,y,z)=(z,-y,x), and define
\[
R_k(t)=Z_n(2\pi kt)R_0,\quad 0\le t\le1.
\]
For k=1,3 these are strict point-mode loops with identical complete pose endpoints and zero net translation.

**Claim.** Under the globally \(C^1\), finite-schedule, prescribed-control path convention with isolated tie instants made zero-twist by the corrected inverse-singular-density reparameterization, the loops are homotopic through admissible contact paths with the complete SE(3) endpoint fixed. No positive-duration segment interval or pose reset is inserted.

**Proof structure.**
1. Construct a based orientation homotopy using the explicit S³ contraction in the source proof.
2. Make the interior homotopy transverse to the tie hypersurface while fixing strict boundary collars; make the projection of the tie preimage to the homotopy parameter Morse. Each fixed-parameter path then has finitely many simple or nondegenerate double tie zeros.
3. Use the corrected inverse-singular-density reparameterization, with weight \(|\Delta(H(s,u)^Tn)|^{-1/4}\), so the derivative vanishes at the actual preimages of the ties after composition. The earlier direct-cumulative formula is withdrawn.
4. On each open point-mode interval, integrate the active-point no-slip velocity. The corrected reparameterization makes the lifted pose globally \(C^1\) at every isolated tie.
5. The intermediate translation error D(s) lies in the support plane and is continuous.
6. Cancel D(s) with two independent exact strict point-mode rectangle holonomies. Let v1=(-sin ε, cos ε-1) and v2=(-sin(2ε), cos(2ε)-1) be the per-unit-width holonomy coefficient vectors in H(α,δ)=α(-sin δ, cos δ-1); they are not width-one correction loops in the local chart. Actual correction rectangles have widths α(s)/N and β(s)/N, with N chosen so every width is below 0.1.
\[
\det[v_1\ v_2]=2\sin\epsilon(1-\cos\epsilon)>0.
\]
7. Reparameterize each rectangle edge to zero speed at its vertices and pause the lifted base path at the concatenation point. Append continuously varying sufficiently small rectangles with signed widths from -[v1 v2]⁻¹D(s). This closes the full translation endpoint for every homotopy parameter without changing orientation endpoints. Zero-width boundary retraces are contracted inside the strict support chart.

**Status.** The specific winding-1/winding-3 pairwise homotopy is recorded as proved in the globally \(C^1\), finite-schedule path space defined for Theorem IV, under the relative-transversality/Morse hypotheses and the corrected reparameterization audit. It does not classify all admissible paths and has no positive-duration segment-flow interval. It does not establish universal two-component classification.

**Source:** Cryptographic-Capabilities/v0.1.1 / research/FULL_HYBRID_CONSTRAINED_HOMOTOPY_CLASSIFICATION.md; Theorem branch independent proof audits; TIE_STOPPING_REPARAMETERIZATION_CORRECTION_2026-12-08.md.

## H. Separate models deliberately excluded from the theorem

The Alpha branch also contains reduced Lagrangian models for two distinct mass idealizations, Newton–Euler equations for supplied wrenches, a regularized finite-site compliant-contact ODE, and a frictionless instantaneous impact complementarity model. These are not part of the pure geometric hybrid path-classification theorem. They must not be silently mixed with the ideal prescribed-control no-slip model.

The old internal-state and cryptographic experiments are not evidence of a new algebra, hard computational problem, or security.

## I. Mandatory verification protocol

For every future equation, record:

1. exact source branch, path, and blob/commit provenance;
2. definitions of every symbol and units/scale;
3. frame and sign conventions;
4. domain and regularity assumptions;
5. line-by-line derivation;
6. necessity and sufficiency where claimed;
7. limiting and degenerate cases;
8. independent symbolic or analytic cross-check;
9. numerical check only as supplementary evidence;
10. prior-art comparison and novelty classification;
11. status: definition, standard fact, proved model-specific result, conditional result, conjecture, refuted, or open;
12. exact downstream documents updated when the result changes.

A source formula is not promoted to a theorem until its proof has been reconstructed and checked. A numerical test is never substituted for a proof.
