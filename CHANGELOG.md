# Changelog

## 2026-12-07 — v0.1.1 cryptography research manuscript preparation
- Added a Vancouver-style research preprint documenting the mathematical foundation, bounded equivalent-preimage attacks, corrected finite endpoint encoding and the pairwise hybrid homotopy theorem with its exact piecewise-C1 scope.
- Added standalone Vancouver references, BibTeX data, Zenodo metadata draft and publication-readiness checklist.
- Replaced the stale Alpha/v0.1.0 paper-workspace navigation with the current cryptography-branch manuscript entry point; retained the separate v0.1.0 mathematics-foundations manuscript.
- Updated the root README and Stage 3 gate language to distinguish authorized manuscript preparation from a Zenodo deposit, which still requires final author approval.
- No source-code or original mechanics formula changed; no tag, DOI, Zenodo deposit, PR, merge or new branch was created.


## 2026-12-07 — Foundation preservation and documentation consolidation
- Added a controlling foundation-status and document-governance record.
- Reorganized the root README into a text-first overview and canonical reading order.
- Reconciled the security gate, master plan, remaining plan, branch guide and documentation map with the corrected pairwise hybrid homotopy theorem.
- Explicitly scoped the theorem to winding-1 versus winding-3 strict point-mode loops under the prescribed-control, piecewise-C1 isolated-transversal-switch convention.
- Recorded that positive-duration segment-interval homotopies and globally C1/force-driven extensions remain open.
- Corrected the withdrawn arbitrary-tie segment-flow construction so it cannot be mistaken for part of the proof.
- Removed decorative animations and duplicate raster renderings; retained authored vector diagrams and publication/source assets.
- Preserved historical reports and immutable provenance.

## 2026-12-07 — Restricted point-mode integer winding audit
- Proved the strict \(C_1\) point-mode orientation domain is an open disk base with \(SO(2)\) fibre and fundamental group \(\mathbb Z\).
- Constructed strict point-mode no-slip loops with 1 and 3 turns that share complete pose endpoints and SU(2) endpoint \(-I\), while differing in integer winding under homotopies confined to that mode.
- Added regression coverage for spinor parity, identity orientation endpoint and zero net point no-slip translation for the one- and three-turn examples.
- Explicitly left the full hybrid tie-crossing constrained-homotopy question open; no cryptographic candidate or hardness claim is promoted.


## 2026-12-07 — Continuous SU(2) lifting across hybrid switches
- Applied the standard covering-space path-lifting theorem to continuous point/segment hybrid orientation paths; the lift is unique after fixing its initial sheet and has no switch reset.
- Verified chronological left-composition for spatial angular-velocity increments and documented the adjoint quotient SU(2)/{±I} ≅ SO(3).
- Established that complete pose endpoints plus the spinor sheet classify the two unrestricted contact-pose path-homotopy classes; finer no-slip-constrained homotopy remains open.
- Added regressions for a noncommuting excursion / 2π loop / reverse excursion and time-partition invariance.
- Added the continuous-lift research audit and synchronized README, documentation map and security gate status; cryptographic gates remain unchanged.


## 2026-12-07 — Hybrid spinor path-class endpoint collision
- Derived a closed point-contact 2pi spin loop that returns to the same SE(3) pose with fundamental SU(2) lift -I.
- Combined the point loop with the local grazing-switch construction to exhibit two hybrid paths with the same complete pose endpoint and opposite spinor signs.
- Verified that the existing direct SU(2) lift API retains the sign when the lift is kept, while adjoint matrix-conjugation erases it; the Z2 class is not a cryptographic hardness basis.
- Classified the fixed-plane contact-pose set as SO(3) x R2 with fundamental group Z2; both loop classes have admissible hybrid no-slip representatives.
- Added point-loop and direct-lift regressions and synchronized README, Stage 1 follow-up, security status, three-stage plan and documentation map.

