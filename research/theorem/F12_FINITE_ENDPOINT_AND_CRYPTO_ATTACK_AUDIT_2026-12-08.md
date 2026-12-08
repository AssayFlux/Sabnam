# F12 finite endpoint encoding and bounded attack audit

**Controlled branch:** Publication/Novel-Theorem/v0.1.2  
**Audit date:** 2026-12-08  
**Frozen source:** Cryptographic Capabilities v0.1.1, commit 482483f56dfe1ac756e8b1e6987c8b63e32e7830  
**Review class:** exact-algebra and finite-map audit; not cryptographic security review  
**Status:** encoding arithmetic and bounded attack equations re-derived; broad semantic equivalence, security and protocol design remain open/NO-GO

## 1. Keep the three mathematical objects separate

The repository contains four distinct objects that must not be conflated:

1. A local smooth point-contact rolling connection on one strict support chart.
2. An exact symbolic path endpoint whose translation contains rational linear combinations of formal \(2\arctan(t)\) terms.
3. The **frozen Alpha** 168-byte finite endpoint map, which stores a quantized quaternion and is invalid as the declared physical orientation.
4. The **frozen Cryptographic-Capabilities** 288-byte matrix payload, which stores a quantized rational rotation matrix.
5. The **active theorem-branch schema v1**, which preserves that 288-byte payload and prepends an 8-byte domain magic plus a 2-byte version, for 298 bytes total. The exact symbolic JSON endpoint is a separate domain- and version-tagged object.

The rational quaternion word group discussed in §4 is a fifth, independent algebraic experiment; it is not the orientation field of either rolling endpoint schema. The finite maps are not the exact real mechanical endpoint. The exact symbolic syntax key is not a complete decision procedure for equality of real arctangent expressions. None of these objects is a cryptographic primitive.

## 2. Exact local endpoint formulas

For a rational half-angle token \(t=\tan(\theta/2)\),
\[
\sin\theta=\frac{2t}{1+t^2},\qquad
\cos\theta=\frac{1-t^2}{1+t^2}.
\]
Therefore the coordinate rotations in \(R=R_z(c)R_y(b)R_x(a)\) are rational matrices when the three half-angle parameters are rational. Their exact product is in \(SO(3,\mathbb Q)\); the code stores nine matrix entries rather than incorrectly claiming a rational unit quaternion.

The chart connection has
\[
\mathcal A=d\Phi+(\sin c,-\cos c)\,da,
\]
where
\[
\Phi_x=(1-\tfrac12\sin a)\sin b\cos c
+\tfrac12\cos a\sin c,
\]
\[
\Phi_y=(1-\tfrac12\sin a)\sin b\sin c
-\tfrac12\cos a\cos c.
\]
Thus the exact path translation is
\[
\Delta p=\Phi(a_f,b_f,c_f)-\Phi(a_0,b_0,c_0)
+\sum_{c_*}(\sin c_*,-\cos c_*)\,\Delta a(c_*),
\]
where \(\Delta a(c_*)\) is the net angular change accumulated on a-edges at the current c-level. Each angular increment is represented formally as a difference of \(2\arctan(t)\) terms. The implementation combines equal rational parameters and rational coefficients, but does not simplify general transcendental identities. Formal-key equality is therefore sound when keys agree and incomplete when keys differ.

The flat-direction rewrite is justified by \(F_{ab}=F_{bc}=0\) on the simply connected chart: b-edges can be moved across a/c edges without changing the integrated translation, then telescoped. The non-flat a/c ordering is preserved. This is a chart-local rewrite, not a complete normal form for all path identities.

## 3. Fixed finite endpoint map

The declared domain is:
- at most 64 controls;
- each reduced rational half-angle parameter has numerator and denominator bit lengths at most 16;
- every parameter satisfies \(|t|<1/100\);
- twelve output scalars are rounded to signed fixed-point integers with scale \(S=2^{128}\).

