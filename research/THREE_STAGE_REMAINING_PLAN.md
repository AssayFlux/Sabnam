# SABNAM Cryptographic Research — Three-Stage Remaining Plan

**Controlled branch:** `Publication/Cryptographic-Capabilities/v0.1.1`  
**Repository:** `AssayFlux/Sabnam`  
**Revision:** 2026-12-07  
**Current decision:** NO-GO for a cryptographic primitive or post-quantum claim  
**Completed foundation:** the former Stages 1–5 are closed as scoped research records; Stage 5 is a negative cryptanalysis assessment, not a security pass.

This document is the single active plan for all remaining work. It replaces the former seven-stage forward roadmap. The earlier Stage 1–5 reports remain historical evidence for completed investigations and are not deleted or renumbered.

## 1. Where the project stands

The branch contains a documented SABNAM mechanics and rolling-path mathematical baseline, an independently checked local rolling-connection derivation, a prescribed-control global contact/path model, a gauge-information analysis, a finite-problem feasibility assessment, and adversarial cryptanalysis of the current finite candidates.

The present evidence does **not** establish:
- a scalable, mechanics-justified hard computational problem;
- a secure one-way function, hash, encryption scheme, KEM or signature;
- a formal security reduction or defensible new hardness assumption;
- candidate-specific post-quantum security.

The finite candidates tested so far admit equivalent-preimage reconstruction on the reported instances. This is a negative result for those candidates, not a proof that every future construction derived from SABNAM must fail.

## 2. The three remaining stages

### Stage 1 — Mathematical Opportunity and Independent Review

**Status: NOT STARTED**  
**Purpose:** determine whether the existing SABNAM mathematics itself supports a naturally scalable, precisely defined computational problem.

Work sequence:

1. Freeze the verified equations, conventions, chart domains, contact-mode assumptions and current finite endpoint definition as the immutable baseline.
2. Re-read the original mechanics and gauge-reduction results. Identify exactly which information survives, which information is lost, and which parts are already publicly reconstructible.
3. Search only for structures that follow from the existing derivation. Do not add arbitrary variables, nonlinear terms, couplings, secret parameters or replacement equations.
4. If a candidate structure exists, define its input, output, legal instances, witness relation, public information, possible secret information, scaling parameters and sampling distribution.
5. Check that the proposed family is mathematically well-defined as its parameters grow. Distinguish a genuine family from merely increasing a fixed experiment's word length, precision or runtime.
6. Prepare an independent-review packet containing the derivations, assumptions, counterexamples, known attacks and precise questions. Seek review by a mathematician/mechanics specialist and a cryptographer.

**Required outputs:**
- a frozen-baseline note;
- a mathematical opportunity / no-opportunity report;
- a complete candidate-problem specification, only if one is actually derived;
- an independent-review response record.

**Exit gate:** PASS only if an independently understandable, mechanics-justified, scalable problem is precisely defined and its mathematical assumptions survive review. Otherwise record NO-GO or INCONCLUSIVE and do not proceed as though a primitive exists.

### Stage 2 — Cryptographic Feasibility, Adversarial Testing and Go/No-Go

**Status: BLOCKED until Stage 1 produces a justified candidate**  
**Purpose:** determine whether any Stage 1 candidate can support defensible cryptographic security.

Work sequence, conditional on a Stage 1 candidate:

1. Define the exact security game, adversary capabilities, success event, public/secret boundary, instance sampler and correctness/failure behaviour.
2. Re-run all relevant known attacks against the complete candidate, not a simplified proxy: algebraic reconstruction, collisions, preimage search, dynamic programming, meet-in-the-middle, lattice/integer methods, SAT/SMT and hybrid methods where applicable.
3. Establish concrete classical time, memory and query costs across a meaningful parameter range. Do not treat failure of one attack as evidence of hardness.
4. Analyse quantum attacks using candidate-specific reversible evaluation costs, logical qubits, gates, depth, oracle construction and error-correction overhead where these can be justified. Generic Grover query complexity alone is not a security estimate.
5. Seek an explicit reduction to a well-studied problem or state a new assumption with a precise distribution and falsifiable attack surface. Obtain independent cryptanalysis.
6. Compare any proposed primitive and parameter set with established cryptographic standards and known post-quantum constructions.

