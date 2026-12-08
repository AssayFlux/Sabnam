> **Revalidation update (2026-12-07):** The finite endpoint now stores the exact rational SO(3) matrix in a 12-field/288-byte record. The corrected collision and reconstruction campaigns passed; see [orientation endpoint correction and revalidation](ORIENTATION_ENDPOINT_CORRECTION_AND_REVALIDATION.md). The local rolling one-form and gauge identity are unchanged.

# Stage 3 — Information Surviving Gauge Reduction

**Branch:** \`Publication/Cryptographic-Capabilities/v0.1.1\`  
**Date:** 2026-12-07  
**Status:** completed for the declared smooth point-contact chart and the current finite endpoint interface; global/hybrid and augmented cryptographic interfaces are not claimed  
**Decision:** NO-GO for a cryptographic primitive  
**Formula policy:** preserves the existing SABNAM rolling connection; no replacement formula or arbitrary SU(2) coupling is introduced

## 1. Scope and inputs

Stage 3 answers a narrow question: given the already-defined coordinate-edge path family on the certified smooth point-contact chart, what information about a control word survives in the public endpoint?

The scope is the existing chart
\[
R(a,b,c)=R_z(c)R_y(b)R_x(a),\qquad |a|,|b|,|c|<0.1,
\]
with rational half-angle parameters \(u=\tan(a/2)\), \(v=\tan(b/2)\), \(w=\tan(c/2)\), the existing local translational one-form, and the existing finite endpoint encoding. It does not extend the finite path API through segment contact, mode switches, or a global contact atlas.

Let a control word be \(W\), its initial chart state \(q_0\), its final state \(q_f=(a_f,b_f,c_f)\), and let its coordinate-edge path be \(\gamma_W\).

## 2. Gauge factorization: exact information map

The verified one-form identity is
\[
\mathcal A=d\Phi+
\begin{pmatrix}\sin c\\-\cos c\end{pmatrix}da,
\]
where
\[
\Phi(a,b,c)=\frac12
\begin{pmatrix}
(2-\sin a)\sin b\cos c+\cos a\sin c\\
(2-\sin a)\sin b\sin c-\cos a\cos c
\end{pmatrix}.
\]

Consequently the ideal horizontal translation is
\[
\Delta p_\parallel(W)=\Phi(q_f)-\Phi(q_0)+
\int_{\gamma_W}
\begin{pmatrix}\sin c\\-\cos c\end{pmatrix}da.
\]

For each distinct \(c\)-level \(\gamma_j\) visited by an \(a\)-coordinate edge, define
\[
\delta_j(W)=\sum_{\substack{a\text{-edges }e\\c(e)=\gamma_j}}
\big(a_{\mathrm{end}}(e)-a_{\mathrm{start}}(e)\big).
\]
Then
\[
\Delta p_\parallel(W)-\big(\Phi(q_f)-\Phi(q_0)\big)
=\sum_{j=1}^{m}
\begin{pmatrix}\sin\gamma_j\\-\cos\gamma_j\end{pmatrix}
\delta_j(W).
\]

The final net \(a\)-change supplies the additional identity
\[
\sum_{j=1}^{m}\delta_j(W)=a_f-a_0.
\]

Thus the path history does **not** enter the endpoint as an arbitrary sequence of controls. It factors through the reduced signature
\[
S(W)=\big(q_f,\delta_1(W),\ldots,\delta_m(W)\big),
\]
and the public ideal endpoint uses the reduced signature only through the two weighted translation sums. In particular:

- \(b\)-edge history contributes only through the endpoint potential and final state;
- \(c\)-edge history contributes to the path-dependent term only by determining the \(c\)-level at which each \(a\)-increment occurs;
- the order of edges is not independently visible once final state and all level-wise net increments are fixed;
- opposite or repeated increments at the same \(c\)-level cancel in \(\delta_j\).

This is an exact factorization on the declared chart, not a claim that every abstract signature is realizable by a legal word.

## 3. Kernel and equivalence relation

For fixed public start state, alphabet, and word length, define ideal endpoint equivalence by
\[
W\sim_{\mathrm{ideal}}W'
\iff
q_f(W)=q_f(W')
\ \land\
\sum_j v(\gamma_j)\delta_j(W)
=\sum_j v(\gamma_j)\delta_j(W'),
\quad
v(c)=(\sin c,-\cos c)^T.
\]

This is the exact kernel relation of the ideal endpoint map within this path family: two words are equivalent precisely when their final orientation and horizontal translation agree. Contact height is a deterministic function of the final orientation and support branch in this chart, so appending it does not split these equivalence classes.

A stronger sufficient condition is equality of every \(\delta_j\) together with \(q_f\). It is not necessary when the weighted sums have a nontrivial kernel: distinct level-wise signatures can still produce the same two translation coordinates.

For the current finite endpoint API, the operational equivalence relation is exact encoded-output equality:
\[
W\sim_{\mathrm{finite}}W'
\iff
\operatorname{Encode}(E(W))=\operatorname{Encode}(E(W')).
\]
Here \(E\) is the specified bounded approximate endpoint and \(\operatorname{Encode}\) is its canonical fixed-width integer serialization. This relation is what the reconstruction attack verifies. It must not be confused with exact equality of ideal real-valued endpoints. Quantization can merge additional ideal endpoints.

The adversarial preimage objective is therefore equivalence-based: produce any valid same-length \(W'\) in the target's finite equivalence class. Recovering the originally sampled word is not required.

## 4. Linear leakage and rank

For a known set of \(m\) distinct \(c\)-levels, put
\[
M_m=
\begin{pmatrix}
\sin\gamma_1&\cdots&\sin\gamma_m\\
-\cos\gamma_1&\cdots&-\cos\gamma_m\\
1&\cdots&1
\end{pmatrix}.
\]
The public translation after subtracting the known endpoint potential, together with the known net \(a\)-change, gives
\[
M_m\delta=
\begin{pmatrix}
\Delta p_x-\Delta\Phi_x\\
\Delta p_y-\Delta\Phi_y\\
a_f-a_0
\end{pmatrix}.
\]

Since \(M_m\) has only three rows,
\[
\operatorname{rank}(M_m)\leq 3,\qquad
\dim\ker(M_m)\geq m-3
\quad(m>3).
\]
This is an information-theoretic linear underdetermination of the level-sum vector when more than three levels are present. It does **not** by itself prove that every nullspace vector is realizable by a legal control word or that the discrete preimage search is easy. Those are separate reachability and algorithmic questions.

For the restricted three-level attack with half-angle parameters \((-t,0,+t)\), the exact rational matrix is
\[
M_3=
\begin{pmatrix}
-\frac{2t}{1+t^2}&0&\frac{2t}{1+t^2}\\
-\frac{1-t^2}{1+t^2}&-1&-\frac{1-t^2}{1+t^2}\\
1&1&1
\end{pmatrix},
\qquad
\det M_3=\frac{8t^3}{(1+t^2)^2}.
\]
For every nonzero \(t\) in the declared domain this determinant is nonzero. At \(t=1/5000\), the restricted level-sum system is therefore exactly invertible over the rationals (before accounting for finite-output rounding). This explains the algebraic count-recovery step in the existing six-control attack; it is not a new formula.

The existing attack propagates the specified fixed-point rounding error through this inverse and accepts recovered integer counts only when the uncertainty is below its conservative threshold. It then performs bounded same-length witness construction and verifies all seven endpoint integers exactly. The reported 88/88 reconstructions through length eight and exhaustive length-four coverage remain bounded evidence for that declared family, not a universal theorem for arbitrary alphabets.

## 5. Public-output leakage inventory

| Public field / observable | What it reveals | Redundancy or limitation |
|---|---|---|
| Final orientation quaternion | Final \(SO(3)\) orientation (up to the quaternion sign convention) | In the certified local Euler chart it identifies the final orientation; it does not reveal the whole path |
| Horizontal translation | Two weighted sums of level-wise \(a\)-increments, plus the known endpoint-potential difference | Finite encoding rounds these values; it is not a hidden path transcript |
| Contact height | The support height at the final orientation on the declared branch | Deterministic from final orientation and branch; no independent path-history entropy |
| Final Euler state, if separately published | The chart coordinates \(q_f\) | Redundant with orientation locally, but publishing it removes representation ambiguity |
| Contact mode / support branch metadata | Which support branch or tie mode is declared | Additional public leakage; not included as secret entropy |
| Word length, alphabet and start state | Search domain and constraints | Required public context for the stated preimage game; can substantially constrain reconstruction |
| Fixed-point precision, rounding and serialized tuple | Exact finite equality relation and quantization cells | Quantization may add collisions; precision is not a secret key |
| SU(2) conjugation output \(UXU^\dagger\), if used separately | Similarity invariants such as trace, determinant and eigenvalue multiset | If \(U\) is public/known, the conjugation is efficiently invertible; this is not a derived coupling to rolling |

The quaternion sign is a representation redundancy: \(q\) and \(-q\) represent the same rotation. The current canonical implementation may choose one representation, but an abstract \(SO(3)\) endpoint comparison must identify the pair.

The trace/determinant/eigenvalue row concerns the separately implemented matrix-conjugation operation only. It must not be silently combined with the rolling endpoint: the project has no uniquely derived geometric SU(2) coupling.

## 6. What the current attacks establish

The evidence already present in this branch is consistent with the information map above:

1. Gauge-signature reconstruction recovered a same-length preimage for every distinct output in the complete six-control length-one, two and three census: \(6+22+46=74\) targets.
2. Longer-path campaign reconstructed all 70 distinct length-four endpoints and deterministic samples at lengths five through eight: 88/88 targets.
3. The generic state-aware DP campaign recovered tested 12-control and 18-control examples with exact finite-endpoint verification.
4. For a fixed finite rational alphabet, the formal state-aware DP has a state description whose number of coordinate states is constant and whose accumulated rational/formal counters grow polynomially with path length (with degree depending on the fixed alphabet and representation). This is a fixed-alphabet observation, not a uniform polynomial bound when the alphabet itself grows.

These results reject preimage-resistance claims for the tested fixed-alphabet finite candidates. They do not prove every possible future mechanics-derived family insecure.

## 7. Important boundaries and unresolved cases

- The finite endpoint has fixed output width and a hard maximum word length of 64. Those constants do not define an asymptotic security parameter.
- The exact symbolic arctangent representation is a formal syntax, not a complete canonical decision procedure for all real identities. The finite API avoids this ambiguity by defining byte/integer equality.
- For more than three \(c\)-levels, the linear system is underdetermined, but legal-word reachability, integer constraints, and finite rounding must be analyzed before claiming a constructive attack or hardness.
- The current gauge identity is local to the certified smooth point-contact chart. No Stage 3 conclusion is made across segment-contact transitions or the global hybrid path model.
- Additional public metadata can only refine or preserve the observer's information; it cannot be counted as secret entropy.
- No security conclusion is drawn from chaos, numerical sensitivity, large raw word counts, or the number of syntactic paths.

## 8. Stage 3 decision

**Stage 3 exit gate: PASS, scoped to the current local path family and finite endpoint interface.**

The candidate information map, ideal endpoint kernel relation, operational finite-output equivalence relation, rank bound, restricted three-level inversion condition, and public leakage inventory are now explicit. Existing reconstruction experiments are interpreted against this map.

**Cryptographic decision remains NO-GO.** The Stage 3 result strengthens the negative assessment of the current fixed-alphabet candidate. It does not establish a new hard problem, a primitive, a security reduction, or post-quantum security.

## 9. Reproduction and evidence

Existing attack implementations and tests:
- \`src/sabnam/rolling_path_words.py\`
- \`src/sabnam/rolling_path_attacks.py\`
- \`tests/test_rolling_path_words.py\`
- [Step 5 — Exact gauge reduction](STEP_5_GAUGE_REDUCTION.md)
- [Step 6 — Gauge-signature reconstruction](STEP_6_GAUGE_SIGNATURE_RECONSTRUCTION.md)
- [Step 7 — Longer-path reconstruction scaling](STEP_7_RECONSTRUCTION_SCALING.md)
- [Security gate status](SECURITY_GATE_STATUS.md)

The determinant identity above was independently checked by exact symbolic algebra and is also directly verifiable by expanding the displayed rational \(3\\times3\) determinant. The conclusions are mathematical characterization plus bounded software evidence; no external cryptographer review or formal machine-checked proof certificate is claimed.


## 10. Subsequent hybrid path-class result (outside the Stage 3 finite interface)

The Stage 3 conclusions above remain scoped to the smooth point-contact chart and the declared finite endpoint interface. A separate later hybrid audit establishes that the fixed-plane contact-pose set is homeomorphic to \(SO(3)\times\mathbb R^2\), with
\[
\pi_1(\mathcal C_n)\cong\mathbb Z_2.
\]
Both topological loop classes have admissible hybrid no-slip representatives. In particular, a point-contact \(2\pi\) spin loop returns to the same \(SE(3)\) pose but changes the fundamental \(SU(2)\) lift by \(-I\). A local grazing excursion connects this loop to the segment tie stratum, producing equal pose endpoints with opposite spinor-lift signs.

This is not a contradiction of the local gauge-reduction factorization: the latter does not include hybrid switching or the fundamental spinor sheet. The existing direct SU(2) lift API can retain the sign; the adjoint matrix-conjugation output erases it. If the lift is included in the public endpoint, the bit is explicitly visible; if omitted, the pose map is ambiguous. The bit is elementary and does not provide cryptographic hardness.

Full derivation: [HYBRID_SPINOR_PATH_CLASS_AUDIT.md](HYBRID_SPINOR_PATH_CLASS_AUDIT.md). The finite point-contact Stage 3 NO-GO and its scope are unchanged.