The arctangent is approximated by the fixed 12-term polynomial
\[
P_{12}(t)=\sum_{j=0}^{11}\frac{(-1)^j t^{2j+1}}{2j+1}.
\]
For \(|t|<1/100\), the alternating-series bound is
\[
|\arctan(t)-P_{12}(t)|
\le\frac{|t|^{25}}{25}.
\]
For an exact scalar \(r+\sum_j c_j 2\arctan(t_j)\), the code uses the conservative error bound
\[
\varepsilon\le
\sum_j |c_j|\frac{2|t_j|^{25}}{25}.
\]
With at most 64 edges, each edge contributes at most two arctangent terms, so the sum of absolute coefficients is at most 128; with all \(|t_j|<10^{-2}\), this gives
\[
\varepsilon<\frac{256}{25}10^{-50}
<\frac{1}{2\cdot2^{128}}.
\]
Thus the assertion that the translation approximation error is below half a fixed-point output unit is valid throughout the declared domain. Nearest/ties-to-even rounding adds at most another half unit, so the stored translation integer differs from the exact real translation rounded at the same scale by at most one integer unit. The finite map itself is deterministic and is defined by the specified Taylor polynomial followed by the specified rounding.

The orientation matrix and contact height are rational on the input domain and are rounded directly. The endpoint record contains 9 orientation integers, 2 translation integers and 1 height integer. Each is serialized as a signed 24-byte big-endian integer, so the canonical byte string is exactly \(12\times24=288\) bytes. The decoder's exact-length check and inverse signed-integer decoding are consistent with that layout.

**Serialization caution:** the 288-byte format has no explicit magic value or version field. The fixed-point scale is present in the JSON-style canonical data but is not serialized into the 288-byte binary string. This is acceptable for the current fixed research format, but any future protocol must add version/domain separation before treating the bytes as a long-lived identifier or cryptographic input.


## 3.1 Frozen source formats and active theorem-branch policy

The frozen Alpha commit contains two distinct serializations in its historical `src/sabnam/rolling_path_words.py`:

- `RollingPathEndpoint.canonical_bytes()` emits variable-length canonical JSON for the exact formal endpoint: a rational (SO(3)) matrix, two formal symbolic translation scalars and rational contact height.
- `FiniteRollingPathEndpoint.canonical_bytes()` emits exactly **168 bytes**: four quantized quaternion integers, two quantized translation integers and one quantized height integer, each a signed 24-byte big-endian integer.

The frozen Cryptographic-Capabilities v0.1.1 implementation replaces the invalid quaternion orientation field with nine exact rational (SO(3)) matrix entries. Its finite binary **payload** is 288 bytes (12 signed 24-byte integers). These two frozen source formats are not byte-compatible and must remain separately identified in provenance.

The active theorem-branch policy is now explicit:
- Frozen Alpha commit `26d10410c1a5a51f8ca1a58b8d2a1ba42921ed1f`: historical 168-byte quaternion format; rejected as a physical orientation encoding.
- Frozen Cryptographic-Capabilities commit `482483f56dfe1ac756e8b1e6987c8b63e32e7830`: historical 288-byte matrix payload without a header.
- Active theorem branch: schema-v1 298-byte binary envelope (10-byte domain/version header plus the 288-byte matrix payload), and separately domain/version-tagged exact-symbolic JSON.

The historical Alpha source remains unchanged and recoverable from its frozen commit. It is not the active theorem-branch root implementation. The current active root uses the matrix representation and the versioned envelope. The active schema choice is therefore reconciled; the old source formats remain as provenance, not competing active schemas.

### 3.2 Critical Alpha quaternion orientation error

