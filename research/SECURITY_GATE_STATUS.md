# SABNAM Cryptographic Security Gate Status

**Branch:** `Publication/Cryptographic-Capabilities/v0.1.1`  
**Assessment date:** 2026-12-07  
**Overall decision:** **NO-GO for a cryptographic primitive or post-quantum claim**  
**Scope:** current local rolling-connection model, SU(2) transport and finite rolling-path endpoint constructions

## Latest exact-head software validation

The audited README baseline is commit `4b265811c5a1d02708a34d921055e1a0c4b49446`. GitHub Actions run [47763721449](https://github.com/AssayFlux/Sabnam/actions/runs/47763721449) completed successfully on that exact commit across Python 3.10, 3.11, 3.12 and 3.13. The standard test and worked-example steps passed in all four jobs. Research campaigns, figure generation and distribution checks are conditional and were skipped in the non-designated matrix jobs; the earlier designated research run [47756959880](https://github.com/AssayFlux/Sabnam/actions/runs/47756959880) is the recorded evidence for those conditional campaigns. CI validates software workflows only; it does not establish mathematical correctness or cryptographic security.

This is implementation and reproducibility evidence only. It does not pass G1–G6 and does not change the NO-GO decision.

## Controlling assumptions and verification records

- [Mathematical assumptions and security claims](CRYPTOGRAPHIC_ASSUMPTIONS_AND_SECURITY_CLAIMS.md) is the current statement of mathematical scope, threat-model requirements and allowed/prohibited claims.
- [Rolling-connection equation audit](ROLLING_CONNECTION_EQUATION_AUDIT_2026-12-07.md) records the equations to be checked. Its independent symbolic rerun is still pending; do not treat the checklist as a completed proof.

## Gate ledger

| Gate | Requirement | Evidence so far | Status |
|---|---|---|---|
| G1 — Mechanics | Reproduce the oloid contact geometry and admissible rolling law across relevant contact modes | Local smooth point-contact chart and one-form derived; segment-contact transitions and global hybrid rolling remain outside the model | Partial; not passed |
| G2 — Geometric/internal coupling | Derive a non-arbitrary, frame-consistent coupling to the internal matrix state | SU(2) conjugation remains reversible; no new physically justified internal coupling is established | Not passed |
| G3 — Mathematics | Prove well-posedness, invariants, reversibility and global assumptions | Local curvature and exact gauge decomposition verified; global contact-mode and dynamics proofs remain open | Partial; not passed |
| G4 — Finite computational model | Specify exact finite domains, encoding, parameters, algorithms and failure behavior | Bounded 168-byte approximate endpoint and exact integer equality are implemented; no parameterized cryptosystem interface or security parameter exists | Partial; specification only |
| G5 — Hardness | Establish a defensible hard problem and resist classical/quantum reconstruction | Fixed six-control family has a gauge-based same-length preimage algorithm; generic fixed-alphabet exact-formal DP has a polynomial state bound; wider fixed alphabets also admit measured reconstruction | Failed for current fixed-alphabet candidates; no hardness basis for a different family |
| G6 — Cryptographic security | Define and justify a primitive-specific security notion; obtain independent cryptanalysis | No encryption/KEM/signature scheme, reduction, IND-CCA argument, implementation review or independent audit | Not started |

## Measured attack evidence

- Six controls ((axis,pm1/5000)): all 70 distinct length-four endpoints were reconstructed with same-length witnesses; deterministic samples at lengths five through eight also all succeeded (88/88 total).
- Generic state-aware DP: one target was reconstructed and exactly verified for a 12-control length-five alphabet (248,832 possible words; 2,988 final DP states) and an 18-control length-four alphabet (104,976 possible words; 4,914 final DP states).
- The gauge identity reduces the path-dependent translation to weighted net a-angle changes grouped by c-level.
- For every fixed finite rational alphabet, the exact-formal DP state space is polynomially bounded in path length; the degree grows with the number of independent formal parameters.

These are attacks against the currently specified finite path constructions. They do not prove that every possible future mechanics-derived construction is insecure.

## What must change before a security gate can pass

1. **Do not patch the current fixed-alphabet map and relabel it secure.** Its path history factors through a low-dimensional exact signature.
2. Define a new parameterized family in which the public parameters, alphabet, output size, path length and security parameter grow under an explicit rule. A fixed 168-byte output and maximum length 64 are not a cryptographic asymptotic family.
3. State the exact key/public-parameter generation, input distribution, equivalent-preimage relation, and adversary interface.
4. Re-run gauge, DP, algebraic, lattice, optimization, classical and quantum attacks against that new family.
5. Only if it survives, define a primitive-specific security notion and obtain independent cryptographic review.

A growing alphabet is not itself a hardness assumption. It merely avoids the fixed-dimension argument; it does not establish one-wayness.

## Publication decision

The current branch is suitable for publishing a reproducible **mathematical and cryptanalytic research report**, including negative results and limitations. It is **not** ready to be published as a new cryptographic primitive, encryption method, key exchange or post-quantum system. A Zenodo deposit must describe the current work accurately and must not claim security that has not been established.

## Next research direction

Investigate whether a mathematically justified, parameterized family with growing rational parameter dimension can be defined without arbitrary choices. If no defensible candidate problem emerges, preserve the negative result and stop the cryptographic-primitive claim rather than force a gate pass.
