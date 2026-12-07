> **Historical-evidence warning (2026-12-07):** This report's finite-endpoint details and attack measurements refer to the earlier seven-field/168-byte endpoint whose orientation quaternion encoded twice the declared Euler angle. The active implementation now stores the exact rational SO(3) rotation matrix in a 12-field/288-byte endpoint. Treat prior finite-endpoint collision counts, test results and reconstruction campaigns as historical until rerun against the corrected implementation. The underlying local rolling one-form and gauge identity are not changed by this correction.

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

## 4.1 Canonical finite fixed-point endpoint

The symbolic endpoint above remains useful for derivation and exact algebraic checks, but it is not used as the equality relation in the new finite model. The implementation now provides finite_path_endpoint, which maps the bounded control word to a fixed-size tuple of signed integers.

The finite domain is explicitly bounded:

- At most 64 coordinate-edge controls per word.
- Each rational half-angle token is reduced by Python's Fraction representation, has numerator and denominator of at most 16 bits, and satisfies \(|t|<1/100\).
- The starting chart state obeys the same token restrictions.
- Each output scalar uses 128 fractional bits, i.e. scale \(S=2^{128}\).
- Every arctangent is evaluated using the fixed 12-term rational polynomial
  \[
  P_{12}(t)=\sum_{k=0}^{11}\frac{(-1)^k t^{2k+1}}{2k+1}.
  \]
  The result is rounded to the nearest integer after multiplication by \(S\), with ties to even.

The exact rational quaternion and contact height are also rounded to the same fixed-point grid. The finite endpoint is therefore the integer tuple
\[
\bigl(\operatorname{rnd}(S q_0),\ldots,\operatorname{rnd}(S q_3),
\operatorname{rnd}(S x_{12}),\operatorname{rnd}(S y_{12}),
\operatorname{rnd}(S h)\bigr),
\]
where \(x_{12},y_{12}\) use the specified rational arctangent polynomial. Equality is ordinary equality of these seven integers. Its canonical byte encoding is exactly 168 bytes: seven signed 192-bit two's-complement integers, big-endian, in the order shown above. Values outside the signed 192-bit range are rejected. The JSON-shaped canonical_data() form is diagnostic only and is not the canonical byte encoding. The strict decoder `from_canonical_bytes` accepts only a 168-byte `bytes` object and round-trips the seven signed fields.

This is a **defined finite approximation map**, not a claim that the rounded values equal the exact real mechanical endpoint. For \(|t|<1/100\), the alternating-series bound is
\[
|\arctan(t)-P_{12}(t)|\leq
\frac{|t|^{25}}{25}.
\]
For a path of at most 64 edges, the implementation computes the exact rational sum of the coefficient-weighted remainder bounds and refuses to encode if it is not below \(1/(2S)\) for either translation coordinate. Thus the arctangent truncation contributes less than half a fixed-point unit; nearest/ties-to-even rounding contributes at most another half unit. The total translation error relative to the exact real endpoint is consequently strictly below one output unit \(S^{-1}\). Quaternion and height rounding errors are at most \(1/(2S)\) componentwise.

The approximation and its bounds are part of the function definition. This removes the earlier *semantic equality of symbolic arctangent expressions* blocker for this finite experiment, but introduces quantization collisions by design. On the declared domain, each a-edge contributes at most two arctangent coefficients of magnitude at most one per translation coordinate, so the sum of absolute coefficients is at most 128 over 64 edges. Thus each translation remainder is bounded above by
\[
256(1/100)^{25}/25<1.1\times10^{-49},
\]
which is far below \(1/(2S)\approx1.47\times10^{-39}\). Also, using \(|\Delta\theta|<0.2\), \(|\Delta\sin|,|\Delta\cos|\le2\), and trigonometric magnitudes at most one, each coordinate-edge translation component is below 4 in magnitude; the 64-edge sum is below 256. Orientation components and contact height have magnitude below 2. Therefore every valid-domain output fits comfortably in signed 192-bit fields, and the overflow check is a defensive invariant. Such collisions are not automatically a weakness or a strength; their rate and exploitable structure must be measured. The map is many-to-one even before any cryptographic interpretation, and no hardness follows from fixed-point encoding.


## 4.2 Exact adjacent same-axis reduction

If two consecutive coordinate-edge controls change the same Euler coordinate, with the other two coordinates fixed, their line integrals telescope:
[
int_{	heta_0}^{	heta_1} A_j,d	heta_j+
int_{	heta_1}^{	heta_2} A_j,d	heta_j
=
int_{	heta_0}^{	heta_2} A_j,d	heta_j.
]
The intermediate waypoint can therefore be removed without changing the exact symbolic endpoint. The function `reduce_consecutive_same_axis_controls` repeatedly applies this rewrite and returns a word with no adjacent equal axes. This is an exact local path-equivalence reduction, not a heuristic. It does not claim a unique normal form under all possible path identities.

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
- The endpoint exposes quantized orientation, contact height and horizontal displacement; all are public leakage in any future problem.
- The fixed-point map is a deterministic finite function, but quantization collisions must be measured and may make reconstruction easier.
- Exhaustive reconstruction is only the first attack. Meet-in-the-middle, graph algorithms, symbolic identity reduction, optimization and quantum algorithms remain to be studied.
- A finite endpoint equality model now exists for the declared bounded domain. A cryptographic primitive remains blocked until collision and reconstruction attacks, a security game, a defensible hardness basis, classical/quantum attack analysis and independent cryptanalysis are completed.

**Conclusion:** Alpha now has both an exact symbolic derivation layer and a canonical 128-bit fixed-point endpoint map on a bounded finite path domain. This closes the finite endpoint-equality specification gate for that domain. It does not establish one-wayness, hardness, encryption or post-quantum security.
