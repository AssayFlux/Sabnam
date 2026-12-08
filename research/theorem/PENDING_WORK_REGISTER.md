# SABNAM Theorem Programme — Pending Work Register

**Branch:** `Publication/Novel-Theorem/v0.1.2`  
**Updated:** 2026-12-08  
**Policy:** this is the sole active work branch; no new branches and no pull requests. The three source branches remain immutable.

## Current completed gates

- Repository/source snapshot inventory and provenance archive: completed.
- First-pass mathematical claim audit: completed, explicitly preliminary.
- Existing restricted winding-1/winding-3 theorem baseline captured: completed.
- Segment-stratum scalar-flow reduction synthesis: documented.
- F0 reference convention derivation: completed as a convention freeze; repository-wide occurrence audit remains open.
- Thin-lamina inertia, generalized-inertia derivative, corrected potential derivative and Euler–Lagrange identity: independently rechecked algebraically under the declared ideal model.

## Pending work, ordered by dependency

| Priority | Gate | Pending work | Exit condition |
|---|---|---|---|
| P0 | Source extraction | Extract every formula occurrence from Markdown, Python, tests, examples, SVG and data/config files in all three pinned snapshots; retain branch/commit/blob/path/line provenance | Complete occurrence index; deduplicated canonical IDs; no unclassified formula-bearing files |
| P1 | F0 | Search every source occurrence for spatial/body twist, quaternion order, Pauli basis, units, radius/time scaling and sign convention; resolve inconsistencies without changing source branches | Convention matrix and all exceptions recorded |
| P2 | F1 | Re-derive support minima, exposed-face classification, tie set, endpoint parameterization, segment direction and length; handle zero projected radii and all four sign arcs | Full proof with boundary/degenerate cases and source/code mapping |
| P3 | F2 | Re-derive pose kinematics, point/segment no-slip, affine segment interpolation and frame covariance | Exact proof plus independent coordinate check and adversarial tests |
| P4 | F3 | Re-derive discriminator gradient, tie-stratum regularity, tangency, transversal/grazing/C¹ transitions and local continuation conditions | Complete local transition theorem under one explicit regularity convention |
| P5 | F4 | Independently derive homogeneous-solid inertia, general diagonal-inertia reduced model, endpoint asymptotic, reaction wrench, self-stress and friction minimax; verify coordinate regularization | Both mass models separately audited; no conflation; all endpoint restrictions explicit |
| P6 | F5 | Audit finite-site compliant force/torque code against the ODE; verify energy inequality, local Lipschitz and global growth bound; test edge cases | Mathematical proof and independent code correspondence; rigid Coulomb claims explicitly excluded |
| P7 | F6 | Derive contact Jacobian/effective mass/restitution LCP; analyze redundant contacts, active-set cap and deterministic selection | Correct finite-solver scope and adversarial degeneracy results |
| P8 | F7 | Independently verify Pauli multiplication, SU(2) generator, propagator convention, unitarity, determinant, inverse and endpoint factorization | Formula/code mapping with left/right and sign conventions resolved |
| P9 | F8 | Prove contact-axis degree formula and exact domain of homotopy invariance; audit zero-winding branch and sampling limits | Continuous-map proof separated from numerical estimator |
| P10 | F9 | Independently derive rolling connection one-form, curvature and rectangular holonomy; reconcile gauge/chart conventions | Independent derivation agrees exactly or discrepancy is corrected in theorem branch |
| P11 | F10 | Independently derive all tie arcs, segment first integral, elliptic period, horizontal lift, spinor sign and exact translation integral; verify frame covariance and reversal | Exact derivation, independent high-precision check as secondary evidence, all sign conventions settled |
| P12 | F11a | Re-prove restricted winding-1/winding-3 pairwise homotopy construction step by step, including relative perturbation, dominated convergence and endpoint corrections | Complete independent proof with all admissibility and endpoint bounds |
| P13 | F11b | Define the full path space and topology; characterize point/segment concatenations, transition regularity, partial/reversed/repeated segment arcs and endpoint map | Precise mathematical object and admissible homotopy relation |
| P14 | F11c | Prove candidate invariants are homotopy invariant and complete, or construct counterexamples; search same-endpoint/same-lift path pairs | Classification theorem with both directions, narrower theorem, or explicit obstruction/counterexample |
| P15 | F12 | Reconcile finite encodings, quantization and attack findings; preserve existing cryptographic NO-GO | No unsupported security claim; exact computational scope retained |
| P16 | Literature/review | Check equation-level primary literature and obtain independent specialist review of the final proof | Novelty statement calibrated to evidence; independent review recorded |
| P17 | Publication package | Prepare theorem manuscript, reproducibility bundle, proof dependency references and final branch audit only after all preceding gates | Release candidate only after proof and review gates pass |

## Immediate next work

1. Complete F0 occurrence scan.
2. Complete F1 support geometry and F2 no-slip proof audit.
3. Resolve any discrepancies before extending F3 and the path-space theorem.
4. Do not draft a global classification theorem while F11b/F11c remain open.

## Status vocabulary

- **Complete:** deliverable exists and has been checked against its exit condition.
- **Conditionally verified:** proof holds under explicit stated assumptions, but independent review or source/code mapping remains.
- **In progress:** a partial result exists; exit condition not met.
- **Blocked:** depends on an earlier unresolved gate.
- **Rejected:** a claim or derivation has been shown false or unsupported.

A formula appearing in a paper, passing a test, or matching a numerical trajectory does not by itself close a proof gate.


## Progress update — 2026-12-08, after independent audit tranche

The following refinements supersede the coarse initial statuses in the table above; the exit conditions remain unchanged.

| Gate | Updated status | What is now done | What remains |
|---|---|---|---|
| F0 | In progress | Spatial/body twist conversion and quaternion multiplication-side conventions derived and frozen | Repository-wide scan for inconsistent historical formulas and code mappings |
| F1 | In progress | Support minima, exposed-face classification, zero-projection cases, tie identities, segment orthogonality and length independently derived | Full occurrence extraction, global four-sign-arc connectedness proof and code/test mapping |
| F2 | In progress | Pose derivative and body/spatial conversion algebra frozen; segment endpoint compatibility argument retained | Full point/segment no-slip occurrence audit, frame covariance and code mapping |
| F3 | In progress | Tie discriminator gradient, first derivative, segment tangency and C¹ transversal-junction obstruction independently derived | Full higher-order continuation conditions and complete transition classification |
| F4 | In progress | Thin-lamina inertia, generalized-inertia expression/derivative, corrected potential derivative and Euler–Lagrange equation checked independently | Homogeneous-solid inertia, general tensor reduction, endpoint asymptotics, reactions, self-stress and friction minimax |
| F5 | Conditionally verified | Continuous dissipation, local Lipschitz, quaternion invariant, linear-growth continuation and implementation force-law correspondence audited | Adversarial tests, numerical refinement, helper validation, independent solver comparison and external review |
| F6–F12 | Pending | Source records and proof order retained | All listed obligations remain open |

New audit documents:
- `F0_CONVENTION_AND_F4_THIN_LAMINA_AUDIT.md`
- `F1_F2_F3_SUPPORT_AND_SWITCHING_AUDIT.md`
- `F5_REGULARIZED_CONTACT_ODE_AUDIT.md`

The formula ledger now contains the corresponding CONV, GEO, HYB, MECH and CONT records. These are bounded verification claims, not a declaration that the complete source repository has been formula-audited.
