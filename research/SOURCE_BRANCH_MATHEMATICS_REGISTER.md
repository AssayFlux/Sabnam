# Source-branch mathematics register

This file records what was examined in the historical branches and what mathematical content was consolidated into the pure-mathematics Theorem branch.

## 1. Frozen source snapshots

| Source branch | Commit | Recursive tree entries | Role |
|---|---|---:|---|
| Alpha | \`26d10410c1a5a51f8ca1a58b8d2a1ba42921ed1f\` | 151 | Original research and derivations |
| Publication/Mathmatics-Foundation/v0.1.0 | \`f723ed17b3bcf7cd723f46123cf642fbcc4b31e7\` | 143 | Earlier publication foundation |
| Publication/Cryptographic-Capabilities/v0.1.1 | \`482483f56dfe1ac756e8b1e6987c8b63e32e7830\` | 271 | Later hybrid, spinor and endpoint-homotopy work |
| Publication/Novel-Theorem | \`1197b9d4b134347df4b5c3ba341ab05e978a3987\` | 24 tree entries | Existing pure-mathematics consolidation used as base |

The tree-entry counts include directories and blobs; they are not counts of source documents. No source branch was modified by creating this branch.

## 2. Alpha — mathematical sources examined

- \`research/LITERATURE_AND_NOVELTY_AUDIT.md\`: prior-art boundaries for oloid geometry, SU(2)/SO(3), spatial twists and commutator transport; later support/contact propositions.
- \`research/MATHEMATICAL_PROOF_AUDIT.md\`: support minimization, exposed-face classification, segment no-slip compatibility, winding, model-specific ODE and dynamics boundaries.
- \`research/SABNAM_COMPLETE_MATHEMATICAL_REFERENCE.md\`: consolidated equations and notation.
- \`research/MATHEMATICAL_FOUNDATION_CONTACT_CLOSURE.md\`: contact-complete kinematic closure and support/contact analysis.
- \`research/HYBRID_CONTACT_AND_COUPLING_COMPLETION.md\`: hybrid contact-mode and coupling analysis.
- \`research/MECHANICS_DERIVED_ROLLING_CONNECTION_ALPHA.md\`: local rolling connection and curvature derivations.
- \`research/FINITE_ROLLING_PATH_ENCODING_ALPHA.md\` was not imported as a mathematical theorem source because its main purpose is finite path encoding and cryptographic attack baselines; only relevant kinematic facts are retained in the theorem branch where independently justified.

## 3. Mathematics Foundation v0.1.0 — sources examined

- \`research/PROOF_AND_CLAIM_REGISTER_v0.1.0.md\`: proof status and claim boundaries.
- \`research/PUBLICATION_FOUNDATION_v0.1.0.md\`: earlier mathematical publication dossier.
- \`research/BIBLIOGRAPHY_VERIFICATION.md\`: source verification.
- \`paper/SABNAM_mathematical_manuscript_draft.md\` and \`paper/SABNAM_Vancouver_Manuscript.md\`: prior manuscript drafts.
- \`research/SABNAM_CONTACT_REDUCED_THEORY.md\`: contact-reduced theory.
- \`research/RESEARCH_SCOPE_AND_EVIDENCE_POLICY.md\`: scope and evidence policy.

## 4. Cryptographic Capabilities v0.1.1 — sources examined

- \`research/LITERATURE_AND_NOVELTY_AUDIT.md\`: repeated prior-art assessment and later contact geometry.
- \`research/HYBRID_CONTACT_AND_COUPLING_COMPLETION.md\`: hybrid contact equations.
- \`research/FINITE_ROLLING_PATH_ENCODING_ALPHA.md\`: historical warning and finite path encoding; excluded as cryptographic content.
- \`research/SECURITY_FOUNDATIONS_AND_MATHEMATICAL_GATES.md\`: crypto no-go boundaries; crypto material excluded from this branch.
- The source snapshot contains later segment-orbit and spinor-path audit files. The mathematical results that survived independent derivation are summarized in PROVEN_RESULTS_CATALOG.md and the detailed audit files under research/theorem/.

## 5. Current theorem-source documents retained

The following documents remain in this branch and are controlling detailed records:

- \`research/theorem/BASELINE_HOMOTOPY_INDEPENDENT_PROOF_AUDIT_2026-12-08.md\`
- \`research/theorem/INDEPENDENT_SEGMENT_STRATUM_DERIVATION_2026-12-08.md\`
- \`research/theorem/SEGMENT_STRATUM_FLOW_AND_HYBRID_EXTENSION_ANALYSIS.md\`
- \`research/theorem/SUPPORT_FACE_AND_NO_SLIP_AUDIT_F1_2026-12-08.md\`
- \`research/theorem/KINEMATICS_AND_FRAME_COVARIANCE_AUDIT_F2_2026-12-08.md\`
- \`research/theorem/SWITCHING_REGULARITY_AUDIT_F3_2026-12-08.md\`
- \`research/theorem/SPINOR_PATH_LIFT_AND_CONTACT_POSE_TOPOLOGY_AUDIT_2026-12-08.md\`
- \`research/theorem/CONVENTION_AUDIT_F0_2026-12-08.md\)

## 6. Exclusion policy

This branch is pure mathematics for a research paper. It therefore does not copy:
- Python packages, tests, build configuration or workflows;
- visualization generation code or simulation engines;
- numerical benchmark/attack implementations;
- cryptographic candidate constructions or security claims;
- compliant-contact force models, friction models, impact solvers or physical validation protocols;
- unrelated experimental templates.

Mathematical statements extracted from mixed documents are only included when their assumptions and status are stated. A historical source document is not automatically authoritative: current audited theorem-branch records take precedence when they explicitly narrow or correct an earlier claim.

## 7. Integrity

The source branches are historical and unchanged. This register is an index and provenance map, not a claim that every historical file was imported. It distinguishes selective mathematical consolidation from wholesale copying.


## 8. Additional source retrieval and equation-level provenance (2026-12-08)

The following mathematical source files were retrieved directly from their historical branch refs and used to build the equation-by-equation proof ledger:

### Alpha
- DEDICATION.md (blob 9a95f04daf595d96b33759ff8f6554265c33d65) — source dedication and authorship separation.
- research/SABNAM_COMPLETE_MATHEMATICAL_REFERENCE.md (blob 96f8d5874504861e854c48162c36ae4d2847821a) — consolidated notation, support geometry, no-slip, matrix transport, winding and model boundaries.
- research/MATHEMATICAL_PROOF_AUDIT.md (blob 93d90140db670af52556850445d7c3fdddf21b5f) — proof classification and novelty limits.
- research/MATHEMATICAL_STEP_1_STATE_SPACE.md (blob adef63417d1f44b5ba62f82a868a0c6733c536aa) — state-space definitions.
- research/MATHEMATICAL_STEP_2_ALGEBRA_AND_ACTION.md (blob 994e4489bf305c28170694c7b933b0a5f73a5a1d) — standard matrix algebra and SU(2) action.
- research/MATHEMATICAL_STEP_3_DYNAMICS_REVERSIBILITY_INVARIANTS.md (blob 12e3a9c417d85ee8a87f8876259b542a2cb72963) — standard transport derivation.
- research/MATHEMATICAL_FOUNDATION_CONTACT_CLOSURE.md (blob ab505b10ac6317eb052921d1bf64ee3462dd0b70) — support and contact proof.
- research/SABNAM_CONTACT_REDUCED_THEORY.md (blob a2746022b51fe913ca68c2fa399d1383a933353c) — segment twist and winding proofs.
- research/MECHANICS_DERIVED_ROLLING_CONNECTION_ALPHA.md (blob e1551f488c005e690ad8504520fe18bf72f3841b) — point-mode translational one-form and local curvature.
- research/SABNAM_M1_M5_MATHEMATICAL_RESOLUTION.md — conditional connection, existence/uniqueness and invariant audits; not a new theorem claim.

### Publication/Cryptographic-Capabilities/v0.1.1
- research/FULL_HYBRID_CONSTRAINED_HOMOTOPY_CLASSIFICATION.md (blob 1b247154741c39e7772c08d6b02a410f44e6cde4) — frozen pairwise constructive homotopy proof.
- research/FULL_HYBRID_CONSTRAINED_HOMOTOPY_ENDPOINT_CLOSURE_AUDIT.md (blob 309349e0f31d8f4647f12aaad6e3a9344be2ca22) — endpoint-closure obligations and superseding result pointer.
- research/HYBRID_POINT_SEGMENT_SWITCHING_AUDIT.md (blob 4bbbde0ee1381c2295ce7dda8b7d2cbcd92c19eb) — tie gradient, first-order switch obstruction and grazing calculation.
- research/HYBRID_SEGMENT_TRANSLATION_HOLONOMY_AUDIT.md (blob f9c6dc1c91c9ae980f13b9e0307c6f55efda906e) — exact period, phase, radius, translation and four-lobe holonomy.
- research/HYBRID_SEGMENT_STRATUM_ORBIT_AUDIT.md — segment vector field and orbit.
- research/HYBRID_CONTINUOUS_SPINOR_LIFT_AUDIT.md and research/HYBRID_SPINOR_PATH_CLASS_AUDIT.md — spinor lift and path-class boundaries.

### Proof reconciliation warning

The frozen Cryptographic-Capabilities proof describes isolated transversal point-to-point switches in a piecewise-C¹ convention, with possible one-sided velocity corners. The later Theorem-branch independent proof audit adds a tie-stopping reparameterization: the full twist is made zero at each isolated tie time, so the instantaneous segment no-slip condition is satisfied there as well. The current controlled proof must cite the later tie-stopping construction, not silently conflate the two regularity arguments.

The current proof's translation correction also distinguishes the *per-unit-width holonomy vectors* from an actual width-one rectangle. Actual correction rectangles are subdivided to remain inside the local strict-support chart. This distinction is mandatory.

The branch trees were enumerated at the recorded snapshot commits. The equation ledger is a selective mathematical extraction of the principal theorem-relevant formulas; it is not a claim that every historical implementation, experiment, or mechanics model has been imported.
