# Three-branch source audit — 2026-12-08

**Destination:** `Publication/Novel-Theorem/v0.1.2`  
**Audit mode:** exact tree inventory, blob-level provenance verification, README/document review and claim reconciliation  
**Source refs:** frozen; no source branch was written

## 1. Frozen source inventory

| Branch | Frozen HEAD | Tracked files | Markdown/text documents | Python files |
|---|---|---:|---:|---:|
| `Alpha` | `26d10410c1a5a51f8ca1a58b8d2a1ba42921ed1f` | 135 | 69 | 50 |
| `Publication/Mathmatics-Foundation/v0.1.0` | `f723ed17b3bcf7cd723f46123cf642fbcc4b31e7` | 127 | 67 | 42 |
| `Publication/Cryptographic-Capabilities/v0.1.1` | `482483f56dfe1ac756e8b1e6987c8b63e32e7830` | 240 | 141 | 65 |

The initial rebuild audit recorded 516 tracked files, then 518 after the first documentation-control update. The current tree has 541 tracked files: 174 active files outside provenance and 367 frozen provenance files. It contains 97 active Markdown documents outside provenance, 206 provenance Markdown snapshots and 164 Python files across the tree.

## 2. Snapshot integrity

The publication snapshots are archived under:
- `provenance/Publication-Mathmatics-Foundation-v0.1.0/`
- `provenance/Publication-Cryptographic-Capabilities-v0.1.1/`

Every tracked file in each frozen publication branch was compared with the corresponding archived path and blob SHA:

| Source snapshot | Files checked | Exact blob matches | Missing/mismatched |
|---|---:|---:|---:|
| Mathematics Foundation v0.1.0 | 127 | 127 | 0 |
| Cryptographic Capabilities v0.1.1 | 240 | 240 | 0 |

All 135 Alpha source paths remain present in the theorem tree; 134 have identical blobs and the root README has been replaced by the fresh theorem-branch overview. Alpha itself was not modified.

## 3. Source-branch findings

### Alpha

- 135 tracked files, including 69 Markdown/text documents and 50 Python files.
- It remains the original development snapshot and is not the theorem programme's write destination.
- Its README and roadmap describe Alpha as the active development branch. That is historical source guidance, not current theorem-branch governance.
- Its mathematical content remains source material; every formula still requires the occurrence-level audit.

### Mathematics Foundation v0.1.0

- 127 tracked files, including 67 Markdown/text documents and 42 Python files.
- It is a frozen publication-oriented snapshot, not the current theorem workspace.
- Its README and paper documents contain version-specific DOI, publication and release metadata. These statements must not be presented as the status of v0.1.2.
- The source itself distinguishes standard mathematics from model-specific derivations and records limitations of mechanics/contact models. Those boundaries are retained.

### Cryptographic Capabilities v0.1.1

- 240 tracked files, including 141 Markdown/text documents and 65 Python files.
- It contains the most developed hybrid point/segment research: restricted pairwise homotopy, local switching audit, segment-stratum orbit, translation holonomy, spinor lift and finite endpoint attack work.
- Its cryptographic assessment does not establish a primitive, hardness assumption, security reduction or post-quantum security.
- Several records are chronological and later claims supersede earlier status statements. Preserve that chronology.

## 4. Claim reconciliation

1. **Restricted homotopy:** the winding-1/winding-3 result is a specific pairwise homotopy under prescribed-control, piecewise-\(C^1\) paths permitting isolated transversal point-branch switches and velocity corners. It is not a classification and contains no positive-duration segment-flow interval.
2. **Segment stratum:** later v0.1.1 documents derive a constrained tangent flow on the tie curve. Segment continuation is constrained, not arbitrary.
3. **Segment holonomy chronology:** the early orbit note leaves full-pose holonomy open; later translation-holonomy work supplies an exact one-cycle translation calculation. That later result supersedes the earlier status but still requires independent re-derivation here.
4. **Reduced Lagrangian correction:** the earlier unnormalized support-plane potential is withdrawn. Use the normalized support-plane normal and corrected potential only.
5. **Mass-model separation:** thin-lamina assembly and homogeneous solid convex hull have different mass distributions and inertia tensors. The cited homogeneous-solid inertia is not claimed as original.
6. **Finite endpoint encoding:** early 168-byte reports are historical; later correction records specify a 12-field, 288-byte representation. Attack results must be rerun before quantitative reuse.
7. **Translational one-form:** nonzero curvature is a local point-contact chart result, not a global connection or hardness result.
8. **Documentation governance:** inherited Alpha and v0.1.0 branch/release instructions were replaced in the active theorem documentation.

## 5. Audit depth

This is a structural and targeted content audit, not a claim that every formula in all source documents, Python expressions, tests, SVG labels, numeric constants or bibliography entries has been semantically checked. Line, Python-AST and delimited-Markdown extraction now cover the frozen inventory in CI, but semantic deduplication and independent proof review remain open. CI run `48044089353` passed the Python 3.10–3.13 matrix and the Python 3.12 extraction/unified-index steps; no external specialist review is claimed.

## 6. Preservation and governance

No changes were made to `Alpha`, `Publication/Mathmatics-Foundation/v0.1.0`, or `Publication/Cryptographic-Capabilities/v0.1.1`. All new work remains on `Publication/Novel-Theorem/v0.1.2`. No branch, PR, tag, release or DOI was created.
