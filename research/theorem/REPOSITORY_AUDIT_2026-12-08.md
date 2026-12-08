# Frozen-source formula candidate triage — 2026-12-08

**Destination:** `Publication/Novel-Theorem/v0.1.2`  
**Inputs:** frozen source inventory and CI artifact `sabnam-formula-occurrence-candidates` from run `48030849683` (head `4ffb3b979a56c4ad22376cef1a25e980fd63968c`)  
**Purpose:** distinguish extraction coverage from mathematical formula verification. This report is a triage checkpoint, not a completed semantic census.

## 1. Integrity and coverage

The frozen inventory contains 500 branch/path occurrences across the exact frozen commits:

| Frozen source branch | Candidate line occurrences |
|---|---:|
| `Alpha` | 4,328 |
| `Publication/Mathmatics-Foundation/v0.1.0` | 3,578 |
| `Publication/Cryptographic-Capabilities/v0.1.1` | 7,847 |
| **Total** | **15,753** |

The extraction verified all 500 inventoried path occurrences and 256 distinct text-eligible blob SHAs before decoding. It emitted 15,753 candidate lines and 5,493 whitespace-normalized exact-line fingerprints. These counts are not counts of formulas, theorems, or semantically distinct mathematical statements.

## 2. Deduplication levels actually achieved

The artifact can be reduced without losing provenance at three different levels:

| Level | Count | What it means |
|---|---:|---|
| Frozen path occurrences | 500 | Same blob may appear in multiple branches/paths |
| Distinct text blobs | 256 | Exact Git blob identity |
| Candidate line occurrences | 15,753 | High-recall line hits, including non-formula noise |
| Exact whitespace-normalized fingerprints | 5,493 | Identical line text after whitespace normalization only |
| Unique candidate lines within distinct blobs | 8,162 | Deduplicated by (blob SHA, line number) |
| Markdown candidate lines within distinct blobs | 4,729 | Includes display blocks, prose and equation-like lines |
| Unique exact Markdown line fingerprints | 2,451 | Not semantic equivalence classes |
| Python candidate lines within distinct blobs | 1,954 | Code arithmetic/function references; requires equation-to-code interpretation |
| SVG candidate lines within distinct blobs | 1,398 | Includes path coordinates and drawing attributes; not automatically mathematical content |

The remaining distinct-blob candidates include bibliography and configuration/data lines. The extractor's family hints are keyword-based, can overlap, and are not authoritative classifications.

## 3. Why the original 15,753-row output is not a formula ledger

The extractor intentionally over-collects. Examples of false-positive classes include:
- ordinary assignments and arithmetic in build scripts, tests and plotting code;
- SVG path coordinates, viewBox values and layout attributes;
- numeric constants that are not model parameters;
- bibliographic metadata and prose containing mathematical vocabulary;
- repeated formulas printed in several manuscripts or copied across frozen branches.

Conversely, a formula can be expressed in prose, split over several lines, embedded in a table/figure, or written without any token recognized by the extractor. The candidate count is therefore neither a reliable upper nor lower bound on the number of mathematical objects.

## 4. Formula-family routing

The existing canonical family map remains the working taxonomy:

| Family | Scope | Primary theorem-branch audit |
|---|---|---|
| F0 | Frames, twists, pose, quaternion and Pauli/SU(2) conventions | `CONVENTION_AUDIT_F0_2026-12-08.md` |
| F1 | Support geometry, exposed faces, tie set and segment geometry | `SUPPORT_FACE_AND_NO_SLIP_AUDIT_F1_2026-12-08.md` |
| F2 | Pose derivative, no-slip and frame covariance | `KINEMATICS_AND_FRAME_COVARIANCE_AUDIT_F2_2026-12-08.md` |
| F3 | Switching, tie regularity and junction conditions | `SWITCHING_REGULARITY_AUDIT_F3_2026-12-08.md` |
| F4 | Inertia, reduced mechanics, reactions and friction feasibility | `F4_HOMOGENEOUS_SOLID_AND_REDUCED_MECHANICS_AUDIT_2026-12-08.md` |
| F5 | Regularized finite-site contact ODE | `F5_REGULARIZED_CONTACT_ODE_AUDIT.md` |
| F6 | Frictionless rigid impact and complementarity | `F6_F7_IMPACT_AND_SU2_AUDIT_2026-12-08.md` |
| F7 | Pauli algebra and SU(2) propagation | `F6_F7_IMPACT_AND_SU2_AUDIT_2026-12-08.md` |
| F8 | Contact-axis winding and sampling certificate | `F8_CONTACT_AXIS_TOPOLOGY_AND_SAMPLED_WINDING_AUDIT_2026-12-08.md` |
| F9 | Local point-contact connection and holonomy | `FORMULA_LEDGER.md` and frozen-source connection audit |
| F10 | Segment tie-orbit, period, spinor lift and translation | `INDEPENDENT_SEGMENT_STRATUM_DERIVATION_2026-12-08.md` |
| F11 | Restricted pairwise homotopy and hybrid path-space theorem | `BASELINE_HOMOTOPY_INDEPENDENT_PROOF_AUDIT_2026-12-08.md` |
| F12 | Finite endpoint encoding and attack boundaries | `F12_FINITE_ENDPOINT_AND_CRYPTO_ATTACK_AUDIT_2026-12-08.md` |

