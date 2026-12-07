# Finite Orientation Endpoint Correction and Revalidation

**Date:** 2026-12-07  
**Controlled branch:** `Publication/Cryptographic-Capabilities/v0.1.1`  
**Exact-head CI:** [47782488640](https://github.com/AssayFlux/Sabnam/actions/runs/47782488640)  
**Validated commit:** `35f6194a5a690025d01320e7e694fe0863b9d542`  
**Result:** mechanics-consistent endpoint correction validated; cryptographic candidate remains NO-GO

## 1. Defect found

The finite path tokens use the Euler-angle convention

\[
\theta=2\arctan(t),\qquad
\sin\theta=\frac{2t}{1+t^2},\qquad
\cos\theta=\frac{1-t^2}{1+t^2}.
\]

The previous `orientation_quaternion` implementation inserted
\((\cos\theta,\sin\theta\,\hat u)\) into a unit-quaternion field. Under the standard unit-quaternion/SU(2) convention, a quaternion
\((\cos\alpha,\sin\alpha\,\hat u)\) induces an SO(3) rotation of angle \(2\alpha\). The old field therefore represented a rotation of \(2\theta\), not the declared Euler rotation \(\theta\).

The previous test checked only unit norm. It did not compare the represented rotation with the stated Euler matrix. This was a real mathematical-to-implementation consistency defect, not a change to the original rolling equations.

## 2. Correction

The endpoint now stores the exact rational SO(3) matrix

\[
R(a,b,c)=R_z(c)R_y(b)R_x(a).
\]

This is the appropriate exact representation for rational half-angle tokens: every Euler sine and cosine is rational, so every matrix entry is rational. A unit quaternion for the same angle generally has irrational square-root coordinates, so forcing a rational quaternion representation was unnecessary.

The endpoint now contains:
- 9 fixed-point rotation-matrix entries;
- 2 fixed-point horizontal-translation entries;
- 1 fixed-point contact-height entry.

All 12 signed integers use the existing \(2^{-128}\) output grid and signed 192-bit serialization, giving **288 canonical bytes**. The strict decoder, endpoint key, final-state reconstruction and benchmark descriptions were updated accordingly. The original support geometry, local one-form, gauge identity, sign conventions and mechanics formula were not changed.

## 3. Independent implementation checks

The new regression test checks:
1. exact rational entries for the closed-form \(R_z(c)R_y(b)R_x(a)\) product;
2. exact row orthonormality;
3. determinant \(+1\);
4. the identity matrix at zero angles;
5. endpoint byte round-trip and strict 288-byte decoding.

## 4. Exact-head validation

The exact-head workflow completed successfully on Python 3.10, 3.11, 3.12 and 3.13:
- **271 tests passed** in each interpreter job;
- worked examples passed;
- reproducible numerical benchmarks passed;
- finite endpoint collision census passed;
- state-aware DP and gauge-signature reconstruction passed;
- wider-alphabet DP attack passed;
- manuscript figure generation passed;
- wheel/sdist builds and distribution validation passed.

CI is software evidence for this exact revision. It is not a mathematical proof, security reduction or external review.

## 5. Corrected-endpoint attack results

All the following experiments used the corrected 12-field/288-byte endpoint and compared the complete canonical endpoint.

### 5.1 Exhaustive six-control census

| Word length | Candidate words | Distinct endpoints | Maximum multiplicity |
|---:|---:|---:|---:|
| 1 | 6 | 6 | 1 |
| 2 | 36 | 22 | 2 |
| 3 | 216 | 46 | 12 |
| 4 | 1,296 | 70 | 56 |

No additional fixed-point quantization merges appeared beyond the formal symbolic endpoint buckets in this census.

### 5.2 Gauge-signature reconstruction

- All **70/70** distinct length-four targets were reconstructed.
- At lengths five through eight, **18/18** deterministic sample targets were reconstructed.
- Total: **88/88** successful reconstructions.
- Every witness was checked against the complete 288-byte endpoint.

The longer-length campaign is a deterministic sample, not exhaustive coverage of all words at those lengths.

### 5.3 Generic state-aware DP

| Public alphabet | Length | Search-space words | Final DP states | Complete endpoint verification |
|---:|---:|---:|---:|---|
| 12 controls | 5 | 248,832 | 2,988 | Pass |
| 18 controls | 4 | 104,976 | 4,914 | Pass |

These are bounded fixed-alphabet experiments. They are not an asymptotic lower bound or a proof that every future SABNAM-derived construction is insecure.

## 6. Stage 1 interpretation

**Positive result:** the finite endpoint now faithfully encodes the declared mechanical orientation, and the corrected implementation passes its full test and benchmark workflow. The local rolling connection still has its independently documented nonzero curvature and path-dependent translational holonomy.

**Cryptographic result:** the corrected endpoint does not rescue the current finite candidate. The gauge-signature and state-aware attacks still construct equivalent preimages for every tested target set. The current interface still has no mechanics-justified asymptotic security parameter, public/secret boundary, average-case sampler or defensible hardness assumption.

Therefore:
- retain the exact rational SO(3) matrix endpoint as the corrected research implementation;
- close Stage 1 as an internal **NO-GO for candidate promotion**;
- keep Stage 2 blocked for the present candidate;
- do not claim a one-way function, collision resistance, secure primitive or post-quantum security;
- keep external specialist review open.

This is a bounded result about the declared model and tested families, not a universal impossibility theorem for every future SABNAM-derived mathematical construction.
