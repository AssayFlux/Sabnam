# Frozen-branch CI evidence audit — 2026-12-08

**Purpose:** record existing GitHub Actions evidence without misrepresenting it as a run on the current theorem branch.

## 1. Verified historical runs

| Frozen branch | Exact tested commit | Actions run | Python test matrix | Tests | Worked examples | Additional steps |
|---|---|---:|---|---|---|---|
| `Alpha` | `26d10410c1a5a51f8ca1a58b8d2a1ba42921ed1f` | `47795706013` | 3.10, 3.11, 3.12, 3.13 | Success on all four | Success on all four | Numerical benchmarks, rational-quaternion experiment, finite endpoint collision census and figure generation ran on 3.12 only |
| `Publication/Mathmatics-Foundation/v0.1.0` | `f723ed17b3bcf7cd723f46123cf642fbcc4b31e7` | `47653133962` | 3.10, 3.11, 3.12, 3.13 | Success on all four | Success on all four | No extra benchmark/cryptographic steps in this run |
| `Publication/Cryptographic-Capabilities/v0.1.1` | `482483f56dfe1ac756e8b1e6987c8b63e32e7830` | `47812388073` | 3.10, 3.11, 3.12, 3.13 | Success on all four | Success on all four | Numerical benchmarks, rational-quaternion experiment and finite endpoint collision census ran on 3.12 only |

The Actions run records show all jobs completed successfully. The three exact commit SHAs above are the frozen branch tips used in the provenance snapshots.

## 2. What this does and does not establish

- These runs establish that the archived test suites and worked examples passed on the listed frozen commits and Python versions.
- They do not execute the theorem-branch proof documents, formula ledger, newly added derivations or any changes made after those frozen commits.
- The theorem branch itself has no recorded Actions run at the time of this audit.
- The Alpha suite passed despite the factor-of-two error in its quaternion orientation field. Its test checks unit norm but not equivalence to the claimed Euler rotation. This is direct evidence that test success is not a substitute for formula verification.
- The Cryptographic-Capabilities suite tests the rational rotation matrix for orthogonality, determinant (+1) and equality to the explicit Euler matrix; this is the correct orientation representation among the two audited endpoint versions.
- The additional numerical and endpoint experiments ran only on Python 3.12, not on all four interpreters.

## 3. Step-1 regression gate still required

Before Step 1 can be accepted:
1. Resolve the Alpha-root 168-byte quaternion source defect (correct or retire it in the theorem branch, without changing frozen branches).
2. Decide which endpoint schema is canonical and run its full tests on the theorem branch.
3. Add a regression test comparing every encoded orientation against the explicit (R_z(c)R_y(b)R_x(a)) matrix; unit norm alone is insufficient.
4. Run the complete test suite and worked examples on the theorem branch after all formula/source corrections.
5. Run numerical, collision and attack experiments on the canonical schema, and archive the outputs with exact commit SHA.

**Status:** historical frozen-branch CI is green; theorem-branch Step-1 regression gate is not yet passed.