Family routing is not formula assignment: each exact occurrence still needs a canonical ID, full assumptions/conventions, derivation, code/test mapping and literature disposition. In particular, the same printed expression under different mass models, frames, signs, domains or normalizations must remain separate until equivalence is proved.

## 5. Mathematical objects already identified, but not globally occurrence-closed

The current ledger has canonical family identifiers for:
- spatial/body pose and twist conventions;
- circle support minima, convex-hull support, active minimizers and exposed-face selection;
- tie identities, segment direction/length and discriminator derivatives;
- point/segment no-slip constraints and switching compatibility;
- thin-lamina and homogeneous-solid inertia, reduced coefficients, potential and reaction reconstruction;
- regularized contact force, dissipation, Lipschitz and continuation claims;
- frictionless impact Jacobian, Delassus matrix, restitution LCP and energy identity;
- Pauli/SU(2) product, conjugation and chronological propagation;
- contact-axis degree, local connection curvature and rectangle holonomy;
- segment-orbit first integral, elliptic period, spinor sign and translation;
- restricted homotopy construction and its hypotheses;
- finite endpoint quantization, schema, bounded reconstruction and security non-claims.

This is a family-level index, not a claim that every occurrence across all frozen files has been assigned or independently verified.

## 6. Remaining acceptance work

To close the formula-census gate, the next required artifact must provide an occurrence-level disposition for every candidate line and every additional formula/claim discovered by full document reading:
1. `FORMULA`: canonical formula ID, normalized expression and preserved source occurrences;
2. `CLAIM/LEMMA/THEOREM`: canonical claim ID, hypotheses and proof status;
3. `IMPLEMENTATION`: source-to-mathematics mapping and test oracle;
4. `PARAMETER/CONSTANT`: units, model role and admissible range;
5. `FIGURE/ANNOTATION`: mathematical assertion or explicitly non-mathematical drawing coordinate;
6. `BIBLIOGRAPHY/METADATA`: reference identity and claim supported;
7. `NONMATHEMATICAL`: explicit exclusion reason.

Exact-line fingerprints may seed grouping, but must never be promoted to semantic equivalence without an equivalence argument. All excluded candidates must retain their path/line/blob provenance. The candidate extractor must also be checked for false negatives by reading every formula-bearing document and comparing its equations/claims against the occurrence index.

**Disposition: OPEN.** Extraction coverage is reproducible; semantic deduplication, complete occurrence disposition and formula-to-proof/test traceability are not yet complete. No Step-2 or Step-3 work is authorized by this checkpoint.


## 7. Second-pass Python AST extraction

The theorem-branch CI now runs `scripts/formula_ast_census.py` against every frozen Python path occurrence. Run `48036262914` verified all 157 Python path occurrences and 69 distinct Python blob SHAs, with zero decode/syntax failures. It emitted:

| AST candidate measure | Count |
|---|---:|
| Arithmetic expression nodes | 8,398 |
| Unary expression nodes | 1,616 |
| Mathematical-call candidates | 1,727 |
| Mathematical-comparison candidates | 1,091 |
| **Total AST expression nodes** | **12,832** |
| Exact whitespace-normalized expression fingerprints | 3,734 |

These include substantial non-mathematical code (e.g. rendering, indexing, color conversion and ordinary control expressions). They are a second high-recall source index, not 12,832 formulas. The family hints are still heuristic. The AST output complements the 15,753 line candidates; the two counts must not be added and called formulas because they overlap and use different extraction units.

A source-code structural scan of the 69 Python blobs identified production modules, tests/oracles, benchmarks, examples, visualization assets and automation. It also exposed a missing ledger family: `FLOW-001`, the standard reversible complex-plane rotation flow in `src/sabnam/complex_flow.py`, with five mapped tests. This is now recorded in the formula ledger as a baseline standard result, not a novel SABNAM identity.

The AST extraction CI run passed on the four supported Python versions. Full semantic classification and source-to-derivation/test review remain open.


## 8. Non-canonical visualization and benchmark code

The AST inventory deliberately includes code that is not part of the theorem's mathematical model. A source-level check of the two `Assets/` Python blobs found:
- `Assets/oloid.py` is geometry/projection and SVG/PNG rendering code;
- `Assets/oloid_gif_production.py` contains a visual rolling animation model: circle support-point calculations, a finite-difference Newton-style `_settle` projection, and fixed-increment `simulate(dtheta, steps)`. This is a visualization procedure, not the exact segment-orbit ODE, not a validated rigid-contact integrator, and not proof evidence.

