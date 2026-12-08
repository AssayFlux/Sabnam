# Source Branch Reconciliation Record

**Target:** `Publication/Cryptographic-Capabilities/v0.1.1`  
**Alpha source commit:** `9e2561458527710488b8fbc1913f43a93c7a6a08`  
**Publication source commit:** `f723ed17b3bcf7cd723f46123cf642fbcc4b31e7`

## Method

This is a file-level union, not a Git merge. The target starts from the exact Alpha commit. The Publication tree was compared by path and Git blob SHA.

- Alpha files remain the working baseline.
- Publication files identical by path and blob SHA are deduplicated.
- Publication-only files are added at their original repository paths.
- For same-path files with different content, the Alpha version remains at the working path and the exact Publication blob is retained under `provenance/source-publication-v0.1.0/<original-path>`.
- The Alpha root README is preserved verbatim under `provenance/source-alpha/README.md`; the target README receives only a branch-specific navigation/provenance header.
- No source file is silently discarded.

## Reconciliation totals

| Category | Count |
|---|---:|
| Alpha tracked files | 133 |
| Publication tracked files | 127 |
| Same path and identical blob | 87 |
| Publication-only paths added at original paths | 8 |
| Same path but different blob; Publication version archived | 32 |
| Alpha-only paths retained from base | 14 |

Counts refer to tracked file blobs, not directories. Exact path-by-path blob SHA inventory is in `provenance/SOURCE_SNAPSHOT_MANIFEST.json`.

## Conflict policy

No automatic semantic merge was attempted. Differing versions of README, roadmap, workflows, paper manuscripts, release metadata, research assessments, traceability, test reports and security documents are preserved exactly. Alpha remains the active working copy because it contains the later cryptography-specific experiments; Publication versions remain available for comparison in the provenance archive.

This selection is a repository organisation choice, not a claim that every Alpha document is more correct. Review differences before adopting Publication wording or metadata into active working files.

## Integrity boundaries

- The source publication ref retains its actual spelling `Mathmatics`.
- The target branch uses the Git-valid name `Publication/Cryptographic-Capabilities/v0.1.1`.
- This consolidation does not import the Publication commit history as ancestry; exact source commits and file blobs are recorded.
- No PR, merge, or additional branch is created.
- Copying files does not upgrade any cryptographic or post-quantum claim.
