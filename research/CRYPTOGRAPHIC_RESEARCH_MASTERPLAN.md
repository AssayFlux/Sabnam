# SABNAM Cryptographic Research Master Plan

**Controlled branch:** `Publication/Cryptographic-Capabilities/v0.1.1`  
**Repository:** `AssayFlux/Sabnam`  
**Revision:** 2026-12-07  
**Current cryptographic decision:** **NO-GO** for a primitive or post-quantum claim.  
**Stage 1:** complete — internal NO-GO after corrected endpoint revalidation.  
**Stage 2:** blocked; no justified candidate.  
**Stage 3:** on hold pending user-directed research/publication decision.

## Single active plan

There are exactly **three remaining stages**, governed by [THREE_STAGE_REMAINING_PLAN.md](THREE_STAGE_REMAINING_PLAN.md):

1. **Stage 1 — Mathematical Opportunity and Independent Review.** Complete as an internal NO-GO after correcting the finite endpoint orientation and rerunning tests/attacks. External specialist review remains open.
2. **Stage 2 — Cryptographic Feasibility, Adversarial Testing and Go/No-Go.** Blocked because Stage 1 produced no candidate. Reopen only if a separate justified mathematical development supplies a precise scalable problem and defensible security assumptions.
3. **Stage 3 — Final Research Validation and Publication.** On hold pending the user's decision to continue exploring a justified mechanics-derived candidate or prepare the bounded negative publication. A primitive release is not authorized.

The endpoint correction is a positive mathematical/implementation result; the corrected attack campaign still finds no hard finite candidate. Any later positive attempt must preserve this evidence and earn its own independent security claims.

## Stage 1 decision

The [Stage 1 mathematical opportunity audit](STAGE_1_MATHEMATICAL_OPPORTUNITY_AUDIT.md) examines six candidate directions:

- Standard SU(2) conjugation: reversible when its propagator is known; closed orientation loops return the conjugated matrix to its initial state.
- Contact-axis winding: standard degree of a circle map; the published one-cycle branch has zero winding; other physical branch reachability remains open.
- Local rolling holonomy: nonzero curvature and path dependence are mathematically supported, but gauge reduction exposes a compact signature and the corrected finite endpoint still admits demonstrated equivalent-preimage reconstruction on the tested families.
- A new SU(2) connection: not uniquely selected by oloid geometry/contact constraints alone; an additional constitutive or variational selection principle is required.
- Larger state spaces/matrix algebras: established mathematical extensions, with no derived hardness scaling law.
- Full hybrid contact mechanics: a closed segment-stratum orbit, elliptic period, SU(2) geometric phase and translational holonomy scaling are now derived for one constrained stratum; the translation vector has an exact elementary closed form and local point/segment switching geometry is now derived; global multi-switch classification remains open. The result is not a cryptographic search relation.

**Internal result:** NO-GO for candidate promotion after corrected endpoint revalidation. No candidate is promoted to Stage 2. This is a bounded finding about the examined baseline, not a universal impossibility theorem. External specialist review of the derivations, topology/reachability and cryptanalysis remains outstanding.

## Hybrid spinor path-class result

A closed point-contact 2pi spin loop gives identity pose in SE(3) but the nontrivial fundamental SU(2) lift. A grazing point-mode excursion from the segment tie set lets this loop be inserted into a hybrid path without changing its pose endpoint. Hence distinct hybrid paths can share the complete SE(3) endpoint but differ by the Z2 spinor sheet. The existing direct SU(2) lift API retains the sign if preserved as output, while adjoint matrix conjugation removes it; the bit is easy to generate; it is not a cryptographic candidate. Full construction: [HYBRID_SPINOR_PATH_CLASS_AUDIT.md](HYBRID_SPINOR_PATH_CLASS_AUDIT.md).

## New hybrid segment-stratum result

The exact segment-contact tie curve supports a periodic no-slip orbit. Its normalized period is \(2\sqrt2 K(-1/8)\). The one-cycle horizontal translation is phase-invariant along the same horizontal lift, covariant under world yaw, linear in oloid radius, and changes sign under reversed traversal. The displacement is part of the full SE(3) endpoint; it is not an independent path-history coordinate. The vector integral is now evaluated exactly, with magnitude \(8\pi\sqrt3/9\) and direction fixed by the initial horizontal frame. See [the translational holonomy audit](HYBRID_SEGMENT_TRANSLATION_HOLONOMY_AUDIT.md).

