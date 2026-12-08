# Repository-wide mathematical and documentation audit — 2026-12-08

**Repository:** `AssayFlux/Sabnam`  
**Controlled destination:** `Publication/Novel-Theorem/v0.1.2`  
**Audit status:** source tree/provenance check completed; exhaustive formula and document-content audit remains in progress

## 1. Frozen source heads

| Branch | Commit | Files | Markdown/text | Python |
|---|---|---:|---:|---:|
| Alpha | `26d10410c1a5a51f8ca1a58b8d2a1ba42921ed1f` | 135 | 69 | 50 |
| Mathematics Foundation v0.1.0 | `f723ed17b3bcf7cd723f46123cf642fbcc4b31e7` | 127 | 67 | 42 |
| Cryptographic Capabilities v0.1.1 | `482483f56dfe1ac756e8b1e6987c8b63e32e7830` | 240 | 141 | 65 |

The exact branch names and preservation rules are in [BRANCH_PROVENANCE.md](../../BRANCH_PROVENANCE.md). The blob-level audit is in [docs/BRANCH_AUDIT_2026-12-08.md](../../docs/BRANCH_AUDIT_2026-12-08.md).

## 2. Provenance integrity

The archived Mathematics Foundation snapshot has 127/127 exact blob matches. The archived Cryptographic Capabilities snapshot has 240/240 exact blob matches. All 135 Alpha paths remain present in the theorem tree; 134 retain identical blobs and the root README has been rewritten for the theorem branch. No source branch was modified.

## 3. Audit scope

The first mathematical pass reviewed the main mathematical reference, proof and claim registers, contact closure, rolling connection, reduced Lagrangian, regularized contact ODE, global path model, pairwise homotopy proof, segment orbit and translation holonomy, switching geometry, selected implementation modules and corresponding tests.

The source inventory is much larger than the subset already re-derived. A high-recall candidate extractor now verifies all 500 inventoried path occurrences and 256 distinct text blobs, producing 15,753 line candidates and 5,493 exact-line fingerprints in CI artifact run `48030849683`. These candidates are not semantically deduplicated or individually reviewed; exact path/line/blob traceability is now machine-generated, while formula classification, canonical IDs and derivation/test links remain open. A document inventory is maintained in [DOCUMENTATION_REBUILD_REGISTER.md](../../docs/DOCUMENTATION_REBUILD_REGISTER.md).

## 4. Correct baseline theorem boundary

The frozen v0.1.1 source records a specific homotopy between one winding-1 loop and one winding-3 loop. Its path convention permits continuous pose, piecewise-(C^1) paths, no-slip on open point-mode intervals, isolated transversal point-branch switches, and one-sided translational-velocity corners without pose resets.

It does not insert positive-duration segment-flow intervals, require globally (C^1) twist continuity, establish force-driven reachability, or classify every admissible path. It must be independently re-proved before being treated as accepted in the new theorem manuscript.

## 5. Reconciled mathematical boundaries

- The support geometry and segment no-slip equations are model-specific kinematic statements.
- The segment tie set has a constrained one-dimensional flow; its scalar reparameterization is not an arbitrary control on the tie set.
- The later exact segment translation audit supersedes the earlier orbit note's open question, but independent derivation remains required.
- The corrected reduced gravitational potential uses the normalized support-plane normal. Results from the earlier unnormalized potential are withdrawn.
- Thin-lamina and homogeneous-solid inertia models are distinct.
- The regularized finite-site contact theorem does not apply to exact set-valued rigid Coulomb contact.
- The impact implementation is a finite frictionless complementarity model.
- SU(2)/Pauli algebra and circle-map degree are standard mathematics.
- The local translational one-form is chart-specific and does not establish hardness.
- The finite endpoint's historical 168-byte encoding is superseded by the later 12-field/288-byte correction; old attacks require rerunning against the corrected encoding.

## 6. Work status

The current theorem branch contains:
- a frozen source inventory and provenance archive;
- a partial occurrence-level formula ledger and a reproducible 15,753-row candidate index covering all 500 frozen-source path occurrences;
- independent derivations for selected conventions, support geometry, switching identities, thin-lamina mechanics, regularized-contact properties and segment-flow reduction;
- a precise record of the restricted homotopy baseline and extension question.

It does not yet contain:
- complete formula extraction for all source occurrences;
- full independent proof of every formula;
- complete homogeneous-solid/reaction/impact/algebra/topology/holonomy audits;
- an independent re-proof of the restricted homotopy theorem;
- a complete hybrid path-space classification;
- external mathematical review or final novelty assessment.

## 7. Status vocabulary

Use `unreviewed`, `needs correction`, `conditionally verified`, `verified for stated model`, `standard result`, `numerical only`, `conjecture`, or `rejected`. Do not use a single undifferentiated “verified” label.

No result is accepted solely because it appears in a manuscript, passes tests, or matches a numerical simulation.


## 8. Automated extraction checkpoint

