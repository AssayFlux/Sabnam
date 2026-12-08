# Theorem programme — pending work register

**Branch:** `Publication/Novel-Theorem/v0.1.2`  
**Updated:** 2026-12-08  
**Governance:** one working branch; no PRs; source branches read-only

## Completed in the current documentation/source audit

- Re-enumerated all four live branch refs and pinned the three source branches to their frozen SHAs.
- Confirmed the two publication provenance snapshots match all 367 original file blobs exactly.
- Confirmed all 135 Alpha source paths remain present; the only changed Alpha-path blob is the theorem-branch root README.
- Rewrote core theorem-branch governance and navigation documents.
- Reconciled the restricted pairwise homotopy, segment-flow chronology, reduced-potential correction, mass-model distinction, finite-endpoint correction and cryptographic NO-GO boundary.

## Pending work, ordered by dependency

| Priority | Workstream | Remaining work | Exit condition |
|---|---|---|---|
| D0 | Documentation | Freshly rewrite and reconcile active Markdown documentation outside provenance | **Complete for the 88 active Markdown files**; one authorial dedication intentionally retained unchanged (see documentation rebuild register) |
| A0 | Source audit | Extract all mathematical claims/formulas from 135 Alpha, 127 math-publication and 240 crypto-publication files | Complete path/line/blob-level occurrence inventory |
| F0 | Conventions | Core frame/twist/quaternion/Pauli/SU(2) modules have been reconciled; scan remaining docs, examples, benchmarks, tests, metadata and call sites | Complete occurrence-level convention matrix, all exceptions and noncommuting composition checks |
| F1 | Geometry | Core support minima, point/segment exposed-face classification, tie-segment length and instantaneous no-slip compatibility are re-derived; scan remaining geometry occurrences and quantify tolerance behavior | Complete source/line/blob inventory, degenerate and boundary cases, and numerical tolerance error analysis |
| F2 | Kinematics | Pose derivative, point/segment no-slip, affine interpolation and rigid-world-frame covariance re-derived | Add direct property-based covariance tests and complete code/call-site mapping |
| F3 | Switching | First-order C1 point/segment obstruction and second-order local grazing freedom re-derived | Global continuation conditions, multi-switch paths and path-space topology remain open |
| F4 | Mechanics | Independently derive both mass models, reduced Lagrangians, endpoint asymptotics, reactions and friction minimax | Separate complete audits for each physical idealization |
| F5 | Compliant ODE | Verify force law, dissipation, local Lipschitz, growth and code correspondence | Proof for exact finite-site regularized vector field only |
| F6 | Impact | Derive contact Jacobian, effective mass, restitution LCP and degeneracy rules | Correct finite frictionless solver scope |
| F7 | Algebra | Verify Pauli products, SU(2) lift, propagator, inverse and endpoint factorization | Exact convention/code reconciliation |
| F8 | Topology | Define degree domain and prove homotopy invariance; audit sampling limitations | Continuous-map proof separated from numerical estimator |
| F9 | Rolling connection | Independently derive the local translational one-form, curvature and rectangular holonomy | Independent calculation agrees or correction recorded |
| F10 | Segment orbit | Complete four-lobe translation symmetry/phase proof; audit spinor convention and implementation; map all occurrences and edge cases | Exact full-cycle derivation, independent implementation agreement and complete source mapping |
| H1 | Baseline theorem | Pairwise winding-1/winding-3 homotopy independently re-derived, including exact translation correction, tie-stopping regularity repair and boundary-retrace contraction | **Complete for the specified pair and stated path model**; external review and end-to-end regression remain open |
| H2 | Path-space definition | Define admissible paths, homotopies, junction regularity and endpoint maps | Precise mathematical object |
| H3 | Classification | Prove invariance and completeness or find counterexamples | Global/narrower theorem or rigorous obstruction |
| C0 | Cryptographic boundary | Reconcile corrected finite encodings and all attack records | No unsupported security claim; historical results properly scoped |
| N0 | Novelty/review | Compare exact theorem with primary literature and obtain independent review | Calibrated novelty statement and reviewer record |
| P0 | Publication | Prepare manuscript and reproducibility package only after proof gates | Publication package matches accepted theorem and exact commit |

## Current theorem status