## 2026-12-07 — Exact hybrid point/segment switching geometry
- Derived the tie-set identity grad(Delta) = -d and the exact directional derivative Delta_dot = w dot (q cross d).
- Established the necessary first-order condition for C1 point/segment transitions; transversal point-side limits cannot match segment mode without a velocity corner.
- Derived the local second-order grazing-switch mechanism: a transverse derivative of angular control selects either side while preserving the common segment-compatible twist at the transition.
- Added regression tests across all four tie arcs, including a second-order Taylor check that opposite transverse control derivatives produce opposite grazing-switch sides; documented the result in the README, Stage 2 path model, switching audit and documentation map.
- Reconciled older hybrid reports that still described the translation integral as numerically open; the exact elementary translation result is now the canonical status.
- No cryptographic candidate or security claim is promoted; global multi-switch endpoint classification remains open.

## 2026-12-07 — Corrected endpoint revalidation completed
- Exact-head CI run 47782488640 passed all 271 tests on Python 3.10–3.13; worked examples, all finite endpoint attacks, figure generation, wheel/sdist builds and distribution validation passed.
- Corrected six-control census: 6, 22, 46 and 70 distinct endpoints at lengths 1–4, with maximum multiplicities 1, 2, 12 and 56.
- Gauge-signature reconstruction verified 88/88 targets (all 70 distinct length-four targets plus 18 deterministic samples at lengths five through eight).
- Generic state-aware DP verified preimages for 12 controls/length five (248,832 words; 2,988 final states) and 18 controls/length four (104,976 words; 4,914 final states).
- Stage 1 is closed as an internal NO-GO for cryptographic candidate promotion. The corrected orientation is a positive mathematical/implementation result; the finite candidate still has no defensible hardness basis. Stage 3 remains on hold pending the next research/publication decision.


## 2026-12-07 — Finite endpoint orientation correction and Stage 1 reopening
- Deep audit found that the prior endpoint encoded Euler angle theta as quaternion (cos(theta), sin(theta)), which represents SO(3) rotation 2*theta under the standard convention.
- Replaced the incorrect quaternion endpoint field with the exact rational 3x3 rotation matrix for Rz(c) Ry(b) Rx(a), preserving the original Euler angles and rolling equations.
- Expanded the finite endpoint from 7 to 12 signed 192-bit integers (168 to 288 bytes) and updated the decoder and reconstruction code.
- Added exact matrix orthogonality, determinant and closed-form rotation tests. The initial CI run caught a stale 168-byte decoder loop; that range was corrected. Full exact-head CI and attack reruns remain pending.
- Reopened Stage 1 and marked prior finite endpoint attack counts as historical until revalidated against the corrected mechanics-consistent endpoint.


## 2026-12-07 — Stage 1 mathematical opportunity audit
- Added a candidate-by-candidate audit of the unchanged SABNAM mathematics: SU(2) conjugation, contact-axis winding, local rolling holonomy, possible SU(2) connection selection, state-space extensions and hybrid contact mechanics.
- Recorded an internal NO-GO: no naturally derived scalable cryptographic candidate is currently justified; external specialist review remains open.
- Kept Stage 2 blocked and directed Stage 3 toward a reproducible negative-cryptanalysis / mathematical research publication.
- Clarified the former Stage 6 reference in the historical Stage 5 report; preserved all original attack evidence and the original formula.
- Updated the README, three-stage plan, master plan, security status, assumptions/claims, documentation map, capabilities index and branch guide.

## 2026-12-07 — Cryptographic roadmap consolidation
- Replaced the former seven-stage forward roadmap with one canonical three-stage remaining plan: mathematical opportunity and independent review; cryptographic feasibility and Go/No-Go; final validation and publication.
- Synchronized the cryptography README, master plan, security-gate status, assumptions/security-claims specification, documentation map, capabilities index and branch guide.
- Retained unique mathematical derivations, attack reports, tests, figures and source provenance. Historical former-stage reports remain evidence records, not active future milestones.
- Preserved the current NO-GO decision for a cryptographic primitive and all explicit limitations on post-quantum claims.

