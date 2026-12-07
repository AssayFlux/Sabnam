# SABNAM Alpha — Finite Symbolic Rolling-Path Encoding

**Status:** exact local path-integration testbed; not a cryptographic primitive  
**Branch:** Alpha  
**Model:** unit-radius oloid, one smooth point-contact chart, no contact-mode switches  
**Implementation:** `src/sabnam/rolling_path_words.py`

## 1. Purpose and scope

The previous mechanics result established a nonzero curvature for the no-slip translational one-form. The next step is to make more than a single rectangle computable: define finite paths made from coordinate edges, integrate every edge exactly in a symbolic representation, and expose a reproducible endpoint-reconstruction baseline.

This document does not claim a secure one-way function. It does not define a key, message, ciphertext, security game, hardness assumption, or post-quantum primitive.

The chart is
\[
R(a,b,c)=R_z(c)R_y(b)R_x(a),\qquad n=e_3,
\]
with the active support circle certified on \(|a|,|b|<0.1\). For this finite prototype we also restrict \(|c|<0.1\). The unit-radius support-plane centre height is
\[
p_z(a,b)=\cos b\left(1-\frac12\sin a\right).
\]
The horizontal displacement is the line integral of the previously derived \(\mathbb R^2\)-valued one-form \(\mathcal A=A_a da+A_b db+A_c dc\).

## 2. Finite chart coordinates

Each Euler coordinate is represented by a rational half-angle parameter
\[
t=\tan(\theta/2)\in\mathbb Q,\qquad
\sin\theta=\frac{2t}{1+t^2},\quad
\cos\theta=\frac{1-t^2}{1+t^2},\quad
\theta=2\arctan t.
\]
The implementation restricts \(-1/100<t<1/100\), which implies \(|\theta|<0.1\). Thus the trigonometric values are exact rationals, while the angle itself is retained as a named exact \(2\arctan(t)\) term.