The committed script `scripts/formula_occurrence_census.py` (blob `93c200270ebb4a9e5f5dc6e575181dfab069e32b`) verified the source SHA of every text-eligible blob and generated a line-addressable candidate index in CI run `48030849683`. The resulting counts are 500 path occurrences, 256 distinct text blobs, 15,753 candidate line occurrences and 5,493 exact whitespace-normalized fingerprints. This closes the machine extraction baseline only. It does not close semantic deduplication, proof review or source-to-test traceability.


## 2026-12-08 extraction expansion

The original line-level census remains unchanged: 500 frozen path occurrences, 256 distinct text blobs, 15,753 line candidates and 5,493 exact-line fingerprints (CI artifact run `48030849683`).

Two independent syntax passes were added to CI:
- Python AST pass: 157 Python path occurrences, 69 distinct blobs, 12,832 arithmetic/unary/math-call/comparison AST nodes, 3,734 exact source-expression fingerprints, zero syntax/decode errors (run `48036262914`).
- Delimited Markdown math pass: 275 Markdown path occurrences, 151 distinct Markdown blobs, 5,348 `\(...\)` / `\[...\]` / math-environment spans, 1,540 exact whitespace-normalized expression fingerprints, zero unclosed display delimiters and zero control characters inside extracted spans (run `48039940647`).

The Markdown pass finds delimited math in 67 distinct blobs; 3,663 spans contain a relation/operator token, but this is still a heuristic rather than a formula count. The AST pass includes ordinary program arithmetic and visualization code. Neither pass performs semantic equivalence, hypothesis reconciliation, proof checking or source-to-test mapping. Their counts overlap with the line-level census and must not be summed.


## 11. Spinor path-lift and contact-pose topology disposition

The frozen spinor audits contribute two standard topological records:
- **LIFT-001:** unique continuous lift of a continuous \(SO(3)\) path to \(SU(2)\) after fixing the initial lift; a continuous contact-mode switch creates no independent lift reset;
- **LIFT-002:** unrestricted fixed-plane contact-pose manifold \(\mathcal C_n\cong SO(3)\times\mathbb R^2\), hence \(\pi_1(\mathcal C_n)\cong\mathbb Z_2\).

These results do not classify the constrained no-slip hybrid path space. The current H1 theorem proves only the designated winding-1/winding-3 pairwise homotopy. Historical wording suggesting a complete global \(\mathbb Z_2\) classification is explicitly superseded by the active proof audit.


## 12. Conditional connection and endpoint-observable theorem families

The frozen M1–M5 resolution is now mapped to active audit IDs:
- **ALG-005:** endpoint-factorized adjoint transport cannot encode closed-path history absent from its endpoint propagator;
- **CONN-005:** existence, uniqueness, unitarity and generator stability for a specified \(\mathfrak{su}(2)\) connection along a prescribed regular path;
- **CONN-006:** curvature controls small-loop holonomy for that specified connection; the explicit abelian example is mathematical only;
- **INV-001/002:** standard unitary-similarity invariants and general co-moving derivative identities.

The source document itself states that no unique physical connection follows from current oloid data. The conditional framework is not a physical SABNAM law and is not implemented.


## 13. Unified occurrence index and hierarchical Markdown routing — 2026-12-08

The three independent extraction layers are now preserved in one generated index:
`UNIFIED_FORMULA_OCCURRENCE_INDEX.csv` (CI artifact `sabnam-formula-occurrence-candidates`, run `48043428052`).

Verified artifact counts:
- Line-level candidate occurrences: **15,753**.
- Python AST expression candidates: **12,832**.
- Delimited Markdown mathematical spans: **5,348**.
- Unified rows, preserving extractor-layer provenance: **33,933**.
- Markdown math spans routed by hierarchical document/heading hints: **4,678**.
- Markdown math spans still unrouted: **670**.
- Markdown distinct whitespace-normalized expression fingerprints: **1,540**.
- Markdown display-delimiter anomalies: **0**.

The family router now carries nested heading context and recognizes additional established families, including ALG-005, CONN-005/006, FLOW-001, INV-001/002 and LIFT-001/002. These are **heuristic routing hints**, not canonical formula assignments.

The unified index explicitly marks every row `UNREVIEWED` / `PENDING_SEMANTIC_REVIEW`. Line-level and Python AST passes still have 6,201 and 5,966 unrouted candidates respectively. The index also contains ordinary code arithmetic, comparisons, constants, prose fragments and overlapping extraction-layer hits. Its 33,933 rows must not be interpreted as 33,933 formulas.

**Gate A remains OPEN.** It cannot close until each candidate has a defensible formula/non-formula disposition, all genuine results have canonical IDs, semantic equivalence and non-equivalence are resolved with assumptions/conventions preserved, and every frozen-source occurrence is accounted for. The 1,540 exact Markdown fingerprints and exact-expression hashes are not semantic deduplication.


## 14. Latest unified route fallback — 2026-12-08

Run `48044089353` verified the unified 33,933-row index and source-module fallback:
- line-level: 11,472 routed / 4,281 unrouted;
- Python AST: 10,667 routed / 2,165 unrouted;
- Markdown math: 4,710 routed / 638 unrouted.