The 12,832 AST candidates partition by source-path role as follows:

| Path role | AST nodes | Required treatment |
|---|---:|---|
| Production source | 6,472 | Map each mathematical expression to a canonical formula and implementation contract |
| Tests and independent oracles | 4,252 | Map to the formula under test; distinguish independent oracle from production reuse |
| Visualization assets | 1,152 | Classify rendering/animation math separately; never use as theorem evidence without independent derivation |
| Benchmarks and attack experiments | 519 | Treat as computational evidence with explicit limits |
| Worked examples | 330 | Illustrative only; map any novel mathematical claim back to a proof |
| Figure generation | 54 | Presentation only |
| Repository automation | 53 | Exclude non-mathematical metadata/control expressions with provenance retained |

The segment-orbit and spinor-holonomy benchmark scripts are numerical cross-checks, not production integrators. The authoritative analytic derivation remains the theorem-branch segment-stratum derivation; the authoritative production-code boundary remains documented in the F10 audit.

**Disposition:** role classification reduces the risk of treating all AST expressions as scientific formulas, but the individual production expressions and formula-bearing Markdown documents still require canonical assignment and review.


## 9. Additional source-theorem dispositions

A full read of the frozen hybrid-contact/coupling note and preliminary manuscript identified three additional canonical records:
- **CONTACT-001:** conditional non-positive contact power for maximum-dissipation Coulomb traction with persistent contact and zero normal velocity on the support of the normal measure;
- **IMP-002:** the single frictionless normal-impact restitution energy identity, which is not a multi-contact frictional result;
- **CONN-004:** geometry/contact data alone do not select a unique internal SU(2) connection on a fixed principal bundle.

The proof audit is `INTERNAL_CONNECTION_AND_CONTACT_POWER_AUDIT_2026-12-08.md`. It explicitly distinguishes the F9 translational rolling connection from an internal SU(2) gauge connection. These are standard conditional results and model-identifiability boundaries, not claims of a new physical coupling.


## 10. Third-pass delimited Markdown math census

The theorem-branch CI now runs a dedicated parser over all 275 Markdown path occurrences in the frozen inventory. Run `48039940647` verified the Markdown blobs and extracted:

| Measure | Count |
|---|---:|
| Markdown path occurrences | 275 |
| Distinct Markdown blob SHAs | 151 |
| Distinct blobs containing at least one delimited math span | 67 |
| Delimited inline/display/environment math spans | 5,348 |
| Exact whitespace-normalized expression fingerprints | 1,540 |
| Relation/operator-bearing spans (heuristic) | 3,663 |
| Exact fingerprints among relation/operator-bearing spans | 1,213 |
| Unclosed display delimiters | 0 |
| Control characters inside extracted spans | 0 |

Many spans are single symbols, type names or notation declarations (for example `\chi`, `SU(2)`, `SO(3)`), so neither 5,348 nor 1,540 is a formula count. The 3,663 relation/operator-bearing subset is also only a heuristic. The parser does not cover un-delimited prose mathematics; the original line census remains necessary for those cases. Exact fingerprints are not semantic equivalence classes, and repeated source copies are preserved.

This third pass complements rather than replaces the line-level and Python-AST indexes. Full semantic grouping and occurrence-to-canonical-ID mapping remain open.


## 2026-12-08 unified-index and route-fallback checkpoint

CI run `48044089353`, commit `94f1014ef8b112b7b3b58cdd5af46cee86a5f7db`, passed the Python 3.10–3.13 matrix and built the unified index.

The unified candidate index contains 33,933 rows:
- line-level: 15,753;
- Python AST: 12,832;
- delimited Markdown math: 5,348.

Using hierarchical heading and source-module fallback, family routing now yields:
- line-level: 11,472 heuristically routed / 4,281 unrouted;
- Python AST: 10,667 heuristically routed / 2,165 unrouted;
- Markdown math: 4,710 heuristically routed / 638 unrouted.

There are 33,843 exact same-source-location groups and only 33 groups observed in multiple extractor layers. The unified index preserves extractor provenance and leaves all rows `UNREVIEWED` / `PENDING_SEMANTIC_REVIEW`. The family hints are not canonical formula IDs. Gate A remains open.


## 2026-12-08 no-candidate and attack-schema reconciliation

The latest exact-head run `48047441091` produced 34,081 unified candidate rows from 500 frozen path occurrences. The path-coverage report records 373 paths with candidates and 127 with no heuristic candidates. There are 82 distinct no-candidate path/blob pairs; all path reviews remain open.

Manual review found plain-text mathematical/algorithmic statements in the Step 2/3/7 reports and an adverse 4.6313% rotated-SPD numerical observation. The fixed-alphabet DP bound is independently re-derived in CRY-006; the Step 2/3/7/8 endpoint attack measurements are quarantined under CRY-007 because they used the retired quaternion schema. See `FROZEN_SOURCE_UNDELIMITED_MATH_REVIEW_2026-12-08.md`.
