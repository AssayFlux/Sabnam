# Branch Provenance and Source Preservation

This file documents the source snapshots used to establish `Publication/Theorem/v0.1.2`.

| Source branch | Source commit | Treatment in this branch |
|---|---|---|
| `Alpha` | `26d10410c1a5a51f8ca1a58b8d2a1ba42921ed1f` | Exact base commit / first parent of the theorem branch |
| `Publication/Mathmatics-Foundation/v0.1.0` | `f723ed17b3bcf7cd723f46123cf642fbcc4b31e7` | Complete tracked-file snapshot archived under `provenance/Publication-Mathmatics-Foundation-v0.1.0/` |
| `Publication/Cryptographic-Capabilities/v0.1.1` | `482483f56dfe1ac756e8b1e6987c8b63e32e7830` | Complete tracked-file snapshot archived under `provenance/Publication-Cryptographic-Capabilities-v0.1.1/` |

## Integrity and interpretation

- The Alpha snapshot is inherited as the base tree of this branch; it is not rewritten.
- The two publication snapshots are imported as Git blob references under separate provenance directories. Existing blobs are reused by SHA; their contents are not rewritten.
- The crypto snapshot includes its own historical provenance directory. It is retained as-is to preserve the original record.
- If two source branches contain different versions of a same-named file, both versions remain separately addressable in their source snapshot directories.
- These archived snapshots are documentary evidence. They do not mean every historical claim is accepted as correct or upgraded to theorem status.
- The source branches are not modified by creating this branch. No pull request, merge, rebase, tag, or force update of an existing branch is part of this operation.

## Source tree inventory

- Alpha source tree: `151` entries; truncated = `false`.
- Mathematical publication source tree: `143` entries; truncated = `false`.
- Cryptographic publication source tree: `271` entries; truncated = `false`.

The complete tracked-file archives are retained in this branch so later theorem work can cite exact historical documents without depending on mutable branch names.