The Alpha-root implementation's `orientation_quaternion` is **mathematically incorrect for its stated Euler orientation**. For \(t=\tan(\theta/2)\), `_sin_cos_half_parameter(t)` returns \((\sin\theta,\cos\theta)\). But `_axis_quaternion` assigns
\[
q_{\rm code}=(\cos\theta,\sin\theta\,\hat e_i).
\]
Under the standard unit-quaternion double cover, a quaternion \((\cos\phi,\sin\phi\,\hat e_i)\) represents a spatial rotation by \(2\phi\). Therefore the Alpha code represents
\[
R_z(2c)R_y(2b)R_x(2a),
\]
not its documented \(R_z(c)R_y(b)R_x(a)\). The multiplication order \(q_zq_yq_x\) is consistent; the half-angle supplied to each quaternion factor is not.

The correct factor for a physical rotation by \(\theta\) is
\[
q_{\rm correct}=
\left(\cos\frac\theta2,\sin\frac\theta2\,\hat e_i\right).
\]
For rational \(t=\tan(\theta/2)\), these components are generally
\[
\cos\frac\theta2=\frac1{\sqrt{1+t^2}},\qquad
\sin\frac\theta2=\frac{t}{\sqrt{1+t^2}},
\]
which are not generally rational. Thus the Alpha implementation cannot keep its claimed exact-rational quaternion representation on this token domain without changing the number field or changing the orientation representation.

The Alpha test `test_orientation_quaternion_is_exact_unit_quaternion` checks only \(\|q\|=1\); it does not compare the represented rotation with \(R_z(c)R_y(b)R_x(a)\). The other Alpha endpoint tests use closed paths or same-final-state comparisons, which do not expose the factor-of-two error.

The later Cryptographic-Capabilities version corrects this representation by storing the exact rational \(SO(3)\) matrix. Its `orientation_matrix` uses the rational \(\sin\theta,\cos\theta\) entries directly, and its tests check exact row orthonormality, determinant \(+1\), and the explicit \(R_z(c)R_y(b)R_x(a)\) matrix. This is a substantive mathematical correction, not just a serialization-width change.

**Disposition:** the Alpha-root exact symbolic quaternion field and 168-byte finite quaternion field are **needs correction / invalid as physical orientation encodings**. Their translation and contact-height formulas may still be correct independently, but the combined endpoint does not faithfully encode the stated pose. The 288-byte matrix representation is the correct representation among the two audited versions. It represents only the final \(SO(3)\) orientation matrix, not a pathwise \(SU(2)\) lift. Therefore it cannot preserve the central spinor sign of a loop whose \(SO(3)\) endpoint is the identity. The Alpha quaternion is neither a correct Euler orientation nor a pathwise lift; the separate rational-quaternion word experiment in §4 is not mechanically coupled to the rolling path. The Alpha branch remains frozen and unchanged. Its 168-byte collision result is a statement about that historical finite map only; it is not evidence that the map correctly encodes physical pose. The active theorem-branch matrix schema retains a corresponding same-axis collision regression, now exercised through the versioned 298-byte envelope.

## 4. Rational quaternion experiment and exact group composition

For \((a,b,c)\in\mathbb Q^3\), with \(s=a^2+b^2+c^2\), the stereographic map
\[
q=\left(\frac{1-s}{1+s},
\frac{2a}{1+s},\frac{2b}{1+s},\frac{2c}{1+s}\right)
\]
satisfies \(\|q\|^2=1\) exactly. Hamilton multiplication is associative, and for unit quaternions the conjugate \(q^*=(q_0,-q_1,-q_2,-q_3)\) is the inverse. With chronological word \((i_1,\ldots,i_L)\), the endpoint is
\[
q_{i_L}\cdots q_{i_1}.
\]
The implementation follows that order. Exact exhaustive enumeration and meet-in-the-middle are valid for the finite quaternion alphabet; the meet-in-the-middle split uses \(S=target\,P^{-1}\).

The bounded generator-order routine returns an order only if an identity power is found within the supplied limit. A `None` result is not a proof of infinite order. The exact two-generator translation attack solves a 2×2 rational linear system (or its fixed-length count equation) and returns an equivalent word in the translation-only abelian model. It is a polynomial-time attack on that deliberately restricted model.

