# Branch provenance and source preservation

## Frozen source heads

The theorem programme audits these exact source commits:

| Source branch | Frozen commit | Tracked files at frozen head |
|---|---|---:|
| `Alpha` | `26d10410c1a5a51f8ca1a58b8d2a1ba42921ed1f` | 135 |
| `Publication/Mathmatics-Foundation/v0.1.0` | `f723ed17b3bcf7cd723f46123cf642fbcc4b31e7` | 127 |
| `Publication/Cryptographic-Capabilities/v0.1.1` | `482483f56dfe1ac756e8b1e6987c8b63e32e7830` | 240 |

The active destination is `Publication/Novel-Theorem/v0.1.2`. Its head must be read from the live Git ref before every write.

## Preservation policy

- Alpha is the first-parent historical base.
- The Mathematics Foundation and Cryptographic Capabilities snapshots are preserved under their respective `provenance/` directories.
- Provenance copies are archival evidence. They are not the active source of instructions and are not to be rewritten during documentation refresh.
- Different blobs at the same path are retained as distinct versions.
- A source claim may be corrected or rejected in an active audit without changing the historical source text.
- All new documentation, corrections, proof attempts and theorem work belong only on the active theorem branch.

## Interpretation

A frozen snapshot establishes what a branch contained at a particular commit; it does not establish that every claim in it is correct. The formula ledger and audit reports must cite the frozen source commit and blob SHA, not merely the current path.

## Governance

No additional branches, pull requests, tags, releases or DOI updates are part of this programme unless explicitly authorized separately.