The fallback routes rows by source path and hierarchical heading when the original extractor emitted `UNCLASSIFIED` / `UNROUTED`. It is only a candidate-family hint. No canonical formula ID or proof status is assigned by this router. All 33,933 rows remain pending semantic review.


## 14. Expanded Gate A occurrence reconciliation — CI run 48046043184

The frozen-source extraction pipeline now produces four linked review products:
1. `UNIFIED_FORMULA_OCCURRENCE_INDEX.csv`: all extractor rows with provenance and routing.
2. `FROZEN_SOURCE_OCCURRENCE_RECONCILIATION.csv`: overlapping source-line intervals joined by source blob/path, with branch copies collapsed only when the underlying blob and line intervals coincide.
3. `FROZEN_SOURCE_PATH_COVERAGE.csv`: every row in the frozen path inventory, including files with no heuristic candidate.
4. `MARKDOWN_MATH_SEMANTIC_REVIEW_REGISTER.csv`: one row per whitespace-normalized unique delimited Markdown expression, with syntactic triage class and all source locations.

Verified output from CI run `48046043184` (all Python 3.10–3.13 jobs succeeded):
- Frozen path inventory: **500 branch/path occurrences** across the three frozen source heads.
- Paths with at least one extractor candidate: **372**.
- Paths with no extractor candidates: **128**. This means no heuristic match was emitted; it is not proof that the file contains no mathematical content.
- Unified extractor rows preserved: **33,933** (15,753 line-level; 12,832 Python AST; 5,348 delimited Markdown).
- Overlapping frozen-source location groups after blob/path/interval reconciliation: **7,226**. All remain unreviewed.
- Location groups with no family hint: **2,029**.
- Delimited Markdown occurrences: **5,348**, across 275 branch/path occurrences and 151 distinct Markdown blobs.
- Whitespace-normalized Markdown expression fingerprints: **1,540**.
- Markdown family-routing misses: **0** after adding explicit review routes. This only closes routing coverage, not semantic review.
- Markdown syntactic triage: 961 equation/mapping candidates; 243 other mathematical expressions; 138 single symbols/tokens; 94 set/structured-object candidates; 89 domain/inequality candidates; 11 numeric literals/expressions; 4 asymptotic/complexity candidates.
- Canonical formula IDs assigned by the syntactic review register: **0**; all 1,540 unique expressions remain unreviewed. Exact whitespace fingerprints are not semantic equivalence.

The line and Python-AST layers still have 3,354 and 2,165 rows, respectively, with no family route. The 128 no-candidate source-path occurrences and all 7,226 location groups require source-level disposition. Multi-family routing is deliberately flagged for human review; broad path routes must not be treated as proof that every expression in a document belongs to every hinted family.

**Gate A remains OPEN.** The pipeline now has substantially better coverage and source traceability, but the actual mathematical classification, canonical-ID assignment, semantic deduplication, and full source-file spot-check are unfinished. No Gate B work is authorized by these extraction results.


## 15. TeX command-boundary correction and refreshed frozen-source census — CI run 48047441091

An additional audit of no-candidate files exposed a false negative in the line-level TeX token detector: the previous backslash-times word-boundary did not recognize commands immediately followed by digits, as in \(\times10^{-13}\). The detector now uses a letter-boundary lookahead and includes common Greek, operator, set and function commands. Regression tests cover \(\times10^{-13}\), \(\sin0.5\), \(\omega_s\), and prose equations with \(\theta\in\).

The refreshed exact frozen-source run passed on Python 3.10–3.13:
- Line-level candidates increased from 15,753 to **15,901**.
- Unified candidate rows increased from 33,933 to **34,081**.
- Reconciled overlapping source-location groups increased from 7,226 to **7,317**.
- Frozen path inventory remains 500; paths with candidates are now **373**, and paths with no heuristic candidates are **127**.
- Markdown math remains 5,348 occurrences / 1,540 whitespace-normalized expression fingerprints, with zero unrouted Markdown occurrences.

This correction demonstrates why the no-candidate file set cannot be assumed non-mathematical. The 127 remaining no-candidate path occurrences are still subject to manual source review; the new detector is not a completeness proof. All 7,317 source-location groups remain unreviewed, and semantic deduplication and canonical formula-ID assignment remain open.

**Gate A remains OPEN.**


## 15. Manual no-candidate review and historical endpoint evidence

The latest path-coverage run records 127 no-candidate path occurrences (82 distinct path/blob pairs). No-candidate means no heuristic match, not no mathematics.

Targeted manual review found:
- plain-text state-aware DP and scaling descriptions in Step 2/3;
- Step 7 reconstruction results explicitly tied to the mis-scaled quaternion endpoint;
- Step 8's fixed-alphabet polynomial formal-state bound (CRY-006);
- finite-endpoint parameter details in the test execution report;
- standard SU(2)/SO(3) and contact-topology statements in the three-branch audit;
- an unreproduced 4.6313% rotated-SPD error at condition number \(10^8\) (NUM-001).

The Step 2/3/7/8 empirical endpoint measurements are quarantined under CRY-007 because their exact source heads used the retired quaternion schema. Full path-by-path disposition of all 127 no-candidate occurrences remains open.
