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