All notable SABNAM software and research-documentation changes are recorded here. Version labels identify repository snapshots; they do not imply peer review, mathematical novelty, physical validation, or cryptographic security.

## Unreleased — Alpha rolling-path research
- Added a bounded finite endpoint map with 16-bit rational half-angle inputs, a 64-control word limit, a 12-term exact-rational arctangent polynomial, a 128-bit fixed-point output grid and nearest/ties-to-even rounding.
- Added a rigorous alternating-series remainder guard and finite integer-tuple equality/preimage tests. This closes the symbolic-equality specification gap for the bounded approximate map; quantization-collision analysis and cryptographic hardness remain open.
- Added a reproducible one-coordinate equivalent-path attack: four length-two words collapse to two endpoint tuples. This rejects the single-axis restriction as a hard-problem candidate.
- Defined canonical endpoint bytes as exactly 168 bytes (seven signed 192-bit big-endian integers), added strict decoding, round-trip and overflow rejection tests, and verified 233 tests across Python 3.10–3.13.
- Added a deterministic mixed-axis collision-census benchmark for a six-control alphabet and word lengths 1–3, wired into the Python 3.12 CI job.
- Added an exact normal-form rewrite that removes redundant intermediate waypoints on consecutive same-axis edges, with a symbolic endpoint-equivalence regression test. The mixed-axis census now reports 6, 30 and 126 adjacent-axis-reduced words at lengths 1, 2 and 3; residual endpoint counts are 6, 22 and 46. The 234-test Python 3.10–3.13 matrix passed. The measured distinct endpoint counts were 6, 22 and 46 for 6, 36 and 216 words respectively; no additional fixed-point merges over formal symbolic keys were observed.


- Derived exact coordinate-edge integrals for the local point-contact translational one-form and added a finite symbolic path endpoint model.
- Added rational half-angle controls, exact rational orientation quaternions, symbolic arctangent displacement terms, deterministic endpoint serialization and bounded formal-preimage enumeration.
- Added independent midpoint-quadrature, closed-rectangle, reverse-edge, quaternion-norm and endpoint-reconstruction tests; the code snapshot passed the Python 3.10–3.13 CI matrix.
- Recorded the incomplete semantic equality of distinct arctangent expressions as an explicit limitation. No cryptographic primitive, hardness claim or post-quantum security result is established.

## 0.1.0 — Mathematics Foundation (publication candidate)

- Consolidated oloid convex-hull support geometry, exposed-face classification, point/segment no-slip kinematics, and distinct reduced mass models.
- Documented supplied-wrench Newton–Euler evaluation, the finite-site regularized compliant-contact ODE, and finite-contact frictionless impact LCP with explicit model boundaries.
- Documented Pauli-basis matrix algebra, standard SU(2)/SO(3) conjugation transport, and restricted contact-axis winding diagnostics.
- Added the expanded Vancouver-style mathematical/computational preprint, numbered reference list, BibTeX bibliography, figures and provenance.
- Normalized Python package/runtime metadata, proprietary rights declaration, Citation File Format metadata and Zenodo software/preprint metadata.
- Added reproducibility, evidence, upload and release checklists.

## Research and release boundaries

- No generally novel theorem has passed independent novelty review.
- Standard SU(2) conjugation is reversible when its propagator is known; no cryptographic primitive, hardness reduction or post-quantum security result is claimed.
- The compliant-contact theorem is scoped to the declared finite-site regularized vector field.
- The impact LCP is finite-contact, frictionless and instantaneous; it is not a general rigid Coulomb hybrid solver.
- Physical specimen testing, laboratory measurement, material characterization, traction calibration and experimental validation are explicitly outside scope.
- The manuscript is a preprint and has not been peer reviewed.
- Zenodo deposit, DOI minting and rights-preview inspection remain owner actions.
