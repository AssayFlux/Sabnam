# Stage 5 — Adversarial Cryptanalysis of the Current Finite SABNAM Map

**Corrected-endpoint revalidation (2026-12-07):** The previous finite endpoint quaternion represented twice the declared Euler angle. The implementation now stores the exact rational SO(3) matrix in a 12-field/288-byte endpoint. The complete attack campaign has been rerun successfully on the corrected endpoint: 6/22/46/70 distinct endpoints at lengths 1–4, 88/88 gauge-signature reconstructions, and verified 12-control/18-control state-aware DP examples. See [orientation endpoint correction and revalidation](ORIENTATION_ENDPOINT_CORRECTION_AND_REVALIDATION.md).


**Date:** 2026-12-07  
**Controlled branch:** `Publication/Cryptographic-Capabilities/v0.1.1`  
**Stage result:** COMPLETE as a bounded negative cryptanalysis assessment  
**Security exit gate:** NOT PASSED — the tested finite candidates are reconstructible and no surviving hard family is defined  
**Primitive decision:** NO-GO  
**Formula policy:** the existing mechanics-derived formula and endpoint definition are preserved; no replacement formula, arbitrary coupling, hidden key or unsupported parameter growth is introduced.

## 1. Scope and decision standard

Stage 5 asks whether the current finite endpoint survives adversarial analysis. Stage 4 already found that the current 288-byte, at-most-64-edge interface is not an asymptotic cryptographic family and that no mechanics-justified growing-dimension family has been specified.

Accordingly, this stage evaluates the existing finite map and the explicitly documented fixed-alphabet extensions. It does **not** invent a new candidate, silently change the public information model, or infer security from a large alphabet or a large dynamic-programming state count.

The accepted attack objective is the equivalent-preimage relation: given the public start state, alphabet, target length and finite endpoint, return **any** word of the required length whose complete canonical finite endpoint is identical. Recovering the original sampled word is unnecessary.

## 2. Attack surface and public leakage

The tested interface exposes, or assumes public, the following information: the finite rational control alphabet, initial chart state, target word length, endpoint serialization and deterministic evaluation rules. The endpoint is a bounded approximation with fixed-point rounding; equality in the attack game is equality of the complete serialized finite endpoint, not equality of ideal real-valued mechanics.

The local connection has the documented gauge decomposition
\[
\mathcal A=d\Phi+
\begin{pmatrix}\sin c\\-\cos c\end{pmatrix}da.
\]
Consequently, the path integral factors through the final potential contribution and weighted net changes in (a) grouped by (c)-level. The full ordered edge history is not independently represented in the translational signature. The final orientation and public endpoint fields add constraints, but do not restore the lost edge history in the tested families.

The SU(2) conjugation operation is independently reversible when its propagator is known:
\[
X_1=UX_0U^\dagger
\quad\Longrightarrow\quad
X_0=U^\dagger X_1U.
\]
No mechanics-derived hidden SU(2) coupling or secret-key model is present.

## 3. Classical attack results

### 3.1 Exhaustive collision and normal-form census

For the six-control mixed-axis alphabet \((a,\pm t),(b,\pm t),(c,\pm t)\), with \(t=1/5000\), the exhaustive finite-endpoint census reports:

| Word length | Candidate words | Distinct finite endpoints |
|---:|---:|---:|
| 1 | 6 | 6 |
| 2 | 36 | 22 |
| 3 | 216 | 46 |
| 4 | 1,296 | 70 |

At length four the maximum observed endpoint multiplicity is 56. The census also reports 510 adjacent-axis normal forms. These are exact bounded observations for this alphabet and encoding, not an asymptotic theorem.

### 3.2 Gauge-signature algebraic reconstruction

For the restricted three-\(c\)-level family \(\{-t,0,+t\}\), the endpoint equations yield a rational \(3\times3\) linear system for the net \(a\)-increments accumulated at each \(c\)-level. Its determinant is nonzero for the tested nonzero (t). The attack recovers those level sums, decodes the final Euler state, and then constructs a same-length witness using a bounded layered DP.

The implementation propagates the finite endpoint's fixed-point rounding uncertainty through the rational inverse and rejects ambiguous integer-count recovery. A candidate is accepted only after re-evaluation by the actual finite endpoint function and equality of all twelve serialized integer fields.

Measured reconstruction evidence:
- all 74 distinct targets at lengths one through three were reconstructed in the restricted regression campaign;
- all 70 distinct length-four endpoints were reconstructed;
- 18 deterministic samples at lengths five through eight were reconstructed;
- total longer-path campaign: **88/88** targets, with no reconstruction state-cap event.

