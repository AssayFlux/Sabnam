# Documentation rebuild register

**Controlled destination:** `Publication/Novel-Theorem/v0.1.2`  
**Rule:** active documentation is being rewritten to one current scientific position. Archived source copies under `provenance/` remain byte-for-byte historical evidence and are not rewritten.

## Active documentation inventory

The active theorem branch currently has 80 Markdown/text documents outside `provenance/`. The root README, masterplan, north star, roadmap, changelog, provenance guide, theorem plan, rights notice, two architecture documents, paper README and Stage 2 README have been freshly rewritten in the current documentation pass.

The following classes still require fresh reconciliation:

| Area | Active documents | Required treatment |
|---|---|---|
| Root governance | `DEDICATION.md` and remaining root guidance | Preserve authorial intent; reconcile branch and scope references |
| Benchmarks | `benchmarks/STEP_1_ANALYTICAL_BENCHMARKS.md` | Mark historical benchmark results by exact commit and limitations |
| Architecture and release | `docs/ZENODO_RELEASE_CHECKLIST.md` | Remove stale release instructions from theorem workflow; retain historical archive facts |
| Paper workspace | Figure catalog, publication checklist, upload guide, reproducibility statement, results/tables and three draft manuscripts | Rebuild as theorem-branch research material; do not imply a submission-ready theorem |
| Research records | All active `research/*.md` documents | Reconcile duplicated v0.1.0/Alpha records against the frozen snapshots; classify as current, historical, superseded, or rejected |
| Theorem records | All active `research/theorem/*.md` documents | Maintain current formula IDs, proof statuses, branch provenance and explicit open obligations |

## Rewritten in this pass

- `README.md`
- `MASTERPLAN.md`
- `NORTH_STAR.md`
- `ROADMAP.md`
- `CHANGELOG.md`
- `BRANCH_PROVENANCE.md`
- `THEOREM_RESEARCH_PLAN.md`
- `RIGHTS_AND_REUSE.md`
- `docs/SABNAM_MATHEMATICAL_ARCHITECTURE.md`
- `docs/SABNAM_RESEARCH_ARCHITECTURE.md`
- `paper/README.md`
- `experiments/stage2/README.md`

## Rebuild rules for remaining documents

1. Do not copy stale branch names, release states, DOI claims or old workflow instructions into current guidance.
2. Preserve numerical results only with their exact source commit, run identifier, parameters and interpretation.
3. Mark superseded formulas and withdrawn calculations explicitly; never erase the correction history.
4. Distinguish a model assumption, derivation, implementation, test, numerical observation, proof and external review.
5. Keep the thin-lamina and homogeneous-solid mechanics separate.
6. Keep point-mode-only results separate from segment-flow results.
7. Do not promote cryptographic research into a security claim.
8. Do not change the contents of the provenance archives.

## Completion criterion

This register is complete only when every active Markdown/text path outside `provenance/` has been opened, reviewed, rewritten or explicitly retained with a reason, and its internal links and status statements have been checked. The present pass is not yet complete.
