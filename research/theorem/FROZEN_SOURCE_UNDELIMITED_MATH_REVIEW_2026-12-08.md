# Frozen-source undelimited-mathematics and retired-attack audit

**Date:** 2026-12-08  
**Controlled branch:** `Publication/Novel-Theorem/v0.1.2`  
**Purpose:** reconcile source material that did not trigger the mathematical candidate extractors, and quarantine finite-endpoint attack evidence produced against a retired schema.

## 1. Coverage boundary

The latest exact-head extraction run `48047441091` reports 500 frozen source path occurrences across the three source snapshots. The adjacent-TeX scanner and the three extraction layers produce 34,081 candidate rows. The path-coverage report still records 127 path occurrences with no heuristic candidate; this means **no heuristic match**, not proof that a file contains no mathematics.

Those 127 occurrences collapse to 82 distinct source-path/blob pairs: 64 Markdown path/blob pairs (52 distinct Markdown blobs), two Python path/blob pairs, and the remaining configuration, metadata, bibliography, template and manifest files. The automated path-coverage report deliberately leaves every path review unreviewed. This note records targeted manual review of the highest-risk research files; it does not falsely close the full 127-path review queue.

## 2. Plain-text mathematical material found outside delimited-math extraction

### 2.1 State-aware DP reports

The frozen `research/STEP_2_STATE_AWARE_ATTACK.md` and `research/STEP_3_DP_SCALING.md` contain algorithmic state and scaling descriptions in ordinary prose rather than delimited mathematics. The state-aware DP key is the current Euler-coordinate state together with the two exact formal translation coordinates. In the implementation this is
\[
(\texttt{EulerState},\ \texttt{ExactTranslation.x},\
\texttt{ExactTranslation.y}).
\]
A merge occurs only when both the current Euler state and the exact formal translation syntax agree. The next coordinate-edge displacement is evaluated from that actual prefix state. This is a sound merge for the implemented formal representation; it is not a complete equality decision procedure for arbitrary real sums of arctangents.

The Step 2 and Step 3 reports contain bounded path-count, DP-state-count, endpoint-multiplicity and runtime measurements. Those measurements are **not current-schema evidence**: the exact source heads used the retired seven-integer quaternion endpoint, as detailed in §4 below.

### 2.2 Step 7 historical reconstruction report

The frozen `research/STEP_7_RECONSTRUCTION_SCALING.md` explicitly warns that its 88/88 reconstruction campaign used a previous finite endpoint whose orientation field was a mis-scaled quaternion vector. Its measured reconstruction success must not be cited as evidence for the active matrix endpoint.

### 2.3 Other undelimited source statements

- `research/TEST_EXECUTION_REPORT.md` records finite-endpoint domain and approximation settings. These are parameter/configuration statements already routed to the CRY-001/CRY-002 finite-endpoint audit; they do not introduce a separate theorem.
- `research/THREE_BRANCH_DEEP_AUDIT_v0.1.1.md` and the project-scope/reproducibility notes refer to standard \(SO(3)\), \(SU(2)\), Pauli conjugation and contact-path topology. Their mathematical content is routed to ALG-001–ALG-005, LIFT-001/LIFT-002 and the restricted H1 audit; no new path-space classification follows from those references.
- `research/NUMERICAL_ASSESSMENT_REPORT.md` preserves an adverse rotated-SPD result (see §5). The available file is only a reconciliation note and omits the underlying experiment record.

The other inspected no-candidate files are predominantly release metadata, publication checklists, bibliography/reference files, configuration/templates, figure manifests, package initializers and scope/reproducibility administration. No additional theorem family was identified in the targeted review. Full file-by-file disposition remains open until every path in the path-coverage CSV has a reviewed disposition.

## 3. CRY-006 — fixed-alphabet formal-state polynomial bound

The frozen `research/STEP_8_GENERIC_DP_PREIMAGE_ATTACK.md` states a fixed-alphabet state bound. The underlying counting argument is independently checked here.

Let \(P\) be the finite set of rational half-angle parameters appearing in a fixed finite control alphabet and the fixed start state. Each formal translation coordinate has the form
\[
T_\alpha=r_\alpha+
\sum_{p\in P}q_{\alpha,p}\,2\arctan(p),
\qquad r_\alpha,q_{\alpha,p}\in\mathbb Q.
\]
There are \(d=1+|P|\) rational coefficients per coordinate. Because the alphabet and start state are fixed, the finite set of possible edge increments has a common rational denominator \(D\). After \(L\) transitions, each coefficient multiplied by \(D\) is an integer whose magnitude is at most \(C L\), for a constant \(C\) depending only on the fixed alphabet. Hence the number of formal translation pairs is at most
\[
(2CL+1)^{2d}=O(L^{2d}).
\]

The Euler state contributes only a constant factor for a fixed alphabet: each of its three coordinates is always one of the fixed start value or one of the finite target values for that coordinate. The implementation confirms this transition rule by assigning `next_state[axis] = target`, rather than adding an unbounded angle increment. Therefore the number of formal DP states per layer is \(O(L^{2d})\). A straightforward layered implementation with fixed alphabet size \(|\mathcal A|\) takes \(O(|\mathcal A|L^{2d+1})\) state-transition operations, before accounting for the polylogarithmic bit cost of exact rational arithmetic and hashing.