The longer-length cases are deterministic samples, not exhaustive coverage.

### 3.3 Generic state-aware dynamic programming

The generic attack does not require the special three-level matrix inversion. It merges prefixes only when both their current Euler state and exact formal accumulated-translation state agree. It retains a witness, evaluates final candidates with the true finite endpoint implementation, and accepts only bit-for-bit endpoint equality.

Two wider fixed-alphabet benchmarks were reported:

| Alphabet | Length | Search-space words | Final DP states | Exact endpoint verification |
|---:|---:|---:|---:|---|
| 12 controls | 5 | 248,832 | 2,988 | Pass |
| 18 controls | 4 | 104,976 | 4,914 | Pass |

These results show successful equivalent-preimage construction on the reported targets; they are not exhaustive coverage of either full word space.

For every **fixed** finite rational alphabet, the formal coefficient-vector argument in Stage 4 gives a polynomial-in-\(L\) state upper bound \(O(L^{2d})\), where (d) depends on the fixed alphabet's independent rational parameters. This is not a uniform polynomial bound when the alphabet dimension grows with a security parameter. It is an upper bound for the specified formal-state DP model, not a lower bound against all algorithms.

### 3.4 Meet-in-the-middle: model boundary

The repository contains an exact meet-in-the-middle routine for a pure unit-quaternion word-product problem. That group-product endpoint is **not** the complete mechanics-derived rolling-path endpoint: the latter includes state-dependent path translation and must preserve the intermediate Euler state. A state-independent quaternion join cannot be presented as a valid attack on the full rolling map.

The correct full-map baseline currently is the state-aware DP and the restricted gauge-signature reconstruction. The pure quaternion routine remains a separate algebraic baseline only.

### 3.5 Lattice, optimization, SAT/SMT and hybrid attacks

The current repository evidence does not include a validated lattice reduction, integer-programming, SAT/SMT or hybrid solver against the complete finite endpoint relation. These methods are recorded as **not demonstrated**, not as failed attacks. The current candidate has no justified scalable parameter family or declared sampling distribution on which a meaningful asymptotic comparison could be based.

The rational coefficient structure suggests that integer-linear or lattice formulations may be worth studying if a principled growing-dimension family is later derived. No security conclusion is drawn from this observation.

## 4. Chosen-input, chosen-target and multi-target considerations

The present map is deterministic and its control alphabet, start state, target length and endpoint rules are treated as public. Under that model, a chosen-witness query simply reveals another public input/output pair; it does not protect the map with a secret key. Chosen-target inversion is already the equivalent-preimage objective used by the reconstruction attacks.

A formal average-case or multi-target success probability cannot be calculated from the existing reports because there is no approved parameterized sampler defining how instances, alphabets, lengths and target words are generated. The Stage 4 relation specifies what such a sampler must contain, but does not supply one. Therefore:
- the measured attacks establish reconstruction for the stated targets and test sets;
- they do not estimate success probability over an unspecified distribution;
- no chosen-input, chosen-target or multi-target security claim is supported.

## 5. Quantum analysis — bounded conclusion only

For a finite search space of \(N=|\mathcal A|^\ell\) legal words and a target with \(M\) accepted preimages, ideal unstructured quantum search provides the generic Grover query baseline of order
\[
O\!\left(\sqrt{N/M}\right)
\]
oracle evaluations, compared with \(O(N/M)\) classical trial evaluations in the idealized uniform-search model.

This is a generic query-complexity observation, **not** a candidate-specific quantum attack or a security estimate. A real resource estimate would require a reversible circuit for the exact fixed-point endpoint evaluator, including rational arithmetic, the prescribed arctangent approximation, rounding, canonical comparison, workspace/uncomputation, logical qubit count, gate count/depth and error-correction overhead. None of those circuit/resource estimates has been produced for this candidate.

More importantly, for each fixed rational alphabet the documented classical state-aware DP already has a polynomial-in-length formal-state upper bound. A generic Grover statement cannot turn that classical polynomial-time reconstruction into a post-quantum hard problem. For a hypothetical growing-dimension family, no justified scaling rule, candidate-specific quantum algorithm, lower bound or quantum resource estimate exists.

**Quantum conclusion:** post-quantum security is not established; no quantum-resistance claim is permitted. This stage records the correct generic search baseline and the missing candidate-specific work rather than inventing qubit or gate numbers.

