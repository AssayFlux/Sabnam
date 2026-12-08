# SABNAM Theorem Research Plan — v0.1.2

**Branch:** `Publication/Novel-Theorem/v0.1.2`  
**Research programme:** Global Hybrid Contact Geometry and Topology  
**Status:** Research programme opened; no new theorem is claimed or established by this plan.  
**Parent:** Alpha at `26d10410c1a5a51f8ca1a58b8d2a1ba42921ed1f`

## 1. Purpose and scope

This branch is the dedicated, publication-oriented workspace for investigating whether the existing SABNAM contact-mechanics framework supports a rigorous new theorem about global admissible no-slip paths when the support contact changes between point-contact and segment-contact configurations.

The intended subject is the global geometry and topology of a stratified hybrid contact system. The target is a mathematically precise classification result, or a rigorous obstruction/counterexample if a complete classification is false.

The working title is **Global Hybrid Contact-Path Classification**. It is a research question, not a novelty claim.

## 2. Source material and preservation

This branch is based on the Alpha branch snapshot identified above. It also archives the complete tracked-file snapshots of:
- `Publication/Mathmatics-Foundation/v0.1.0`
- `Publication/Cryptographic-Capabilities/v0.1.1`

The archived copies are placed under `provenance/` and are source records, not active files to be silently edited. Their contents and historical conclusions must be retained. In particular:
- the mathematical foundation and its proof/claim status remain distinguishable from new work;
- the cryptographic research record, including negative results and NO-GO conclusions, is preserved as historical evidence;
- no result is upgraded from conjecture or computational evidence to theorem without a complete proof;
- established mathematics (including rigid-body configuration spaces, standard Lie-group facts, classical rolling constraints, and standard topological invariants) must not be presented as newly discovered.

See `BRANCH_PROVENANCE.md` for exact source commit identifiers and archive policy.

## 3. Central mathematical problem

Construct and analyse the full admissible path space for a rigid convex body whose active support contact can lie in different strata, at minimum:
- a point-contact stratum (Q_p);
- a segment-contact stratum (Q_s);
- their admissible transition/tie set (Q_{ps}).

For each stratum, define the configuration variables, support geometry, admissible velocity constraints, and regularity assumptions. Then define precisely which transitions and hybrid paths are allowed.

The main question is:

> Under explicit geometric and regularity hypotheses, what invariants are necessary and sufficient to classify admissible hybrid no-slip paths up to a carefully defined equivalence, while retaining their complete rigid-body endpoint data?

A candidate notation is
[
\mathfrak C:\mathcal P/\!\sim\;\longrightarrow\;\mathcal I,
]
where (mathcal P) is the rigorously defined admissible hybrid path space, (sim) is a specified equivalence relation, and (mathcal I) is a proposed invariant space. This map is only a research scaffold. Its well-definedness, completeness, and even the adequacy of the proposed invariants remain to be proved.

## 4. Research stages and gates

### Stage 0 — Source and claim reconciliation
1. Read the archived foundation, Alpha research, and crypto negative-result records.
2. Build a claim ledger separating proved statements, conditional derivations, numerical observations, conjectures, and rejected claims.
3. Record assumptions and notation conflicts before deriving anything new.

**Gate:** every reused statement has a traceable source and an explicit epistemic status.

### Stage 1 — Definitions and model closure
1. Define the body, support function, orientation, pose, contact set, and contact strata.
2. Define point- and segment-contact admissible twists directly from no-slip compatibility.
3. Define transition states and admissible transition regularity (piecewise-(C^1), absolutely continuous, or another justified class).
4. Specify whether positive-duration segment-contact intervals are allowed.
5. Separate geometric admissibility from dynamic force/energy admissibility.

**Gate:** definitions are internally consistent, nonempty, and supported by examples and counterexamples.

### Stage 2 — Global admissible path space
1. Construct the path space with its topology and endpoint map.
2. Characterize admissible concatenations and transition constraints.
3. Determine connected components and equivalence relations without assuming the hybrid space is a smooth manifold.
4. Check whether the known restricted homotopy result extends when positive-duration segment-flow intervals are admitted.

**Gate:** all claims quantify over a precisely defined path class; no hidden smoothness or transition assumptions.

### Stage 3 — Candidate invariants and holonomy
1. Identify geometric, topological, and endpoint invariants.
2. Derive any stratum-wise connection from the actual no-slip constraints.
3. Derive and verify transition/concatenation laws.
4. Test whether the proposed invariant set is complete; construct adversarial pairs of paths with matching candidate invariants but inequivalent paths.

**Gate:** invariants are proved invariant and tested for completeness, not merely correlated numerically.