**Scope limits:**

1. This is a model-specific counting lemma for the fixed finite rational alphabet and the implemented coordinate-setting transition model. It is not a uniform polynomial bound when \(|P|\) or the alphabet grows with a security parameter; the degree depends on \(|P|\).
2. The count is for the exact **formal syntax state**. It does not solve semantic equality between different real sums of arctangents.
3. The present API caps path length at 64. The asymptotic statement concerns the natural unbounded-length extension of the same transition system; it does not remove that API cap.
4. The result is a finite-model algorithmic bound, not a cryptographic security theorem and not a claim of novelty in general complexity theory.

**Source map:** `research/STEP_8_GENERIC_DP_PREIMAGE_ATTACK.md`, blob `1ac67d9a4e891a9046ede16a0cdb46e69b438c65`; implementation at the exact reported head uses `src/sabnam/rolling_path_attacks.py`, blob `93439e1a9b2ba11d39ec805eaa96e4a55833ac2a`, and `src/sabnam/rolling_path_words.py`, blob `603f112b72e5f64a0bb6f8ec149b9634b7b464ae`.

## 4. CRY-007 — quarantine of retired-schema attack measurements

The Step 2, Step 3, Step 7 and Step 8 reports must be treated as historical experiments against the retired seven-integer quaternion endpoint, not as attack evidence against the active schema.

| Report | Exact reported head | `rolling_path_words.py` blob at that head | Schema evidence |
|---|---|---|---|
| Step 2 state-aware DP | `fb5921a6c1b55174beadc5fe2af2a691aef93c2c` | `2b889921b6ac4fea868264af4001112c55c2dc57` | `orientation_quaternion`; seven endpoint integers |
| Step 3 DP scaling | `6538f37a0a495e1c2fd48297a13874c324e76a6a` | `2b889921b6ac4fea868264af4001112c55c2dc57` | same retired quaternion endpoint |
| Step 7 reconstruction | `ada06d2ae8b8a7e683cf681f2a3f82536e1563eb` | `603f112b72e5f64a0bb6f8ec149b9634b7b464ae` | quaternion endpoint; report itself warns of mis-scaled orientation |
| Step 8 generic DP | `8e434bab67122d3f18c0c0fcd653da3d71fa149d` | `603f112b72e5f64a0bb6f8ec149b9634b7b464ae` | seven-integer quaternion endpoint |

The active theorem-branch binary schema is different: magic `SABNAMFE`, 2-byte schema version, and twelve signed 24-byte matrix entries, for a total of
\[
8+2+12\cdot24=298\text{ bytes}.
\]
The earlier matrix-only payload was 288 bytes; the active versioned binary representation is 298 bytes.

The fixed-alphabet formal-state counting argument in §3 is independent of the final orientation serializer, provided the transition model and formal state are unchanged. The **measured endpoint collision counts, endpoint multiplicities, distinct-endpoint counts and reconstruction successes** in the Step 2/3/7/8 reports depend on the old finite endpoint map and are quarantined. In particular, Step 7's 88/88 result is not current evidence. Rerun the state-aware DP census, scaling sweep and generic preimage reconstruction against the active 298-byte schema before reporting current-schema attack measurements.

**Security disposition:** the cryptographic NO-GO remains. Neither the historical attacks nor the fixed-alphabet bound establish one-wayness, collision resistance, pseudorandomness or post-quantum security for any redesigned, growing-alphabet construction.

## 5. NUM-001 — adverse rotated-SPD numerical result

The frozen `research/NUMERICAL_ASSESSMENT_REPORT.md` records a **4.6313% relative error** for a rotated symmetric-positive-definite inertia family at condition number \(10^8\). This is an adverse numerical result and must not be omitted from the verification record.

The available report blob `1a2b415159619b3840497e7e85208d468bc84cf3` contains only a section-9 reconciliation note; it does not include the matrices, exact error definition, solver/configuration, raw output or CI artifact. Inspection of the cited historical benchmark commit `602493a990fefe96f3d88361da48e6f7a4410df3` found a benchmark manifest and analytical benchmark note, but not the missing rotated-SPD result artifact. The 4.6313% result is therefore preserved as an **unreproduced adverse observation**, not accepted as a verified measurement and not dismissed as solved.

Required closure: recover the original experiment configuration/artifact or reconstruct the rotated-SPD test family, define the relative-error metric, rerun it with independent high-precision references over a condition-number sweep, and report backward/forward error separately.

## 6. Audit disposition

| ID / source | Disposition |
|---|---|
| Step 2/3 prose DP state and scaling | Mapped to the state-aware DP formal-state model; measured endpoint results quarantined as retired-schema |
| Step 7 reconstruction campaign | Historical only; 88/88 result invalid as current-schema evidence |
| Step 8 fixed-alphabet bound | Independently re-derived as CRY-006 under the exact fixed-alphabet and formal-state hypotheses |
| CRY-007 | Current-schema DP/scaling/reconstruction reruns remain open |
| NUM-001 | 4.6313% rotated-SPD observation preserved; underlying experiment unreproduced |
| Remaining no-candidate paths | Manual path-by-path disposition remains open; no-candidate is not proof of no mathematics |

This audit adds no cryptographic security claim and does not close Gate A.