## 5. Bounded reconstruction attacks

The three-c-level reconstruction attack uses the gauge-reduced signature. Under its explicit restrictions \(a\in\{-t,0,t\}\), exactly three c-levels, a nonsingular 3×3 coefficient matrix, and a target produced by the declared finite map, it:
1. recovers a unique final Euler state from the quantized orientation among the finite candidate coordinate values;
2. subtracts the exact endpoint potential from the two quantized translation coordinates;
3. inverts the rational matrix with rows \((\sin c_j)_j\), \((-\cos c_j)_j\), and \((1)_j\);
4. recovers integer net a-angle counts using the fixed Taylor angle increment;
5. propagates the two fixed-point rounding errors through the exact inverse and requires the count uncertainty to be below one quarter;
6. uses a bounded state-aware DP to find a same-length word;
7. recomputes the endpoint and checks exact finite-key equality.

The count-error bound is the row sum of the absolute first two inverse-matrix coefficients divided by \(2S\) and by the positive Taylor step. The third equation (total a-change) is exact under the same finite Taylor convention. The algorithm's final bit-for-bit re-evaluation is the decisive correctness check.

The generic state-aware DP merges only equal current Euler states and equal exact formal accumulated translations. This is a sound merge for future coordinate-edge costs in the implemented formal representation. It is not a complete semantic equality merge for arbitrary real arctangent expressions and can still grow exponentially; its state cap is a real failure boundary, not an extrapolation license.

## 6. Audit findings and explicit NO-GO boundary

| Item | Result |
|---|---|
| Rational half-angle trigonometry and exact \(SO(3)\) matrices | Verified |
| Exact gauge-reduced path translation | Verified on the local chart |
| Formal symbolic key | Sound syntax equality; incomplete real equality oracle |
| 12-term Taylor remainder and 128-bit fixed-point error bound | Verified on declared bounded domain |
| Frozen 288-byte matrix payload | Verified as twelve signed integers; no header in the frozen source format |
| Active theorem-branch 298-byte schema-v1 envelope | Domain magic, version, payload length and scalar-shape checks implemented; CI regression passed |
| Alpha 168-byte quaternion endpoint | **Rejected for physical orientation:** uses ((\cos\theta,\sin\theta)) instead of quaternion half-angle components; its represented rotation is doubled |
| Pathwise SU(2) lift / central sign | **Not encoded by the active 298-byte schema:** it stores only SO(3); the frozen Alpha quaternion is an invalid final-Euler section, not a continuous path lift |
| Rational stereographic unit quaternion and Hamilton product | Verified |
| Chronological composition and meet-in-the-middle equation | Verified |
| Three-c-level reconstruction | Correct under stated restrictions; exact finite endpoint is rechecked |
| Generic state-aware DP | Sound restricted merge; incomplete semantic equivalence and potentially exponential |
| Cryptographic one-wayness, collision resistance, pseudorandomness, post-quantum security | **Not established; NO-GO** |

The bounded attack experiments are counterexamples to any broad claim that the present finite endpoint representation is already a secure one-way function. No security parameter, adversarial model, hardness reduction, side-channel analysis, or independent cryptographic review is supplied. The research code itself explicitly says it is not cryptographic code.

## 7. Source and test mapping

Alpha-root source and tests:
- `src/sabnam/rolling_path_words.py`, blob `2b889921b6ac4fea868264af4001112c55c2dc57` (168-byte quaternion form);
- `tests/test_rolling_path_words.py`, blob `363c013289cdfa281eba2bff8fa5c6d56e40cde7`;
- `benchmarks/rolling_path_endpoint_attack.py`, blob `3181bb897835253c25d1a72399d16cd107348ec5`;
- Alpha source report `research/FINITE_ENDPOINT_ATTACK_REPORT_ALPHA.md`, frozen blob `68f9e8fccaf7833700dc0344a6c0845efc26ad8a`.