A chart state is a triple \((t_a,t_b,t_c)\in\mathbb Q^3\). A control is a pair \((j,t')\), where \(j=0,1,2\) selects the \(a,b,c\) coordinate and \(t'\) is its new half-angle parameter. The other two coordinates remain fixed during that edge.

## 3. Exact edge integrals

Write \(s_a=\sin a\), \(c_a=\cos a\), and similarly for \(b,c\). For an edge changing only \(a\), from \(a_0\) to \(a_1\), define
\[
\Delta a=a_1-a_0,\quad
\Delta s_a=\sin a_1-\sin a_0,\quad
\Delta c_a=\cos a_1-\cos a_0.
\]
Direct integration of the derived coefficients gives
\[
\begin{aligned}
\Delta x_a&=\sin c\left(\Delta a+\tfrac12\Delta c_a\right)
             -\tfrac12\sin b\cos c\,\Delta s_a,\\
\Delta y_a&=-\cos c\left(\Delta a+\tfrac12\Delta c_a\right)
             -\tfrac12\sin b\sin c\,\Delta s_a.
\end{aligned}
\]
The only non-rational part is \(\Delta a=2\arctan(t_{a,1})-2\arctan(t_{a,0})\), represented exactly as a rational linear combination of named arctangent terms.

For an edge changing only \(b\),
\[
\begin{aligned}
\Delta x_b&=\tfrac12(2-\sin a)(\sin b_1-\sin b_0)\cos c,\\
\Delta y_b&=\tfrac12(2-\sin a)(\sin b_1-\sin b_0)\sin c.
\end{aligned}
\]
For an edge changing only \(c\),
\[
\begin{aligned}
\Delta x_c&=\sin b(\tfrac12\sin a-1)(-\Delta c_c)
             +\tfrac12\cos a\,\Delta s_c,\\
\Delta y_c&=\sin b(1-\tfrac12\sin a)\Delta s_c
             -\tfrac12\cos a\,\Delta c_c,
\end{aligned}
\]
where \(\Delta s_c=\sin c_1-\sin c_0\) and \(\Delta c_c=\cos c_1-\cos c_0\).

Consequently every coordinate-edge displacement has an exact formal representation
\[
x=r_x+\sum_t \alpha_t\,2\arctan(t),\qquad
y=r_y+\sum_t \beta_t\,2\arctan(t),
\]
with rational \(r_x,r_y,\alpha_t,\beta_t\) and finitely many rational tokens \(t\).

## 4. Endpoint object and composition

For a finite control word, integrate the coordinate-edge displacements in chronological order. Since the one-form is independent of the horizontal position \((p_x,p_y)\), the horizontal increments add. The final orientation is encoded by the exact rational unit quaternion for
\[
R_z(c)R_y(b)R_x(a),
\]
and the contact height is the rational value \(p_z(a,b)\) above.

The endpoint record therefore contains:
1. the exact rational SU(2) quaternion lift of the final orientation;
2. the two formal exact horizontal displacement expressions;
3. the exact rational support-plane height.

The implementation serializes this record deterministically as ASCII JSON containing integer numerator/denominator pairs. No floating-point value enters the endpoint encoding. A floating evaluation method exists only for independent numerical diagnostics.

### Important equality limitation

The symbolic arctangent representation combines repeated identical tokens, but it does **not** normalize every possible real identity between different arctangent expressions. Therefore its hash key detects syntactically identical formal endpoints, not every mathematically equal endpoint. Collision counts from this prototype are lower bounds on semantic collisions, and a path-reconstruction attack using the key can miss equivalent real endpoints. This is a known limitation, not something to hide.

A later finite-bit model must choose and justify either:
- a canonical algebraic/transcendental representation with a proved equality procedure; or
- a fixed-point endpoint quantization, with explicit rounding, error, and collision analysis.

Neither choice is automatically cryptographically hard.

## 5. Implemented attack baseline

`enumerate_coordinate_path_endpoints` exhaustively enumerates a declared finite control alphabet at a fixed word length. `coordinate_path_preimages` returns all words matching the target's formal endpoint key.

This is deliberately a small-instance correctness and attack baseline. It is exponential in the word length and is not claimed to be an optimized attack. It establishes that the finite path family, endpoint map, exact symbolic arithmetic, deterministic encoding, and equivalent-formal-preimage task are explicit and reproducible.

## 6. Tests and evidence

`tests/test_rolling_path_words.py` checks:
- each of the three exact edge integrals against independent midpoint quadrature;
- the closed \((a,c)\)-rectangle against the curvature-derived holonomy formula;
- exact cancellation of an edge followed by its reverse;
- rational unit norm of the orientation quaternion;
- deterministic endpoint serialization and recovery of a known bounded formal preimage.

Passing tests verify these selected implementation properties. They do not prove the full global rolling model, symbolic equality completeness, a hardness assumption, or security.

## 7. Limitations and next gates

- The chart is local and smooth; segment-contact constraints and point/segment mode transitions are excluded.
- The oloid radius is fixed to one in this implementation; a general radius multiplies all translations by that radius.
- The model is kinematic and prescribed-path; it does not derive a force-driven trajectory.
- The translational one-form is abelian-valued. The rational SU(2) orientation lift is recorded as endpoint orientation, not coupled to translation by a new law.
- The control alphabet and path distribution are not yet security parameters.
- The endpoint exposes orientation, contact height and horizontal displacement; all are public leakage in any future problem.
- Exhaustive reconstruction is only the first attack. Meet-in-the-middle, graph algorithms, symbolic identity reduction, optimization and quantum algorithms remain to be studied.
- A cryptographic primitive remains blocked until a finite semantic equality model, security game, defensible hardness basis, classical/quantum attack analysis and independent cryptanalysis exist.

**Conclusion:** Alpha now has a finite family of mechanically derived coordinate-edge paths and exact symbolic local endpoint integration. This is the next mathematical bridge from the no-slip equations to a finite reconstruction experiment. It is a research testbed, not encryption and not post-quantum cryptography.
