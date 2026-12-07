# Stage 4 — Parameterized Finite Problem Definition and Feasibility

**Revalidation note (2026-12-07):** A later deep audit found the previous finite endpoint orientation quaternion encoded twice the declared Euler angle. The implementation now uses an exact rational SO(3) matrix and a 288-byte endpoint. All attack and benchmark claims from the previous seven-field/168-byte encoding are historical until rerun against this corrected endpoint. The abstract gauge-reduction and fixed-alphabet formal-state analysis are unaffected; finite endpoint counts and attack results require revalidation.


**Date:** 2026-12-07  
**Controlled branch:** \`Publication/Cryptographic-Capabilities/v0.1.1\`  
**Stage status:** PASS as a negative feasibility assessment and specification audit  
**Candidate decision:** NO-GO — no defensible asymptotic hard problem is established by the current SABNAM finite endpoint  
**Formula policy:** retain the existing rolling connection and endpoint map; do not invent a replacement formula or an arbitrary internal-state coupling

## 1. Question and decision standard

Stage 4 asks whether the existing mechanics-derived endpoint can be stated as a scalable finite computational problem with:
- a security parameter \(\lambda\);
- public parameter generation and an input distribution;
- a precise target and equivalent-preimage relation;
- a growing domain/output interface;
- a meaningful asymptotic cost model; and
- a plausible route to a hardness assumption that is not contradicted by known algorithms.

A finite API with large integers is not enough. Nor is an alphabet that happens to be large. A valid parameterized problem must specify how all relevant dimensions grow with \(\lambda\), and its security claim must survive algorithms that exploit the exact gauge factorization.

**Result:** the current implementation does not satisfy this standard. A formal parameterized *family of endpoint inversion tasks* can be written down, but the family is either fixed-dimensional (and has a polynomial formal-state DP upper bound as path length grows) or allows dimensions to grow without any demonstrated hardness. The existing fixed 288-byte, maximum-64-edge API is not an asymptotic family.

## 2. Current finite map: exact interface, no security parameter

The current finite interface is defined on:
- at most 64 coordinate-edge controls;
- reduced rational half-angle tokens with numerator and denominator bounded to 16 bits and \(|t|<1/100\);
- a fixed 12-term rational arctangent approximation;
- 128 fractional output bits with nearest/ties-to-even rounding;
- twelve signed 192-bit integer fields; and
- exactly 288 canonical output bytes.

This is a deterministic bounded function
\[
E_{\mathrm{fin}}:\mathcal W_{\le64}\longrightarrow\{0,1\}^{1344},
\]
where \(\mathcal W_{\le64}\) is the finite legal-word set determined by the published token alphabet/domain and initial-state rules. The inversion relation is
\[
\mathsf{Pre}_{\mathrm{fin}}(y)=
\{W\in\mathcal W_{\le64}: E_{\mathrm{fin}}(W)=y\}.
\]
The natural preimage task is: given a valid \(y\) and public instance data, return any \(W'\in\mathcal W_{\le64}\) with \(E_{\mathrm{fin}}(W')=y\). It is an equivalent-preimage task, not recovery of the original sampled word.

This is a well-defined finite relation, but it has no asymptotic security parameter. The maximum word length, output width, precision and token bounds are constants. Increasing an internal loop bound or changing one constant experimentally does not by itself define a uniform family.

## 3. A parameterized abstraction — definition, not a security proposal

For analysis only, define a family of public instances
\[
I_\lambda=(\mathcal A_\lambda,q_{0,\lambda},L_\lambda,\ell_\lambda,\mathsf{Enc}_\lambda),
\]
where:
- \(\lambda\in\mathbb N\) is the proposed security parameter;
- \(\mathcal A_\lambda\) is a finite rational coordinate-control alphabet;
- \(q_{0,\lambda}\) is a valid public initial chart state;
- \(L_\lambda\) is the maximum word length, and \(\ell_\lambda\in\{0,\ldots,L_\lambda\}\) is the publicly declared target word length; and
- \(\mathsf{Enc}_\lambda\) specifies the deterministic endpoint approximation, precision, canonical serialization and overflow/failure rules.

A sampler \(\mathsf{Sample}(1^\lambda)\) must specify how \(I_\lambda\), including the public target length \(\ell_\lambda\), a word \(W\) of exactly that length, and any auxiliary public data are generated. The target is
\[
y=\mathsf{Enc}_\lambda(E(W)).
\]
The equivalent-preimage search relation is
\[
R_\lambda(I_\lambda,y,W')=1
\iff
W'\in\mathcal W(I_\lambda)
\land |W'|=\ell_\lambda
\land \mathsf{Enc}_\lambda(E(W'))=y.
\]
If variable-length inversion is intended, the public length field and length condition must instead be removed explicitly. The choice changes the problem and must not be left implicit.

A one-wayness experiment would sample \((I_\lambda,W)\), publish \((I_\lambda,y)\), and give an adversary the task of outputting any \(W'\) accepted by \(R_\lambda\). Success probability must be measured over the declared sampler and adversary randomness. This defines a search experiment only; it does not establish that success is negligible for any adversary.

### Required scaling specification

A viable proposal would have to state explicit functions for:
\[
|\mathcal A_\lambda|,\quad
\text{number of independent rational parameters }d_\lambda,\quad
L_\lambda,\quad
\text{token bit length},\quad
\text{output bit length},\quad
\text{precision}.
\]
It must also specify whether the initial state and alphabet are public, secret, or generated from a key. For the present branch they are treated as public instance data; treating them as secret would define a different scheme and require a key-generation/security model that does not currently exist.

No such growth rule is justified by the current geometry. In particular, the fixed finite implementation does not define one.

## 4. Known algorithmic upper bound and scaling obstruction

For a fixed finite rational alphabet and fixed public start state, the exact-formal state-aware dynamic program merges prefixes having the same current Euler state and the same formal accumulated translation syntax.

Let \(P\) be the finite set of rational half-angle tokens and let \(d=1+|P|\) be the coefficient dimension for one translation coordinate in the exact formal representation. Choose a common denominator for the finite edge coefficient set. After \(L\) edges, each scaled coefficient is an integer of magnitude at most \(C L\), for a constant \(C\) depending on the fixed alphabet. Thus the number of formal coefficient vectors per coordinate is at most
\[
(2CL+1)^d.
\]
For two translation coordinates, the number of formal translation pairs is at most
\[
(2CL+1)^{2d}.
\]
The current Euler state has only finitely many values for a fixed alphabet. Therefore the number of DP states is bounded by
\[
O(L^{2d})
\]
for each fixed alphabet, with the degree depending on that alphabet. This is a polynomial-in-\(L\) upper bound for the exact-formal DP model. The finite endpoint can be evaluated on retained witnesses and compared using its canonical integer encoding.

Important qualifications:
1. The bound is not uniform when \(d=d_\lambda\) grows with \(\lambda\).
2. The degree can become large; the bound alone is not a practical runtime estimate for every parameter choice.
3. Formal-syntax merging is sound for identical formal expressions but is not a complete semantic equality oracle for all real arctangent identities.
4. Finite endpoint quantization can merge additional outputs; the existing attacks verify final candidates using the actual finite endpoint function.
5. The per-layer state cap is a resource guard, not a hardness result.
6. The current finite API has \(L\le64\), so the asymptotic statement is an analysis of the natural unbounded-length extension of the fixed-alphabet formal model, not a property established by running the bounded API at arbitrary lengths.

For a growing alphabet, the state bound becomes roughly \(L^{2d_\lambda}\) under the same coefficient argument. This may be superpolynomial in \(\lambda\), but a large state bound is not a lower bound on all algorithms. Gauge inversion, integer/lattice methods, meet-in-the-middle, optimization, algebraic structure, and quantum algorithms may do better. No reduction or lower bound is known.

## 5. Existing measured attacks and their implication

The current reports provide concrete negative evidence:
- Six-control census: 6, 36, 216 and 1,296 words at lengths 1–4 yield 6, 22, 46 and 70 distinct finite endpoints.
- Gauge reconstruction: all 70 distinct length-four endpoints and deterministic samples through length eight were reconstructed with same-length witnesses (88/88 reported targets).
- Generic fixed-alphabet DP: tested 12-control length-five and 18-control length-four targets were reconstructed and their complete finite endpoint tuples verified.
- The exact three-level signature matrix used in the restricted gauge attack has nonzero determinant for its tested nonzero parameter, so its reduced level sums can be recovered before bounded witness search.

These observations reject preimage-resistance claims for the tested constructions. They are not a universal impossibility theorem for every possible family built from the same mechanics.

## 6. Parameterization options considered

| Proposal | Mathematical status | Stage 4 assessment |
|---|---|---|
| Increase only maximum path length, keep alphabet fixed | Fixed-dimension formal DP has polynomial state upper bound in length | Reject as a hardness basis |
| Increase output precision only | Changes quantization/collision behavior; does not remove the exact gauge factorization | Reject as a hardness basis |
| Increase fixed rational token bit width | Changes constants and coefficient magnitudes; does not by itself provide a proven hard problem | No-go absent a new attack analysis and reduction |
| Grow alphabet and independent rational parameter dimension with \(\lambda\) | Escapes the fixed-dimension polynomial-degree statement, but creates no lower bound or hardness assumption | Open mathematical research question; not a candidate yet |
| Hide alphabet/start data as a key | Changes public-instance search into a keyed problem and changes the threat model | Not supported by present derivation; would require a justified key-generation mechanism and security game |
| Add a separate SU(2) coupling | No unique coupling is derived by the existing mechanics | Prohibited as an arbitrary patch |

No option in this table currently yields a defensible cryptographic candidate.

## 7. Required evidence before Stage 5 can claim meaningful progress

Stage 5 may proceed as adversarial research against the explicitly defined finite family, but it must not be described as security validation. To reopen candidate selection, a proposed \(\lambda\)-family must supply:

1. A derivation from the existing mechanics of the alphabet/parameter growth rule, not arbitrary dimension inflation.
2. A sampler and precise input distribution.
3. Exact public/secret data boundaries and a key-generation algorithm if any data are secret.
4. A canonical finite encoding for every \(\lambda\), with bit complexity and failure behavior.
5. A formally stated equivalent-preimage or other primitive-specific security game.
6. Gauge, DP, algebraic, lattice, optimization, meet-in-the-middle, classical and quantum attack baselines parameterized by \(\lambda\).
7. A candidate-specific reduction or a clearly identified and independently scrutinized hardness assumption.
8. Independent cryptographic review.

## 8. Stage 4 exit decision

**Stage 4 passes as a complete parameterization and feasibility audit with a negative candidate decision.**

The current finite relation, equivalent-preimage objective, required security-parameter fields, fixed-alphabet DP upper bound, growing-dimension limitation, measured attack implications and candidate-selection criteria are now explicit.

**No cryptographic candidate passes Stage 4.** The correct decision is to retain the existing formula, preserve the negative result, and not proceed to primitive design. A growing-dimension family may be investigated only if the original mechanics independently dictates a principled scaling rule. No such rule is currently established.

Stage 5 can catalogue and extend attacks against the declared finite family and any explicitly labelled research variants. It cannot turn a failed candidate into a secure one by changing parameters without a new mathematical justification.

## 9. Reproduction sources

- [Stage 3 — Information surviving gauge reduction](STAGE_3_INFORMATION_SURVIVING_GAUGE_REDUCTION.md)
- [Finite rolling-path encoding specification](FINITE_ROLLING_PATH_ENCODING_ALPHA.md)
- [Step 7 — Reconstruction scaling](STEP_7_RECONSTRUCTION_SCALING.md)
- [Step 8 — Generic fixed-alphabet DP preimage attack](STEP_8_GENERIC_DP_PREIMAGE_ATTACK.md)
- [Security gate status](SECURITY_GATE_STATUS.md)
- Implementation: \`src/sabnam/rolling_path_words.py\`, \`src/sabnam/rolling_path_attacks.py\`
- Tests: \`tests/test_rolling_path_words.py\`

The analysis is a mathematical specification and algorithmic upper-bound argument plus bounded empirical evidence. It is not a formal proof of cryptographic insecurity for all possible SABNAM-derived families, and no independent cryptographer review or quantum attack analysis is claimed.
