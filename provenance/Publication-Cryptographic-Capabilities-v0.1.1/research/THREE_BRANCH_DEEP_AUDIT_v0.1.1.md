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
- The original Alpha blobs for all five modified working files (README, package metadata, CI workflow, cryptography programme and security-gates document) are preserved at `provenance/source-alpha/` with exact original blob SHAs.
- Every one of the 133 Alpha source blobs and 127 Publication source blobs is preserved at its expected active or provenance path. The identical Alpha/Publication `pyproject.toml` source blob is preserved once in the Alpha provenance archive. The original versions of all five modified files are archived verbatim because the active target versions were deliberately corrected.
- No source-file blob or Git file mode mismatch was found in this comparison.
- The initial consolidation tree contained 178 tracked files. After the audit report and exact Alpha-source archives for the README, package metadata, CI workflow and two research-gate documents were added, the audited target tree contains 183 tracked files and is not truncated.

## Defects found and corrected during this audit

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

## Validation result

GitHub Actions run [47744238668](https://github.com/AssayFlux/Sabnam/actions/runs/47744238668) completed successfully on code commit `97ad45faa60eca247adf4d5d19a9292f22568a63`. The subsequent commit `448caf553459951847b801b3750552e4e2954692` changed only this audit record; the executable source, tests, workflow and package metadata were unchanged.

- Python 3.10, 3.11, 3.12 and 3.13 jobs: all passed.
- Python 3.12 test suite: 234 passed.
- All 14 worked examples: passed.
- Numerical benchmark campaign, rational-quaternion experiment and finite rolling-path collision census: passed.
- Manuscript SVG figure generation: passed.
- Source distribution and wheel build: passed.
- Twine distribution validation: both distributions passed.

This is software/implementation validation, not proof of the mathematical claims or cryptographic security. No CI run establishes a cryptographic primitive or post-quantum security.

## Audit conclusion

The file-level consolidation preserves every source blob from both source branches, and the checked Git file modes were preserved. The audit found stale branch metadata, stale cryptographic gate wording and a CI trigger omission; these were corrected on the target branch only, with original Alpha versions archived. The code-identical audited commit passed the full configured CI matrix. The target remains an organised research snapshot, not a validated cryptosystem or release.