Cryptographic-Capabilities v0.1.1 source and tests:
- `src/sabnam/rolling_path_words.py`, blob `d93375efb76d8d688c81ec7a44b372ec653fe9e0` (288-byte matrix form);
- `src/sabnam/rolling_path_reconstruction.py`, blob `e868c5d23048bd3333016797f55da0f88c0fb28a`;
- `src/sabnam/rolling_path_attacks.py`, blob `93439e1a9b2ba11d39ec805eaa96e4a55833ac2a`;
- `src/sabnam/crypto_research.py`, blob `201fec22838aaa5832c836132d1b5a834a94a102`;
- `src/sabnam/crypto_attacks.py`, blob `6df3ff21a5a8f983f9ce2fd571e02922c142e441`;
- `tests/test_rolling_path_words.py`, blob `c69cd696fe16c1ce7b73c58f9a87e3032974078d`;
- `tests/test_crypto_research.py`, blob `081d0a8862ff2225fa2cfab1b12d4d785d232eb4`;
- `benchmarks/crypto_word_experiment.py`, blob `4c085f484a6fb8727a16dbdfda1c24a81662921f`.

The repository's tests inspect exact rational norms, orientation orthogonality/determinant, path ordering, finite serialization round trips, endpoint equivalence, bounded preimage recovery, DP census and state caps. They were inspected but not executed in this audit pass. The source SHA list was checked against the corresponding frozen trees during this audit.

## 8. Scope

These are finite symbolic and finite-bit experiments over a local point-contact chart. They do not cover positive-duration segment contact, hybrid mode switches, a global rolling connection, force-driven path generation, a physically coupled or pathwise-lifted SU(2) state, or arbitrary real-valued controls. No cryptographic or post-quantum claim follows.


## 9. Active theorem-branch schema correction — 2026-12-08

The active theorem-branch `src/sabnam/rolling_path_words.py` is now based on the matrix implementation preserved in the frozen Cryptographic-Capabilities snapshot. It stores the exact rational `Rz(c) Ry(b) Rx(a)` matrix for the declared Euler pose. The invalid Alpha-derived quaternion section and its 168-byte finite quaternion encoding are retired from the active theorem branch; their historical source remains recoverable from the frozen Alpha commit and is not modified.

The active finite endpoint is a 12-scalar matrix payload inside a 298-byte schema-v1 envelope: the 8-byte magic `SABNAMFE`, 2-byte version 1, and 288-byte payload. Its finite JSON form is tagged `org.assayflux.sabnam.finite-endpoint` version 1; the exact-symbolic JSON form is separately tagged `org.assayflux.sabnam.exact-symbolic-endpoint` version 1. This remains a finite local-chart research encoding, not a pathwise SU(2) lift, global rolling endpoint, or cryptographic primitive.

The active tests check exact equality with the closed-form Euler rotation matrix, row orthonormality, determinant +1, 298-byte envelope round-trip, wrong magic/version rejection, malformed scalar counts/types, signed 192-bit overflow and exact-symbolic JSON domain separation. The collision benchmark reports the active domain and schema version.

## 10. Theorem-branch regression evidence — 2026-12-08