This positive mechanics result does not change the finite point-contact candidate's Stage 1 NO-GO and does not unblock Stage 2.

## Completed mathematical and cryptanalytic foundation

| Historical investigation | Result | Primary evidence |
|---|---|---|
| Former Stage 1 — local mathematical verification | Scoped local point-contact derivation and independent regression oracle completed; external expert review remains open | [Independent rolling-connection verification](INDEPENDENT_ROLLING_CONNECTION_VERIFICATION_2026-12-07.md) |
| Former Stage 2 — global contact/path model | Passed for the prescribed-control kinematic path model only; not a force-driven Coulomb hybrid solver | [Global contact/path model](STAGE_2_GLOBAL_CONTACT_PATH_MODEL.md) |
| Former Stage 3 — information surviving gauge reduction | Scoped information factorization, equivalence and leakage characterized | [Information audit](STAGE_3_INFORMATION_SURVIVING_GAUGE_REDUCTION.md) |
| Former Stage 4 — parameterized finite problem | Negative feasibility assessment; no mechanics-justified asymptotic hard family established | [Parameterized feasibility](STAGE_4_PARAMETERIZED_PROBLEM_FEASIBILITY.md) |
| Former Stage 5 — adversarial cryptanalysis | Corrected endpoint attack results; 88/88 gauge-signature and both state-aware DP cases verified | [Adversarial cryptanalysis](STAGE_5_ADVERSARIAL_CRYPTANALYSIS.md) |

These former-stage labels remain in historical reports for provenance only. They are not additional remaining stages.

## Current security boundary

The branch documents oloid geometry, rigid-body contact kinematics, a local rolling connection, SU(2) conjugation, finite rolling-path encoding, gauge reduction and adversarial reconstruction.

The evidence does **not** establish a secure one-way function, hash, encryption scheme, KEM, signature, formal security reduction, defensible average-case hardness assumption or post-quantum security. The tested finite candidates admit equivalent-preimage reconstruction on the documented attack sets. Known-propagator SU(2) conjugation is reversible. The contact-axis winding descriptor is not a cryptographic secret or hardness assumption.

The negative result does not prove that every future construction derived from SABNAM is impossible. A future candidate must arise from a justified mathematical development and undergo a new independent attack campaign.

## Stage 3 publication direction

Stage 1 is complete internally. Keep publication preparation on hold pending the next research direction or publication decision. Preserve all corrected and historical evidence:
- freeze the exact source commit;
- preserve all Stage 1–5 evidence and the new Stage 1 opportunity audit;
- reproduce the tests and bounded attack campaigns;
- clearly distinguish demonstrated attacks from unimplemented attack families;
- obtain external review where feasible;
- audit manuscript, references, diagrams, metadata, rights and checksums;
- deposit to Zenodo only after exact-release readiness checks.

The manuscript must state that no cryptographic primitive or post-quantum capability has been established. Zenodo provides archival DOI assignment, not peer review.

## Research controls

- Preserve the original equations, domains, conventions and negative evidence.
- No replacement formula, arbitrary coupling, hidden key or unsupported parameter growth.
- Distinguish ideal mathematics, finite encoding, symbolic attack model and implementation behaviour.
- Do not infer hardness from nonlinearity, path dependence, state-space size, runtime or numerical instability.
- CI does not prove mathematical correctness, security, novelty or external review.
- Preserve unique reports, tests, figures and provenance; consolidate duplicate navigation only.
- All work remains on this branch. No PR, merge, new branch or edits to Alpha / Mathematics Foundation.

## Authoritative navigation

- [Three-stage remaining plan](THREE_STAGE_REMAINING_PLAN.md) — sole active forward roadmap.
- [Stage 1 mathematical opportunity audit](STAGE_1_MATHEMATICAL_OPPORTUNITY_AUDIT.md) — candidate-by-candidate negative finding.
- [Security gate status](SECURITY_GATE_STATUS.md) — current decision and gate ledger.
- [Mathematical assumptions and security claims](CRYPTOGRAPHIC_ASSUMPTIONS_AND_SECURITY_CLAIMS.md) — controlling claim boundaries.
- [Documentation map](CRYPTOGRAPHIC_DOCUMENTATION_MAP.md) — canonical reading order.
- [Stage 5 adversarial cryptanalysis](STAGE_5_ADVERSARIAL_CRYPTANALYSIS.md) — finite attack results.

**Final rule:** publish the negative result accurately. A later positive construction must earn its own claims with new mathematics, evidence and independent review.
