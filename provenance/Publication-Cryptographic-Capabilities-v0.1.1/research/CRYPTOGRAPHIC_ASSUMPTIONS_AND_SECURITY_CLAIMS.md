# SABNAM Cryptographic Research — Mathematical Assumptions and Security Claims

**Controlled branch:** \`Publication/Cryptographic-Capabilities/v0.1.1\`  
**Assessment date:** 2026-12-07  
**Status:** research specification, not a cryptographic security proof  
**Decision:** NO-GO for a cryptographic primitive, KEM, signature, encryption scheme or post-quantum claim.

## 1. Purpose and claim discipline

**Corrected-endpoint revalidation (2026-12-07):** The old quaternion orientation field represented twice the declared Euler angle and was replaced by the exact rational SO(3) matrix. The corrected 12-field/288-byte endpoint passed 271 tests on Python 3.10–3.13 and the complete bounded attack campaign. Corrected results include 70/70 length-four targets and 18/18 deterministic targets at lengths five through eight reconstructed by the gauge-signature method, plus the documented 12-control and 18-control state-aware DP cases. See [the exact revalidation record](ORIENTATION_ENDPOINT_CORRECTION_AND_REVALIDATION.md). These are bounded attack results, not an asymptotic lower bound.


This document separates mathematical statements under explicit assumptions, finite computational definitions, measured software/attack observations, and security claims that have not been established. The word *cryptographic* describes this branch's research direction, not a demonstrated security property.

No formula is modified or replaced here. The purpose is to document the present situation before any new test campaign or candidate design.

## 2. Mathematical objects and assumptions

### 2.1 Geometry and rigid-body state

- The body is the oloid, represented as the convex hull of two congruent circles in perpendicular planes.
- A pose is \(T=(R,p)\in SE(3)\), with \(R\in SO(3)\) and \(p\in\mathbb R^3\).
- The support/contact set is determined by minimizing the plane-normal support functional over the body.
- A support set may be a point or a segment. A formula derived for a unique smooth support point must not be silently extended to segment contact.
- Coordinate charts, frame conventions, orientation conventions and active contact modes are part of every theorem's hypotheses.

### 2.2 No-slip kinematics

For a body point \(b\), its world position is \(x=Rb+p\). With spatial angular velocity \(\omega_s=(\dot R R^T)^\vee\), the point velocity is \(\dot p+\omega_s\times Rb\). Ideal point no-slip therefore imposes

\[
\dot p=-\omega_s\times Rb.
\]

This is a kinematic constraint for a prescribed orientation path. It does not independently specify dynamics, contact forces, admissible control paths or a unique global trajectory.

### 2.3 Local rolling connection

On the documented smooth point-contact chart, horizontal centre displacement is represented by an \(\mathbb R^2\)-valued one-form \(\mathcal A\). The chart uses \(R=R_z(c)R_y(b)R_x(a)\) and fixed plane normal \(e_3\). The reported local curvature is

\[
F_{ac}=(-\cos c,-\sin c)^T,\qquad F_{ab}=F_{bc}=0.
\]

These are local chart statements. They do not prove global path admissibility, a complete hybrid contact law or cryptographic hardness.

The documented gauge decomposition expresses the one-form as an endpoint-potential differential plus a weighted \(da\) term depending on the current \(c\)-level. This reduction is central to the known reconstruction attacks and must remain visible as negative evidence.

### 2.4 Internal matrix transport

The current matrix-state operation includes SU(2) conjugation

\[
X_1=UX_0U^\dagger.
\]

If \(U\) is known, then \(X_0=U^\dagger X_1U\). This is reversible. Geometry and no-slip constraints alone do not select a unique nonzero SU(2) connection; an additional justified principle would be required. No arbitrary coupling is assumed here.

## 3. Finite candidate and implementation boundary

The current finite rolling-path experiment is a bounded computational encoding, not exact real arithmetic:

- a finite word of coordinate controls with a configured maximum length;
- reduced rational half-angle parameters in a bounded domain;
- a finite Taylor approximation for \(\arctan\);
- fixed-point quantization with a specified rounding rule;
- a fixed-size tuple of signed integers serialized to a fixed-size byte record.

The exact active bounds and serialization are specified in the finite-encoding and security-gate documents. These implementation constants are not a cryptographic security parameter. Equality of the finite map means equality of its encoded records, not equality of ideal real-valued mechanical endpoints.

A formal symbolic key used by an attack implementation is not automatically a complete decision procedure for equality between arbitrary real expressions. Distinguish exact finite encoding, symbolic normal forms and approximate mechanical quantities.

The [Stage 4 parameterized finite-problem feasibility audit](STAGE_4_PARAMETERIZED_PROBLEM_FEASIBILITY.md) defines the equivalent-preimage search abstraction and required scaling fields. It derives a polynomial-in-length formal-state upper bound for each fixed rational alphabet and concludes that no mechanics-justified asymptotic hard family is currently established. This is a negative feasibility result, not a proof that every possible future SABNAM-derived family is insecure.

## 4. Evidence-backed findings

The current branch records the following negative evidence:

1. A six-control exhaustive census reports 6, 22, 46 and 70 distinct endpoints for word lengths one through four, respectively, from 6, 36, 216 and 1,296 candidate words.
2. Gauge-based reconstruction reports same-length witnesses for all 70 distinct length-four endpoints and deterministic targets through length eight (88/88 reported targets).
3. Generic fixed-alphabet dynamic programming reports exact verified reconstructions for a 12-control, length-five example (248,832 possible words; 2,988 final DP states) and an 18-control, length-four example (104,976 possible words; 4,914 final DP states).
4. SU(2) conjugation is reversible when its propagator is known.
5. The fixed finite output size and maximum word length do not define an asymptotic cryptographic family.

These findings defeat preimage-resistance claims for the tested fixed finite candidates. They do not prove that every future construction derived from SABNAM mechanics is insecure.

### 4.1 Stage 5 adversarial assessment

The [Stage 5 adversarial cryptanalysis report](STAGE_5_ADVERSARIAL_CRYPTANALYSIS.md) consolidates the measured equivalent-preimage attacks. Gauge-signature reconstruction and generic state-aware DP recover exact same-length finite endpoints on their documented target sets, including 88/88 targets in the longer-path campaign and the reported 12-control / 18-control benchmarks. The pure quaternion MITM routine is not a valid full-map attack because it omits the state-dependent path translation. Lattice, integer-optimization and SAT/SMT attacks against the full endpoint are not demonstrated.

The only quantum statement currently supported is the generic Grover query baseline (O(\sqrt{N/M})) for an ideal unstructured search oracle. No reversible endpoint circuit, logical-qubit estimate, gate count/depth or error-correction resource estimate exists. No average-case or multi-target success estimate is available without a defined instance sampler. Stage 5 is complete as a negative assessment; the security exit gate is not passed and external independent cryptanalysis remains open.

## 5. Security claims: allowed and prohibited wording

| Claim | Current status | Permitted wording |
|---|---|---|
| Local path-dependent holonomy | Supported under stated local chart assumptions | “The local rolling connection has nonzero curvature and path-dependent holonomy.” |
| Gauge decomposition | Documented as a local identity; hypotheses must accompany it | “The one-form admits the documented local gauge decomposition.” |
| Fixed-candidate preimage resistance | Contradicted by documented attacks | “The tested finite candidates admit equivalent-preimage reconstruction.” |
| One-way function | Not established | Do not claim one-wayness or preimage resistance. |
| Collision resistance | Not established; collisions are observed | Do not claim collision resistance. |
| SU(2) irreversibility | False when the propagator is known | State the explicit inverse. |
| Quantum resistance / post-quantum | Not established | Do not use “quantum-safe”, “PQC” or “post-quantum secure”. |
| Cryptographic primitive | Not established | Describe this as mathematical/cryptanalytic research only. |
| Novelty | Requires literature review and independent assessment | Do not assert priority or novelty as fact. |

## 6. Threat-model requirements before any candidate can be assessed

A future candidate must define, before tests:

- adversary interface and capabilities (passive, chosen-input, chosen-target, multi-target);
- public parameters, secret witness/key, setup and sampling distribution;
- exact accepted-preimage/equivalence relation;
- security parameter and how every dimension, length, precision and output size scales;
- success condition, success probability and cost model;
- time, memory, query and preprocessing costs;
- classical algorithms and candidate-specific quantum algorithms;
- leakage from every public observable and metadata field;
- malformed inputs, failure behavior, side channels and implementation model.

A larger alphabet, longer word, larger state count, numerical instability, chaotic appearance or expensive simulation is not itself a hardness assumption.

## 7. Current gate decision

- Mathematical local-chart results: retain with hypotheses and reproducibility boundaries.
- Force-driven point/segment dynamics and arbitrary switching reachability: open. The prescribed-control pairwise homotopy question for the specified winding-1 and winding-3 loops is resolved under the piecewise-C1 isolated-transversal-switch convention; it is not a global classification of all hybrid paths or positive-duration segment intervals. See FULL_HYBRID_CONSTRAINED_HOMOTOPY_CLASSIFICATION.md.
- A uniquely justified internal SU(2) coupling: not established.
- Parameterized hard problem: not defined.
- Classical/quantum security: not established.
- Primitive design and Zenodo publication as a secure cryptosystem: blocked.

## 8. Current decision and remaining work

The positive pairwise hybrid homotopy theorem does not create a cryptographic candidate. Its exact hypotheses and exclusions are recorded in [FOUNDATION_STATUS_AND_DOCUMENT_CONTROL.md](FOUNDATION_STATUS_AND_DOCUMENT_CONTROL.md).

The internal [Stage 1 mathematical opportunity audit](STAGE_1_MATHEMATICAL_OPPORTUNITY_AUDIT.md) examined SU(2) conjugation, contact-axis winding, local rolling holonomy, possible new SU(2) connections, state-space/matrix extensions and full hybrid contact mechanics. It found no naturally derived scalable cryptographic candidate in the examined baseline. External specialist review remains open.

The active forward roadmap is [THREE_STAGE_REMAINING_PLAN.md](THREE_STAGE_REMAINING_PLAN.md):

1. **Stage 1 — Mathematical Opportunity and Independent Review:** COMPLETE as an internal negative opportunity assessment. No candidate is promoted; external specialist review is still outstanding.
2. **Stage 2 — Cryptographic Feasibility and Go/No-Go:** BLOCKED because no justified candidate exists. Reopen only if a separate, mechanics-derived mathematical development provides a precise scalable problem and defensible security assumptions.
3. **Stage 3 — Final Research Validation and Publication:** ON HOLD pending explicit publication authorization. A bounded negative-cryptanalysis / mathematical research release may be prepared later; no deposit is authorized now.

The current finite endpoint candidates remain no-go under the documented equivalent-preimage attacks. The contact-axis winding is a standard topological degree, not a secret or hardness assumption; the published one-cycle branch has zero winding. Geometry and contact constraints alone do not select a unique SU(2) connection.

Any later positive attempt must be a separate research effort after the negative result is frozen. It must have its own specification, assumptions, source provenance, attack campaign and review. It must not rewrite the current negative evidence.

**Research integrity rule:** preserve attack reports, negative results, derivations, provenance and test records. Retire obsolete navigation, not unique evidence. No secure primitive or post-quantum claim may be made without a justified candidate, defensible security basis and independent cryptanalysis.