### Stage 4 — Theorem or obstruction
1. State the strongest theorem supported by the model.
2. Prove necessity and sufficiency, including boundary and degenerate cases.
3. If the proposed classification fails, publish a counterexample and the corrected, weaker theorem.
4. Compare the precise theorem statement against relevant literature before claiming novelty.

**Gate:** independent derivation, explicit hypotheses, complete proof, and a documented novelty comparison.

### Stage 5 — Reproducibility and publication
1. Add symbolic derivations and numerical checks only as supporting verification.
2. Add tests for definitions, transition cases, invariants, and counterexamples.
3. Record software versions, commands, tolerances, and limitations.
4. Prepare a self-contained manuscript with definitions, theorem, proof, examples, limitations, and references.
5. Perform a clean repository and citation audit.

**Gate:** proof is primary; computation is reproducibility evidence, never a substitute for proof.

## 5. Required research artifacts

Planned files (to be added only as the work reaches the relevant stage):
- `research/theorem/CLAIM_LEDGER.md`
- `research/theorem/DEFINITIONS_AND_ASSUMPTIONS.md`
- `research/theorem/HYBRID_PATH_SPACE.md`
- `research/theorem/TRANSITION_REGULARITY.md`
- `research/theorem/INVARIANT_CANDIDATES.md`
- `research/theorem/COUNTEREXAMPLE_REGISTER.md`
- `research/theorem/PROOF_DRAFT.md`
- `research/theorem/LITERATURE_AND_NOVELTY_REVIEW.md`
- `paper/theorem_v0.1.2/MAIN_MANUSCRIPT.md`
- `research/THEOREM_RESEARCH_CHANGELOG.md`

These are a roadmap, not a claim that the files or results already exist.

## 6. Research integrity rules

- Do not invent equations and label them discoveries.
- Do not rename established mathematics and claim novelty.
- Do not claim a theorem before a complete proof exists.
- Do not suppress failed approaches, counterexamples, or negative results.
- Do not treat numerical agreement as proof.
- Do not claim external peer review unless it occurred.
- Cite original sources and verify bibliographic metadata.
- Preserve all publication snapshots and historical records.
- Keep this branch isolated; do not merge or cherry-pick it into other branches without a separate, explicit authorization.

## 7. Out of scope for this branch

- No cryptographic construction or security claim. Existing crypto research is retained only as provenance.
- No physical prototype requirement as a prerequisite for a purely mathematical theorem.
- No rewrite of the v0.1.0 mathematical publication.
- No alteration of the existing v0.1.1 cryptographic research record.
- No automatic release tag or DOI creation.

## 8. Initial success criterion

The first deliverable is not a theorem. It is a verified mathematical problem specification: a closed definition of the hybrid contact path space, a claim ledger, and an explicit list of unresolved proof obligations. Only after that foundation survives adversarial review should a theorem statement be attempted.


---

## 9. Reconciled theorem baseline and repository-wide verification

A restricted pairwise hybrid homotopy theorem already exists in the v0.1.1 research snapshot. It connects the specified winding-1 and winding-3 strict point-mode loops with the complete (SE(3)) endpoint fixed, under the prescribed-control, piecewise-(C^1), isolated-transversal-switch convention. It does not include positive-duration segment-flow intervals and is not a global classification theorem.

The theorem branch will first independently re-prove that baseline result, then investigate the extension to genuine positive-duration segment-contact arcs. The exact statement, proof dependencies and exclusions are recorded in [BASELINE_THEOREM_AND_EXTENSION_TARGET.md](research/theorem/BASELINE_THEOREM_AND_EXTENSION_TARGET.md).

The repository-wide equation audit and proof workflow are now defined in:
- [Repository mathematical audit](research/theorem/REPOSITORY_AUDIT_2026-12-08.md)
- [Formula verification master plan](research/theorem/FORMULA_VERIFICATION_MASTER_PLAN.md)
- [Formula ledger](research/theorem/FORMULA_LEDGER.md)

The proof-oriented diagrams are:
- [Contact strata](research/theorem/figures/figure_01_contact_strata.svg)
- [Homotopy parameter square](research/theorem/figures/figure_02_homotopy_square.svg)
- [Proof dependency map](research/theorem/figures/figure_03_proof_dependencies.svg)

These diagrams explain the mathematical structure; they are not proof evidence. The first-pass audit does not certify every formula. Exhaustive formula-level verification remains the next gated task.


## 10. Branch-control clarification (2026-12-08)

The active branch has been renamed to `Publication/Novel-Theorem/v0.1.2`. This is the sole destination for this programme. No additional branches or pull requests are to be created; the three frozen source branches and their archived snapshots remain unchanged. All subsequent theorem research, formula audits, proofs, corrections and manuscript work stay on this branch.
