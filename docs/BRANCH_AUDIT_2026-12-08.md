# Three-branch source audit — 2026-12-08

**Destination:** `Publication/Novel-Theorem/v0.1.2`  
**Audit mode:** exact tree inventory, blob-level provenance verification, README/document review, and claim reconciliation  
**Source refs:** frozen; no source branch was written

## 1. Frozen branch inventory

| Branch | Frozen HEAD | Tracked files | Markdown/text documents | Python files |
|---|---|---:|---:|---:|
| `Alpha` | `26d10410c1a5a51f8ca1a58b8d2a1ba42921ed1f` | 135 | 69 | 50 |
| `Publication/Mathmatics-Foundation/v0.1.0` | `f723ed17b3bcf7cd723f46123cf642fbcc4b31e7` | 127 | 67 | 42 |
| `Publication/Cryptographic-Capabilities/v0.1.1` | `482483f56dfe1ac756e8b1e6987c8b63e32e7830` | 240 | 141 | 65 |
| `Publication/Novel-Theorem/v0.1.2` (audit destination before this report) | `d4f9d6588350b90dd68c356e08b3d4f5c77c3551` | 516 | 288 total docs including provenance | — |

These are tracked-file counts, not counts of unique formulas. Source branches overlap. Formula counts have not yet been established.

## 2. Snapshot integrity

The two publication branches are archived under:
- `provenance/Publication-Mathmatics-Foundation-v0.1.0/`
- `provenance/Publication-Cryptographic-Capabilities-v0.1.1/`

Every tracked file in each frozen publication branch was compared against the corresponding archived path and blob SHA:

| Source snapshot | Files checked | Exact blob matches | Missing or mismatched |
|---|---:|---:|---:|
| Mathematics Foundation v0.1.0 | 127 | 127 | 0 |
| Cryptographic Capabilities v0.1.1 | 240 | 240 | 0 |

The Alpha tree is the first-parent base of the theorem branch. A path/blob comparison found all 135 Alpha paths in the theorem tree; 134 have identical blobs and the root `README.md` has been replaced by the fresh theorem-branch overview. Alpha itself was not modified.

## 3. Source-branch status

### Alpha

- 135 tracked files, including 69 Markdown/text documents and 50 Python files.
- It remains the original development snapshot and is not the theorem programme's write destination.
- Its README and governance documents describe Alpha as the active development branch. That description is historical for this theorem programme and must not be copied into the active theorem-branch guidance.
- The source's mathematical foundation remains useful, but its claims require the formula-by-formula review defined in the theorem ledger.

### Mathematics Foundation v0.1.0

- 127 tracked files, including 67 Markdown/text documents and 42 Python files.
- It is a frozen publication-oriented snapshot, not the current theorem workspace.
- Its README and paper documents contain historical publication metadata, DOI references and release workflow statements. These are version-specific and must not be presented as the status of v0.1.2.
- The branch explicitly distinguishes standard mathematics from model-specific derivations and records limitations of the mechanics and contact solvers. Those boundaries are retained.

### Cryptographic Capabilities v0.1.1

- 240 tracked files, including 141 Markdown/text documents and 65 Python files.
- It contains the most developed hybrid point/segment research, including the restricted pairwise homotopy, local switching audit, segment-stratum orbit, translation holonomy, spinor lift and finite endpoint attack work.
- Its cryptographic assessment explicitly does not establish a cryptographic primitive, hardness assumption, security reduction or post-quantum security.
- Some early documents are chronological records whose statements were later superseded. The audit must preserve chronology rather than silently blend incompatible versions.

## 4. Claim reconciliation and corrections to carry forward

1. **Restricted homotopy:** the winding-1/winding-3 result is a specific pairwise homotopy under the prescribed-control, piecewise-(C^1) convention permitting isolated transversal point-mode switches and velocity corners. It does not classify all paths and does not contain positive-duration segment-flow arcs.
2. **Segment stratum:** later v0.1.1 documents establish a constrained tangent flow on the tie curve and derive its orbit. A tie point is not freely continuable; the segment constraint must hold throughout the interval.
3. **Segment holonomy chronology:** the earlier orbit note says the full pose holonomy remains to be calculated. The later translation-holonomy audit supplies an exact one-cycle translation result. The later derivation supersedes the earlier open-question statement, but still needs independent re-derivation in this branch.
4. **Reduced Lagrangian correction:** the reduced-mechanics note records a correction to support-plane normalization and withdraws results based on the earlier potential. Only the corrected normalized height and potential may be used.
5. **Mass-model separation:** the thin-lamina assembly and homogeneous solid convex hull are different mass distributions. The homogeneous-solid inertia is attributed to prior work and is not a SABNAM discovery.
6. **Finite endpoint encoding:** early 168-byte endpoint reports are historical. Later correction records specify a 12-field, 288-byte representation. Old attack counts and results must not be applied to the corrected encoding without rerunning them.
7. **Translational one-form:** its nonzero local curvature is a point-contact chart result. It is not a globally defined connection over every support stratum and does not establish computational hardness.
8. **Documentation control:** inherited README and roadmap text describing Alpha or the v0.1.0 publication branch as the active destination is stale for the theorem programme. Active theorem-branch navigation has been rewritten.

## 5. Audit depth and remaining limitations

This audit establishes tree inventories and exact archival integrity. It also reviewed the principal branch READMEs, masterplans, roadmaps, architecture documents, the restricted hybrid homotopy proof, switching/orbit/holonomy records, reduced-Lagrangian note, regularized-contact note, and cryptographic-scope assessment.

It does **not** claim that every equation in all 277 source-branch documents, Python expressions, tests, SVG labels, numeric constants or bibliography entries has been manually checked. That is the separate formula-extraction and verification programme. No full test suite was executed as part of this tree-integrity check, and no external mathematical review was performed.

## 6. Source branch protection statement

No changes were made to:
- `Alpha`
- `Publication/Mathmatics-Foundation/v0.1.0`
- `Publication/Cryptographic-Capabilities/v0.1.1`

All new audit and documentation work remains on `Publication/Novel-Theorem/v0.1.2`. No additional branch, pull request, tag, release or DOI was created.
