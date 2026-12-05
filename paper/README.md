# SABNAM paper workspace

## Files

- `SABNAM_mathematical_manuscript_draft.md` — current mathematical and computational manuscript draft.
- `PUBLICATION_READINESS_CHECKLIST.md` — proof, novelty, mechanics, reproducibility and submission gates.
- `references.bib` — BibTeX records for the principal oloid, geometric-mechanics and rigid-body references.
- `../research/EIGHT_GATE_COMPLETION_DOSSIER.md` — consolidated status and proof obligations for the eight outstanding research gates.
- `../research/REGULARIZED_CONTACT_MODEL_AND_WELLPOSEDNESS.md` — equations, implementation scope, dissipation identity and global well-posedness proof for the compliant finite-site model.

## Manuscript status

This is a research draft, not a journal-ready original-theory submission. It includes proofs for the stated support-face and no-slip propositions, a signed two-contact continuation, a branch-specific full-cycle zero-winding result, conditional contact-energy propositions, and a global existence-and-uniqueness theorem for the selected regularized compliant finite-site ODE. The latter does not establish well-posedness for rigid set-valued Coulomb impacts. The novelty of these results has not been established against the full geometric-mechanics and rolling literature.

The repository README is maintained as a Vancouver-style scientific paper summary. The manuscript and README must use consistent definitions, frame conventions, assumptions, reference numbering and research-status claims.

## Before typesetting

1. Reconcile every numeric reference in the Markdown manuscript with its BibTeX key.
2. Check source equations, page numbers, DOI/arXiv metadata and all cited claims against primary sources.
3. Obtain independent proof review and an explicit novelty assessment.
4. Generate every figure and numerical table from versioned source scripts.
5. Choose the target journal's LaTeX class and bibliography style.
6. Archive the exact manuscript and software commit together; do not invent a DOI.
7. Keep the eight-gate dossier synchronized with any change in solver scope, physical model, theorem status or security claim.

The manuscript intentionally avoids claiming experimental validation, a new general mathematical invariant, cryptographic hardness or post-quantum security.


- [Step 1 mechanics and numerical engine completion record](../research/STEP_1_MECHANICS_COMPLETION.md)