**Required outputs:**
- formal security specification and threat model;
- reproducible classical/quantum attack report;
- reduction or explicit-assumption document;
- independent cryptanalysis report;
- signed-off GO / NO-GO / INCONCLUSIVE decision.

**Exit gate:** GO only if correctness, a defensible hardness basis, concrete parameter margins and independent review all support the specific primitive. Otherwise stop. Do not design or advertise a primitive merely to keep the roadmap moving.

### Stage 3 — Final Research Validation and Publication

**Status: NOT STARTED**  
**Purpose:** publish exactly what the evidence supports.

There are two legitimate publication outcomes:

**A. If Stage 2 is GO**
- freeze the exact reviewed source commit and mathematical specification;
- reproduce all tests, benchmarks, attacks and parameter estimates from a clean environment;
- complete implementation, side-channel, fault, protocol and dependency review appropriate to the primitive;
- obtain final independent review;
- prepare a cryptographic manuscript and software archive with carefully bounded security claims;
- validate metadata, rights, checksums, figures, citations and exact source provenance before Zenodo deposition.

**B. If Stage 1 or Stage 2 is NO-GO / INCONCLUSIVE**
- publish the mathematical framework, reproducible implementation, attack methodology, measured negative results and open questions as mathematical/cryptanalytic research;
- explicitly state that no secure primitive or post-quantum capability has been established;
- do not market or label the result as encryption, a KEM, signature, secure hash or PQC.

**Required outputs:** final evidence audit, reproducibility package, manuscript, figures, metadata, archive/checksums, publication-readiness decision and (only after actual deposit) the minted DOI.

**Exit gate:** every claim in the publication is traceable to evidence at the exact archived commit; no unverified DOI, peer-review status or security claim is asserted.

## 3. Global rules

1. Preserve the original SABNAM mathematical formula and verified conventions. No replacement formula to evade an attack.
2. No arbitrary coupling, hidden key, extra state variable or security parameter without a derivation and explicit model.
3. A larger alphabet, longer word, larger output, numerical instability or slower runtime is not a hardness proof.
4. Distinguish ideal mathematics, finite encoding, symbolic attack model and implementation behaviour.
5. A test pass is software evidence, not a proof, security reduction, external review or post-quantum result.
6. Preserve negative findings, failed attacks, original derivations and provenance. Retire obsolete navigation, not irreplaceable evidence.
7. All work stays on this branch. No new branch, PR, merge, or edits to Alpha or the Mathematics Foundation publication branch.
8. Do not publish or deploy a cryptographic primitive unless Stage 2 explicitly reaches GO.

## 4. Current stage ledger

| Remaining stage | Status | Dependency |
|---|---|---|
| Stage 1 — Mathematical Opportunity and Independent Review | NOT STARTED | Existing verified baseline |
| Stage 2 — Cryptographic Feasibility and Go/No-Go | BLOCKED | Stage 1 must pass |
| Stage 3 — Final Research Validation and Publication | NOT STARTED | Publish evidence-backed outcome; primitive publication requires Stage 2 GO |

## 5. Evidence retained from the completed foundation

| Completed investigation | Canonical record |
|---|---|
| Local independent rolling-connection derivation | [Independent verification](INDEPENDENT_ROLLING_CONNECTION_VERIFICATION_2026-12-07.md) |
| Global prescribed-control contact/path model | [Stage 2 model](STAGE_2_GLOBAL_CONTACT_PATH_MODEL.md) |
| Information surviving gauge reduction | [Stage 3 information audit](STAGE_3_INFORMATION_SURVIVING_GAUGE_REDUCTION.md) |
| Finite problem and scaling feasibility | [Stage 4 feasibility](STAGE_4_PARAMETERIZED_PROBLEM_FEASIBILITY.md) |
| Adversarial cryptanalysis and negative decision | [Stage 5 cryptanalysis](STAGE_5_ADVERSARIAL_CRYPTANALYSIS.md) |
| Claim boundaries and assumptions | [Security assumptions](CRYPTOGRAPHIC_ASSUMPTIONS_AND_SECURITY_CLAIMS.md) |
| Current security decision | [Security gate status](SECURITY_GATE_STATUS.md) |
| Complete navigation | [Documentation map](CRYPTOGRAPHIC_DOCUMENTATION_MAP.md) |

These completed-stage numbers are retained solely to preserve traceability to the existing reports. The active forward plan contains only the three stages above.