The active matrix-schema correction at commit `434920e27caae1c4dde391bf1077993fa3668f9f` passed GitHub Actions run [48024924580](https://github.com/AssayFlux/Sabnam/actions/runs/48024924580). The full 234-test suite and worked examples passed on Python 3.10, 3.11, 3.12 and 3.13. On Python 3.12, the numerical benchmark, rational quaternion experiment, endpoint collision census, figure generation, package build and Twine validation also passed. See `THEOREM_BRANCH_CI_REPORT_2026-12-08.md`.

This closes the implementation migration and CI execution gate for that commit only. It does not convert a passing test suite into proof of every formula, and it does not close the exhaustive formula census, the remaining numerical solver validation, the continuous-path sampling certificate, spinor/holonomy code reconciliation, or external review.


## 11. Versioned active-schema regression evidence — 2026-12-08

The active finite schema v1 and separate exact-symbolic JSON domain tags are implemented in the theorem branch. The finite binary header is 10 bytes (`SABNAMFE` plus a 2-byte big-endian version), followed by the 288-byte matrix payload, for a total of 298 bytes. The record constructor enforces 9 orientation integers, 2 translation integers and 1 height integer.

- Active source: `src/sabnam/rolling_path_words.py`, blob `276dc49c9e8b0c72d85671f3e46800c0e10c626c`.
- Active tests: `tests/test_rolling_path_words.py`, blob `46af940dff3a7c8755b374449982c8c5f7e4d7d9`.
- Active collision benchmark: `benchmarks/rolling_path_endpoint_attack.py`, blob `305296e173d4691989437929526af1dc3b9b2e74`.
- Commit: `9123350e443376d8ee10abb1ae820b38273dd9ca`.
- CI run: `48031514850`, success; 248 tests and worked examples passed on Python 3.10–3.13, and Python 3.12 benchmark, collision census, package build and Twine validation passed.

A preceding attempt at the exact-symbolic JSON schema tag failed because its constants were not inserted; the failing run is preserved as CI run `48031308001`. The constants were then defined in a follow-up commit and the complete run above passed. This failure is recorded rather than silently erased.

The finite schema now has version/domain separation and structural decoder checks. Broad fuzzing, exhaustive malformed-input testing, all attack-family re-execution beyond the current regression/benchmark suite, pathwise SU(2) coupling, and cryptographic security remain open or explicitly NO-GO.


## 2026-12-08 schema-v1 decoder boundary expansion

The active binary record is 298 bytes: the 8-byte `SABNAMFE` domain magic, a 2-byte big-endian schema version, and twelve signed 192-bit integers. The fixed-size decoder checks exact total length, domain magic and supported version before decoding. It is a deterministic encoding, not an authenticated message format: payload bit changes can decode to another integer record and no integrity/authentication property is claimed.

The theorem-branch regression suite has now been expanded to cover:
- every truncated prefix length from 0 through 297 bytes and one trailing-byte extension;
- signed 192-bit minimum/maximum round trips and one-step overflow on both sides;
- mutation of each magic byte and unsupported versions 0, 2 and 65535;
- 100 deterministic randomized valid endpoint round trips;
- constructor rejection of booleans, floats, strings and nulls in each scalar field.

These are deterministic boundary/property-style tests, not a substitute for coverage-guided fuzzing or a formal proof of the parser. The encoding remains a finite endpoint representation only; it does not encode a continuous path, SU(2) lift, or cryptographic secret.


## 9. Fixed-alphabet DP bound and retired-schema attack quarantine

The plain-text Step 2/3/7 reports and the Step 8 generic DP report have now been reconciled in `FROZEN_SOURCE_UNDELIMITED_MATH_REVIEW_2026-12-08.md`, §§2–4.

- **CRY-006:** the fixed-finite-rational-alphabet DP has \(O(L^{2d})\) formal states per layer, \(d=1+|P|\), under the exact coordinate-setting transition model. The Euler state factor is constant because each coordinate is one of the fixed start/target values. This is a model-specific formal-syntax bound; it is not uniform in alphabet size, does not decide real arctangent identities, and does not establish cryptographic security.
- **CRY-007:** the Step 2, Step 3, Step 7 and Step 8 measured attack results were produced against the retired seven-integer quaternion endpoint. The active theorem-branch schema is the 298-byte versioned twelve-integer matrix endpoint. Historical endpoint collision/multiplicity/reconstruction measurements are quarantined and must be rerun against the active schema.
- The Step 7 88/88 reconstruction result is explicitly not current-schema evidence. The Step 2/3/8 state-count and exact endpoint results are also historical measurements; the formal DP counting proof is independent of the serializer, subject to the stated unchanged transition model.

The cryptographic NO-GO remains. Rerunning bounded attacks on the active schema is still open.
