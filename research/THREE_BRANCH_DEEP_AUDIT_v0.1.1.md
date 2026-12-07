# Three-Branch Deep Audit — Cryptographic Capabilities v0.1.1

**Audit date:** 2026-12-07  
**Repository:** `AssayFlux/Sabnam`  
**Target:** `Publication/Cryptographic-Capabilities/v0.1.1`

## Scope and immutable source snapshots

| Branch | Audited head | Tracked files |
|---|---|---:|
| `Alpha` | `9e2561458527710488b8fbc1913f43a93c7a6a08` | 133 |
| `Publication/Mathmatics-Foundation/v0.1.0` | `f723ed17b3bcf7cd723f46123cf642fbcc4b31e7` | 127 |
| `Publication/Cryptographic-Capabilities/v0.1.1` (initial consolidation) | `860ce7b71b25a96dbc9d6cf0b87861d8b5ae3e6d` | 178 |

Both source refs were re-read during this audit and remained at the exact SHAs above. The target was built as a single-parent child of Alpha; it is not a merge commit. No PR was created.

## File-integrity reconciliation

The source trees were enumerated recursively (neither source tree was truncated) and compared by path, blob SHA, and Git file mode.

- 87 Publication paths had identical blobs to Alpha. Those source versions are deduplicated; the shared original `pyproject.toml` blob is preserved at `provenance/source-alpha/pyproject.toml` because the active target copy was branch-specifically updated.
- 8 Publication-only files were added at their original paths.
- 32 same-path/different-blob Publication versions were preserved byte-for-byte under `provenance/source-publication-v0.1.0/`.
- 14 Alpha-only paths remain in the working tree.
- Alpha's original README, package metadata and CI workflow are preserved at `provenance/source-alpha/` with their exact original blobs.
- Every one of the 133 Alpha source blobs and 127 Publication source blobs is preserved at its expected active or provenance path. The identical Alpha/Publication `pyproject.toml` source blob is preserved once in the Alpha provenance archive. The original Alpha README, `pyproject.toml` and `.github/workflows/tests.yml` are archived verbatim because the active target versions were deliberately corrected.
- No source-file blob or Git file mode mismatch was found in this comparison.
- The initial consolidation tree contained 178 tracked files. After the audit report and exact Alpha-source archives for the README, package metadata and CI workflow were added, the audited target tree contains 181 tracked files and is not truncated.

## Defects found and corrected during this audit

The exact original Alpha blobs for the three deliberately modified root files are retained under `provenance/source-alpha/`; the source snapshot manifest lists their SHA values and archive paths.

1. **CI branch filter omitted the target branch.** The active `.github/workflows/tests.yml` only triggered pushes for Alpha and Publication v0.1.0. It now includes `Publication/Cryptographic-Capabilities/v0.1.1`, so a push to this branch can run the test matrix.
2. **Package metadata linked to the wrong branch.** `pyproject.toml` Documentation and Changelog URLs pointed to the Publication branch. They now point to this cryptographic-research branch. The package version remains 0.1.0; the v0.1.1 suffix is a branch identifier, not a release.
3. **The inherited README contained stale branch statements.** It described only the two source branches as maintained, implied the Vancouver manuscript remained only in Publication, and described the finite endpoint research incompletely. Those statements are corrected; the original Alpha README remains preserved verbatim in provenance.

## Important scientific and cryptographic limitations retained

- The SU(2) conjugation map is efficiently invertible when its propagator is known.
- Nonzero rolling-connection curvature demonstrates local path-dependent translational holonomy, not computational hardness.
- The finite endpoint is a bounded approximate map with fixed-point quantization, not exact-real mechanics.
- The six-control mixed-axis census reports many-to-one collisions at short lengths; these negative results remain visible.
- No cryptographic primitive, key/ciphertext/signature/KEM design, security reduction, defensible hardness assumption, concrete security parameter set, or post-quantum security proof is established.
- Historical Alpha CI results are SHA-specific and do not certify this target branch.

## Validation still pending

This audit commit updates the workflow trigger. GitHub Actions must run against the resulting exact target head. Until its result is inspected, tests, examples, benchmarks, package build and distribution validation are **not certified for the consolidated branch**.

## Audit conclusion

The initial file-level consolidation did not omit or overwrite any source blob, and the checked Git file modes were preserved. The branch did contain stale branch metadata and a CI trigger omission; these were corrected on the target branch only. The target remains an organised research snapshot, not a validated cryptosystem or release.