## 6. Attack coverage ledger

| Attack family | Stage 5 assessment | Evidence boundary |
|---|---|---|
| Exhaustive collision census | Demonstrated | Six-control lengths 1–4 |
| Gauge/algebraic elimination | Demonstrated | Three-level restricted family; exact finite verification |
| State-aware DP | Demonstrated | Exact formal-state merging; bounded benchmark targets |
| Longer-path reconstruction | Demonstrated | All length-four distinct targets plus deterministic samples through length eight |
| Wider fixed alphabets | Demonstrated | 12-control length five and 18-control length four targets |
| Pure quaternion MITM | Existing separate baseline | Does not solve full state-dependent rolling endpoint |
| Full-map state-aware MITM | Not demonstrated | No valid join proof or benchmark |
| Lattice / integer optimization | Not demonstrated | No validated full-map solver |
| SAT / SMT | Not demonstrated | No validated full-map encoding or result |
| Chosen-input / multi-target | Threat-modelled, not statistically measured | No defined sampler/security parameter |
| Candidate-specific quantum circuit | Not demonstrated | Generic Grover query baseline only |
| Independent external cryptanalysis | Open | No independent reviewer evidence recorded |

## 7. Stage 5 decision

**Stage 5 is complete as a negative adversarial assessment of the current finite candidates. The security exit gate is not passed.**

The current fixed-alphabet candidates fail the equivalent-preimage objective on the documented attack sets. The fixed-alphabet formal-DP upper bound further blocks treating path length alone as a defensible hardness parameter. No mechanics-justified growing-dimension family, candidate-specific quantum resource analysis, average-case sampler or independent external cryptanalysis is available.

This conclusion is deliberately scoped:
- it rejects preimage-resistance claims for the tested finite constructions;
- it does not prove that every conceivable future SABNAM-derived family is insecure;
- it does not establish a lower bound for growing-dimension families;
- it does not establish post-quantum security.

**Historical roadmap note:** when this report was written, Stage 6 of the former seven-stage plan remained BLOCKED. Under the current three-stage plan, Stage 1 has since completed as an internal negative opportunity assessment, and current Stage 2 (Cryptographic Feasibility) remains BLOCKED because no candidate was justified. See [Stage 1 Mathematical Opportunity Audit](STAGE_1_MATHEMATICAL_OPPORTUNITY_AUDIT.md) and [the current three-stage plan](THREE_STAGE_REMAINING_PLAN.md). Do not design a primitive, add a hidden key, invent a coupling or change the formula to evade these attacks.

## 8. Reproduction sources and evidence

- [Stage 3 — Information surviving gauge reduction](STAGE_3_INFORMATION_SURVIVING_GAUGE_REDUCTION.md)
- [Stage 4 — Parameterized finite-problem feasibility](STAGE_4_PARAMETERIZED_PROBLEM_FEASIBILITY.md)
- [Step 6 — Gauge-signature reconstruction](STEP_6_GAUGE_SIGNATURE_RECONSTRUCTION.md)
- [Step 7 — Longer-path reconstruction scaling](STEP_7_RECONSTRUCTION_SCALING.md)
- [Step 8 — Generic fixed-alphabet DP attack](STEP_8_GENERIC_DP_PREIMAGE_ATTACK.md)
- Implementations: `src/sabnam/rolling_path_words.py`, `src/sabnam/rolling_path_attacks.py`, `src/sabnam/rolling_path_reconstruction.py`
- Drivers: `benchmarks/rolling_path_preimage_reconstruction.py`, `benchmarks/rolling_path_generic_preimage_attack.py`, `benchmarks/rolling_path_dp_scaling.py`
- Regression coverage: `tests/test_rolling_path_words.py`
- Attack-specific historical workflow runs: [Step 6](https://github.com/AssayFlux/Sabnam/actions/runs/47755354986), [Step 7](https://github.com/AssayFlux/Sabnam/actions/runs/47755867679), [Step 8](https://github.com/AssayFlux/Sabnam/actions/runs/47756517370).
- Pre-Stage-5 branch software baseline: [workflow 47775328665](https://github.com/AssayFlux/Sabnam/actions/runs/47775328665), successful on Python 3.10–3.13 at commit `14724d5684722dd9dd7abee88c75f84ab34b8b36`. This is general software-test evidence; it does not replace attack-specific experiments or prove security.

No source code or original mathematical formula is changed by this Stage 5 assessment. The report consolidates existing attack evidence, identifies unrun attack families and sets the correct NO-GO boundary.