The global hybrid contact-path classification is **open**. The winding-1/winding-3 result is a restricted baseline, not a complete classification. The segment-flow reduction is a derived model-specific result, but all its holonomy and junction implications still require independent verification in this branch.

## Working rule

A document, test, numerical match or source-branch assertion does not close a mathematical proof obligation. Preserve corrections and failed approaches in the record.


## Pass-1 segment derivation update — 2026-12-08

The first independent segment-stratum derivation is now recorded in INDEPENDENT_SEGMENT_STRATUM_DERIVATION_2026-12-08.md.

Closed in this pass for the stated ideal kinematic model:
- tie-set parameterization and four-arc closure;
- segment vector orthogonality and constant length;
- scalar-flow reduction and quartic first integral;
- normalized elliptic period with parameter convention;
- horizontal-lift angular-rate identity.

Partially advanced, not closed:
- the standard equal-area spherical holonomy argument gives the \(SO(3)\) identity and \(SU(2)\) lift \(-I\), subject to convention/code reconciliation;
- the projected translation one-form and one paired positive-lobe integral are independently derived;
- the full four-lobe phase/symmetry assembly and exact full-cycle vector remain conditional;
- radius scaling and repeated-circuit claims still need complete endpoint/frame and concatenation checks.

No global hybrid theorem is proved by this pass. The formula census remains incomplete, and all other formula families remain open unless explicitly marked otherwise in the ledger.


## F0 core convention audit update — 2026-12-08

Core source modules were compared across all three frozen branches; seven implementation files have identical blob SHAs in Alpha, Mathematics Foundation and Cryptographic Capabilities. The spatial/body twist, scalar-first body-to-world quaternion, Pauli basis and SU(2) exponential conventions are consistent in the inspected core code. Remaining work includes exhaustive occurrence scanning, a noncommuting chronological-composition test, and call-site verification.

A frozen consolidated reference Markdown file contains control characters that corrupt several TeX commands. The source snapshot is intentionally unchanged; the exact affected lines are recorded in the F0 audit note.


## F1 support-face and no-slip audit update — 2026-12-08

The exact support minima, exposed-face classification for every nonzero direction, \(r\sqrt3\) tie-segment length, signed support gap, and point/segment instantaneous no-slip conditions have been re-derived. The numerical classifier's tolerance band is distinguished from the exact mathematical tie stratum. Full occurrence extraction and a uniform tolerance-error analysis remain open.


## F2 pose kinematics and covariance update — 2026-12-08

The spatial/body twist conversion, point and segment pose derivatives, affine interpolation proof, and covariance under a fixed rigid change of world frame are re-derived. The code uses the correct spatial twist convention in the inspected rolling modules. Direct tests of the full \(SE(3)\) adjoint transformation and arbitrary-frame covariance remain a recommended implementation gate.


## F3 switching regularity update — 2026-12-08

The tie-gradient identity, discriminator derivative, necessary C1 junction condition and second-order local grazing departure have been independently re-derived. A transversal point-side limit cannot join a positive-duration segment interval with a common continuous twist. Local grazing can depart to either point side under a suitable transverse angular-control derivative. This does not prove global continuation or arbitrary multi-switch reachability.


## H1 pairwise baseline theorem update — 2026-12-08

The specified winding-1 and winding-3 loops have an independently re-derived homotopy with fixed complete pose endpoints. The proof uses a based orientation contraction, relative transversality/Morse tie crossings, a smooth reparameterization that sets the full twist to zero at every isolated tie time, point-mode translation integration, and two exact point-mode rectangle holonomies to cancel the full translation error.

H1 is closed only for this pairwise theorem. H2 path-space formalization and H3 classification including positive-duration segment-flow intervals remain open. No universal Z2 classification is claimed.


The endpoint-correction family has a boundary-path detail: at zero rectangle width, the remaining c-edge is retraced rather than pointwise constant. It has zero holonomy on the exact a=0 subchart and is contracted there, preserving contact and strict point mode. This contraction is included in the independent proof audit.


F0 correction log: the formula ledger previously wrote the body-twist linear component as R^T v_s. This is incorrect under the declared spatial-twist convention. It is corrected to v_b=R^T dot(p)=R^T(v_s+omega_s cross p), derived directly from T^{-1} dot(T). The correction and reason are recorded in CONVENTION_AUDIT_F0_2026-12-08.md.
