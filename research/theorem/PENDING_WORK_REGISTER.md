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
- Corrected the stale body-twist conversion in the active F0 thin-lamina audit; retained the old expression only as an explicit historical warning.
- Corrected a scale-dependent absolute-tolerance defect in the theorem-branch support-face classifier; scale-invariance regression passed CI.
- Added and passed a seeded rigid-world-frame covariance regression for the rolling pose derivative.
- Added and passed near-endpoint reaction compatibility/force-closure stress tests for both mass models.
- Added and passed noncommuting chronological SU(2) composition and 2π/4π central-sign regression tests.
- Added independent F4 homogeneous-solid inertia/reduced-coefficient, F6 impact, F7 Pauli/SU(2), F8 contact-axis, F9 local-connection and F12 finite-endpoint/attack audits.
- Added a reproducible frozen-source formula-candidate extraction script; the 500-path/256-blob candidate scan passed its Python 3.12 CI step.
- Completed the exact four-lobe phase assembly for the one-dimensional segment orbit and updated SEG-011/012 status.

## Pending work, ordered by dependency

| Priority | Workstream | Remaining work | Exit condition |
|---|---|---|---|
| D0 | Documentation | Freshly rewrite and reconcile active Markdown documentation outside provenance | **Complete for the 88 active Markdown files**; one authorial dedication intentionally retained unchanged (see documentation rebuild register) |
| A0 | Source audit | Frozen-source inventory covers 500 path occurrences; automated high-recall extraction verified all 500 paths and 256 distinct text blobs and emitted 15,753 line-level candidates with 5,493 exact-line fingerprints (CI artifact run `48030849683`) | Semantic deduplication; distinguish formula/claim from false positives; assign canonical IDs; map every reviewed occurrence to assumptions, derivation, tests and convention |
| F0 | Conventions | Core frame/twist/quaternion/Pauli/SU(2) modules reconciled; noncommuting chronological and 2π/4π central-sign regressions pass; 30-case F2 world-frame covariance regression passes; 69 frozen Python blobs structurally scanned; FLOW-001 baseline flow added | Complete semantic occurrence-level convention matrix across Markdown, examples, benchmarks, metadata and all call sites |
| F1 | Geometry | Core support minima, point/segment exposed-face classification, tie-segment length and instantaneous no-slip compatibility are re-derived. A scale-dependent absolute-tolerance defect in the public support classifier was corrected; regression cases cover direction scales 1e-15, 1 and 1e15. | Complete source/line/blob inventory, degenerate and boundary cases, and a uniform binary64 near-tie error bound remain open |
| F2 | Kinematics | Pose derivative, point/segment no-slip, affine interpolation and rigid-world-frame covariance re-derived; seeded 30-case rigid-world-frame covariance regression passes CI | Extend API coverage to transformed plane offsets and complete source/call-site mapping |
| F3 | Switching | First-order C1 point/segment obstruction and second-order local grazing freedom re-derived | Global continuation conditions, multi-switch paths and path-space topology remain open |
| F4 | Mechanics | Thin-lamina/solid inertia, reduced equations, reaction compatibility and minimax interval checked; 42-state/near-endpoint tests pass; ideal-real minimax gap bound and affine normal-load/speed-interval reduction (DYN-005) derived | Binary64 optimizer certificate, endpoint-uniform conditioning, compatibility gate policy and specimen-specific friction validation |
| F5 | Compliant ODE | Continuous force law, dissipation, local Lipschitz and explicit Grönwall growth estimate checked; tests cover analytic free fall, refinement, quaternion preservation, stiff reference, touching/grazing, zero friction/damping, duplicate pairs and large finite penetration/spin | Broader randomized/adversarial stiffness, friction regularization and coupled multi-contact convergence studies; theorem remains only for stated finite-site regularization |
| F6 | Impact | Contact Jacobian, Delassus matrix, Newton restitution LCP, active-set support argument and energy identity re-derived; independent randomized one-, two- and three-contact oracles, near-redundancy, rank-deficiency and finite mass/speed/tolerance sweeps pass CI | Formal backward-error/condition-number bounds and broader systematic tolerance/conditioning sweeps |
| F7 | Algebra | Pauli basis/product, SU(2) exponential, conjugation inverse and chronological product re-derived; theorem-branch tests now exercise noncommuting chronological composition and the 2π/4π central sign | Exhaustive source/call-site mapping and coupling of a pathwise lift to the rolling trajectory remain open |
| F8 | Topology | Published Kuleshov path has exact zero winding via a_y >= 7/9; the signed extended two-contact chart has a separately derived zero-turning density and exact full-cycle integral (TOP-002); conditional sample certificate API passes CI | Derive a genuine speed bound for any other physical/hybrid trajectory family before asserting its continuous winding |
| F9 | Rolling connection | Local strict point-contact chart one-form, gauge potential, curvature and rectangle holonomy independently derived and matched to direct no-slip oracle | Global continuation across support-mode changes remains outside this local audit |
| F10 | Segment orbit | Tie-orbit parameterization, first integral, elliptic period and exact four-lobe translation independently derived for one normalized prescribed-control orbit; source/code boundary now mapped explicitly | No segment-orbit integrator or pathwise SU(2) accumulator exists in active code; any implementation, spinor coupling, junction and all-occurrence checks remain open |
| H1 | Baseline theorem | Pairwise winding-1/winding-3 homotopy independently re-derived, including exact translation correction, tie-stopping regularity repair and boundary-retrace contraction | **Complete for the specified pair and stated path model**; external review and end-to-end regression remain open |
| H2 | Path-space definition | Define admissible paths, homotopies, junction regularity and endpoint maps | Precise mathematical object |
| H3 | Classification | Prove invariance and completeness or find counterexamples | Global/narrower theorem or rigorous obstruction |
| C0 | Cryptographic boundary | Frozen Alpha 168-byte quaternion encoding remains historical and invalid as a physical orientation; active theorem branch uses a 298-byte schema-v1 envelope. Domain/version separation is active; exhaustive truncation, trailing-byte, header/version mutation, signed-192-bit boundaries, type rejection and 100 seeded round trips pass CI | Coverage-guided fuzzing, additional attack-family reruns and pathwise SU(2) coupling remain open; retain cryptographic NO-GO |
| N0 | Novelty/review | Compare exact theorem with primary literature and obtain independent review | Calibrated novelty statement and reviewer record |
| P0 | Publication | Prepare manuscript and reproducibility package only after proof gates | Publication package matches accepted theorem and exact commit |

## Current theorem status

The global hybrid contact-path classification is **open**. The winding-1/winding-3 result is a restricted baseline, not a complete classification. The segment-flow reduction and one-cycle holonomy are analytic results for the stated ideal kinematic orbit; the active package implements support-face classification and instantaneous no-slip constraints, not the segment-orbit ODE or a pathwise spinor lift. No code-level hybrid continuation claim is made.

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

Core source modules were compared across all three frozen branches; seven implementation files have identical blob SHAs in Alpha, Mathematics Foundation and Cryptographic Capabilities. The spatial/body twist, scalar-first body-to-world quaternion, Pauli basis and SU(2) exponential conventions are consistent in the inspected core code. Remaining work includes exhaustive semantic occurrence scanning and call-site verification; the noncommuting chronological-composition and central-sign regressions were subsequently added and passed CI run `48025647091`.

A frozen consolidated reference Markdown file contains control characters that corrupt several TeX commands. The source snapshot is intentionally unchanged; the exact affected lines are recorded in the F0 audit note.


## F1 support-face and no-slip audit update — 2026-12-08

The exact support minima, exposed-face classification for every nonzero direction, \(r\sqrt3\) tie-segment length, signed support gap, and point/segment instantaneous no-slip conditions have been re-derived. The numerical classifier's tolerance band is distinguished from the exact mathematical tie stratum. Full occurrence extraction and a uniform tolerance-error analysis remain open.


## F2 pose kinematics and covariance update — 2026-12-08

The spatial/body twist conversion, point and segment pose derivatives, affine interpolation proof, and covariance under a fixed rigid change of world frame are re-derived. The code uses the correct spatial twist convention in the inspected rolling modules. The seeded 30-case rigid-world-frame covariance regression subsequently passed CI run `48030071801`; transformed support-plane offsets and complete call-site mapping remain open.


## F3 switching regularity update — 2026-12-08

The tie-gradient identity, discriminator derivative, necessary C1 junction condition and second-order local grazing departure have been independently re-derived. A transversal point-side limit cannot join a positive-duration segment interval with a common continuous twist. Local grazing can depart to either point side under a suitable transverse angular-control derivative. This does not prove global continuation or arbitrary multi-switch reachability.


## H1 pairwise baseline theorem update — 2026-12-08

The specified winding-1 and winding-3 loops have an independently re-derived homotopy with fixed complete pose endpoints. The proof uses a based orientation contraction, relative transversality/Morse tie crossings, a smooth reparameterization that sets the full twist to zero at every isolated tie time, point-mode translation integration, and two exact point-mode rectangle holonomies to cancel the full translation error.

H1 is closed only for this pairwise theorem. H2 path-space formalization and H3 classification including positive-duration segment-flow intervals remain open. No universal Z2 classification is claimed.


The endpoint-correction family has a boundary-path detail: at zero rectangle width, the remaining c-edge is retraced rather than pointwise constant. It has zero holonomy on the exact a=0 subchart and is contracted there, preserving contact and strict point mode. This contraction is included in the independent proof audit.


F0 correction log: the formula ledger previously wrote the body-twist linear component as R^T v_s. This is incorrect under the declared spatial-twist convention. It is corrected to v_b=R^T dot(p)=R^T(v_s+omega_s cross p), derived directly from T^{-1} dot(T). The correction and reason are recorded in CONVENTION_AUDIT_F0_2026-12-08.md.


## F4–F12 audit progress update — 2026-12-08

The following scoped results are now recorded in the formula ledger and dedicated audit notes:
- F4: homogeneous-solid elliptic inertia, fixed-mass normalization, axis permutation, reduced-inertia derivative and thin-lamina substitution checked; reaction reconstruction remains partial.
- F6: exact frictionless finite-contact LCP and kinetic-energy identity re-derived; floating-point active-set conditioning remains open.
- F7: standard Pauli/SU(2) identities and implementation conventions checked; exhaustive noncommuting call-site coverage remains open.
- F8: published one-parameter contact-axis path has exact zero winding because its normalized second component is at least (7/9); this does not constrain arbitrary hybrid paths.
- F9: local strict point-contact connection, gauge, curvature and rectangle holonomy checked; no global mode-spanning connection is claimed.
- F10: exact four-lobe phase assembly now proves the full translation vector for the normalized segment orbit; it remains a model-specific orbit result.
- F12: the bounded finite endpoint map, 128-bit fixed-point approximation error, historical 288-byte payload, active 298-byte schema-v1 envelope, domain/version checks and restricted reconstruction attacks are audited; no cryptographic security is established.

The earlier pass-1 note that the four-lobe translation remained conditional is historical and is superseded by the exact §10 proof in `INDEPENDENT_SEGMENT_STRATUM_DERIVATION_2026-12-08.md`.

**Step 1 remains INCOMPLETE.** The outstanding acceptance gates are:

- Repository-wide formula occurrence census and exact path/line/blob mapping across all 256 distinct text-eligible source blobs.
- The 168-byte quaternion defect has been retired from active theorem-branch code. The active matrix payload is now domain/version separated in a 298-byte schema-v1 envelope, and exact-symbolic JSON is separately tagged. Broad serialization fuzzing and exhaustive malformed-input tests remain open.
- The theorem-branch test suite and worked examples passed on Python 3.10–3.13 at commit `6e90e4fa64467121234bbe8e67b1ba1e3b459f3d`; the new F7 noncommuting/central-sign regression tests are awaiting their own CI result.
- Quantify F4 endpoint conditioning and minimax floating-point error; the new reduced-domain force/moment closure grid passed CI on all four supported Python versions, but is not an endpoint-uniform proof.
- F6 randomized independent-oracle and near-degeneracy tests are now present in the active theorem branch; quantify backward error/condition-number limits and perform systematic tolerance sweeps.
- F8 now has a conditional continuous-path sampling certificate API requiring an externally justified angular-speed bound; a bound for the full physical hybrid path family remains open. F10 still needs explicit source/code convention mapping. F11 tie-stopping proof still needs a line-by-line regularity audit. F4 full-domain solver/error bounds and F6 backward-error/tolerance analysis remain open, as do source/call-site/edge-case obligations.

Do not advance the theorem programme to Step 2 on the basis of these partial family audits.


## F12 source-version discrepancy — 2026-12-08

A direct comparison of the frozen commits found that Alpha contains a 168-byte quaternion endpoint, while Cryptographic-Capabilities contains a 288-byte rational rotation-matrix payload. The theorem branch has resolved the active schema policy: its root implementation uses a 298-byte schema-v1 envelope around the matrix payload. The historical source formats remain frozen and separately identified.


## F12 critical orientation finding — 2026-12-08

The Alpha-root 168-byte endpoint's quaternion is a unit quaternion but represents twice the documented Euler angle. Its test checks unit norm only. The frozen 288-byte Crypto payload's exact rotation matrix is the correct representation and has orthogonality/determinant/Euler-matrix tests. The active theorem-branch wrapper adds a domain/version header; the frozen Alpha quaternion remains unmodified historical provenance and is not treated as a physical orientation.


## Historical CI evidence update

The exact frozen commits have successful GitHub Actions runs: Alpha `26d10410c1a5a51f8ca1a58b8d2a1ba42921ed1f` (run `47795706013`), Math Foundation `f723ed17b3bcf7cd723f46123cf642fbcc4b31e7` (run `47653133962`), and Cryptographic Capabilities `482483f56dfe1ac756e8b1e6987c8b63e32e7830` (run `47812388073`). Tests and worked examples passed on Python 3.10–3.13. Extra benchmarks and endpoint experiments ran only on Python 3.12. The Alpha tests did not detect the quaternion factor-of-two defect. The theorem branch still needs its own full regression run after the source/schema decision.


## F12 spinor-lift limitation

Neither endpoint schema encodes a pathwise (SU(2)) lift: the active 298-byte schema-v1 endpoint stores only (SO(3)), while the Alpha quaternion is a factor-of-two-invalid final-Euler representation. The separate rational-quaternion word experiment is not coupled to rolling mechanics. Any future spinor-parity claim requires a continuous lift accumulated along the path and a regression that distinguishes (U) from (-U).


## Step-1 implementation correction — 2026-12-08

The active theorem-branch finite endpoint implementation now uses the rational SO(3) matrix payload inside a 298-byte schema-v1 envelope (8-byte `SABNAMFE` magic, 2-byte version, 288-byte payload). The Alpha-derived 168-byte quaternion schema is retired from active code because its orientation represented twice the declared Euler angles. Frozen Alpha provenance remains unchanged. The finite JSON and exact-symbolic JSON use separate domain/version tags.

**Still open:** semantic deduplication and review of the 15,753 candidate formula lines; remaining F4/F6 numerical solver validation; F8 continuous-path sampling certificate; F10 spinor convention/code mapping; F11 junction and homotopy review; remaining source call-site/edge-case reconciliation; broad serialization fuzzing; and independent review. Step 1 remains incomplete until these gates are evidenced.

## CI evidence update — 2026-12-08

The corrected theorem-branch commit `434920e27caae1c4dde391bf1077993fa3668f9f` passed GitHub Actions run [48024924580](https://github.com/AssayFlux/Sabnam/actions/runs/48024924580): 234 tests and all worked examples passed on Python 3.10, 3.11, 3.12 and 3.13. The Python 3.12 benchmark, rational quaternion experiment, finite endpoint collision census, SVG generation, package build and Twine checks also passed. See `THEOREM_BRANCH_CI_REPORT_2026-12-08.md`.

Closed for the current active schema: retirement of the invalid 168-byte Alpha quaternion from active code; adoption of the rational SO(3) matrix payload in a 298-byte schema-v1 envelope; finite/exact-symbolic JSON domain separation; direct orientation and serialization-boundary regressions; full-suite/worked-example CI; and Python 3.12 collision census/build/Twine checks.

Still open: semantic formula deduplication and occurrence-by-occurrence review; remaining full-domain F4 reaction/minimax and F6 impact solver validation; F8 continuous-path sampling certificate; F10 spinor/holonomy convention and code mapping; remaining source call-site/edge-case reconciliation; broad serialization fuzzing; and independent review. Step 1 remains INCOMPLETE.


## F7 regression closure update — 2026-12-08

The theorem branch now has explicit tests for the noncommuting chronological
product (U_2U_1), rejection of the reversed product, and the central signs
for (2\pi) and (4\pi) rotation-vector lifts. This closes the previously
listed F7 implementation-order test gap, but does not couple a pathwise SU(2)
lift to the rolling mechanics or close the repository-wide formula census.
The new test commit is `2f1e7319ede58d290e26d61bcf877ea22e285b04`;
GitHub Actions run `48025647091` passed on Python 3.10–3.13. The F4 reaction
closure grid is in commit `a8e046d2320e5d728eb02b06e9492e965d8f3213`;
GitHub Actions run `48026123987` passed on all four versions.


## Frozen source inventory — 2026-12-08

`FROZEN_SOURCE_BLOB_INVENTORY_2026-12-08.csv` records 500 non-GIF source
path occurrences across the three frozen commits and 256 distinct text blobs.
The inventory preserves branch, commit, path, blob SHA, extension and size.
This is the exact source-coverage index; it is not yet the formula-line
occurrence census. The latter must add line ranges, expressions, notation and
model/convention distinctions before A0 can close.


## Additional regression evidence — 2026-12-08

- F1 support classifier scale-invariance correction: commit `8fee567440881afa10756e9b145c770595925e7c`, CI `48029803341`, success.
- F2 fixed-world-frame pose/twist covariance: commit `0de5848216de43397f7b06296880f90f24e23641`, CI `48030071801`, success.
- F4 near-endpoint two-contact reaction compatibility: commit `d182868501b1f16ad75b5f9323bc13ea2cca95e6`, CI `48029622515`, success.

The successful matrix is Python 3.10–3.13. These runs do not constitute a complete formula census, analytic floating-point certificate, or proof of the global hybrid theorem.


## A0 candidate extraction update — 2026-12-08

The frozen source candidate scan is now reproducible from the committed inventory. CI run `48030849683` produced artifact `sabnam-formula-occurrence-candidates` with 500/500 inventoried paths, 256 distinct text blobs, 15,753 line candidates and 5,493 exact whitespace-normalized line fingerprints. The scan verifies each blob SHA before decoding.

A0 remains **open**: candidate detection is deliberately high-recall and includes false positives; exact-line fingerprints are not semantic formula deduplication. The next pass must review the candidate index by canonical family, merge mathematically identical occurrences without collapsing frame/sign/domain variants, and add source-to-derivation/test mappings.


## C0 versioned-schema regression update — 2026-12-08

The active finite endpoint now uses the 298-byte schema-v1 envelope and the exact-symbolic JSON endpoint has a distinct schema domain. CI run `48031514850` passed all 248 tests and worked examples on Python 3.10–3.13; Python 3.12 additionally passed the numerical benchmark, endpoint collision census, package build and Twine validation. The earlier schema-tag attempt's failure (run `48031308001`) was caused by missing constant definitions and was corrected in commit `9123350e443376d8ee10abb1ae820b38273dd9ca`.

C0 version/domain separation and current regression execution are closed for schema v1. Broad fuzzing and cryptographic security remain open/NO-GO.


## F6/F8 validation refinement — 2026-12-08

- F6: active test inspection confirms independent randomized one-, two- and three-contact LCP oracles, near-redundant contacts, rank-deficiency rejection and small-scale/tiny-speed checks. The basic adversarial-oracle gap is no longer accurately described as wholly open. Floating-point backward-error bounds and systematic tolerance sweeps remain open.
- F8: active code now provides certified_contact_axis_winding_number, which proves equality of continuous and polygonal winding conditionally when a genuine angular-speed bound and actual sample times are supplied and every interval obeys L*dt < pi/2. Deriving such a bound for all admissible hybrid trajectories remains open.


## Latest implementation checkpoint — 2026-12-08

- F8 conditional continuous-path certificate helper added to rolling.py and exported from sabnam; tests exercise a certified unit circle, insufficient sampling and invalid sample times. Follow-up CI run `48032471916` passed on Python 3.10–3.13.
- F6 test coverage corrected to reflect the active theorem-branch randomized independent oracles and degeneracy regressions; remaining work is numerical backward-error and tolerance-bound analysis, not absence of randomized tests.
- F10 source mapping clarified: active rolling.py classifies point/segment support and evaluates instantaneous no-slip kinematics; transport.py provides generic SU(2) rotation-vector increments and chronological composition. Neither module integrates the derived segment tie-orbit vector field or accumulates its continuous spinor lift. The analytical one-cycle SU(2) sign must not be presented as an implemented code observable.


## F4/F5 validation-scope reconciliation — 2026-12-08

- F4's earlier single-interior-state test description applied to frozen-source tests. The theorem branch now has the 42-state two-mass-model closure grid and near-endpoint stress tests cited in the F4 audit. Full-domain numerical error certification remains open.
- F5 already has meaningful analytic-reference regressions: free fall, a stiff linear spring with closed-form solution, fourth-order refinement, quaternion norm preservation and minimum-step failure. These are not a broad randomized adversarial study of the coupled multi-contact/frictional solver; that remains open.


## Additional Step-1 validation work — 2026-12-08

The finite endpoint schema-v1 decoder test suite was expanded with exhaustive byte-length truncation checks, trailing-byte rejection, signed-192-bit boundary round trips/overflow rejection, per-byte magic mutation, unsupported-version cases, 100 seeded randomized valid round trips, and strict constructor type rejection. This is implementation validation only; it does not close F12 cryptographic questions or prove a mechanical endpoint theorem.

A separate candidate-triage report records the distinction between source coverage, exact-line deduplication, formula extraction and semantic verification. The 15,753 line candidates must not be called 15,753 distinct formulas. Step 1 remains open until every mathematical candidate/claim has a defensible disposition and traceability record.


## F4/F6 numerical-bound and tolerance work — 2026-12-08

- F4: derived the per-instance ideal-real-arithmetic minimax objective gap after 96 ternary iterations using the Lipschitz constant \(L=\max(N_a^{-1},N_b^{-1})\): \(L|p|(2/3)^{96}/2\). This does not certify binary64 rounding and is not uniform as either normal force tends to zero.
- F6: added relative mass/speed/tolerance sweeps for the exact single-contact oracle and two increasingly near-parallel symmetric contact cases. These exercise finite conditioning regimes; they do not prove a uniform backward-error bound or validate every tolerance/condition-number combination.


## F5 edge-case and continuation-bound refinement — 2026-12-08

The continuous ODE audit now states an explicit finite-time growth estimate: finite contact arms and fixed planes give force/torque growth bounded by \(C(1+\|p\|+\|v\|+\|\omega\|)\); the gyroscopic term cancels in rotational kinetic-energy growth; and \(Y=1+\|p\|^2+\|v\|^2+\|\omega\|^2\) obeys \(\dot Y\le C_1Y\). New deterministic regressions cover exact touching with approaching normal speed, zero tangential speed, zero damping/friction, duplicate sample-plane pairs and large finite penetration/spin. These do not establish uniform solver accuracy or extend the theorem beyond the finite-site regularized ODE.


## AST extraction and baseline-flow inventory update — 2026-12-08

- Added an AST-based second pass over all 157 frozen Python path occurrences (69 distinct blobs). CI run `48036262914` passed with zero Python parse/decode errors and emitted 12,832 expression nodes / 3,734 exact source-expression fingerprints. These are high-recall code candidates, not formula counts.
- Added `FLOW-001` to the ledger for the standard complex-plane flow \(\dot z=i\omega z\), \(z(t)=z_0e^{i\omega t}\), inverse and modulus invariant, mapped to its source and five tests.
- The AST pass does not close semantic deduplication or mathematical proof review; candidate lines and AST expressions overlap and must be reconciled, not summed.


- Corrected stale contradictory F0 audit wording: the noncommuting/central-sign and world-frame covariance regressions have passed CI; the audit now distinguishes those test results from proof and keeps exhaustive semantic occurrence mapping open.


## Current gate reconciliation — authoritative status after the latest audit

This section and the dependency table above supersede stale "pending" wording in earlier dated checkpoint notes. Those notes are retained as an audit trail, not as the current state.

- **Gate A is still open.** The frozen inventory is 500 path occurrences / 256 text blobs. Line extraction produced 15,753 candidates / 5,493 exact-line fingerprints. The second-pass AST census covered 157 Python path occurrences / 69 blobs and produced 12,832 AST nodes / 3,734 exact expression fingerprints. Neither index is semantic formula deduplication. The 99 distinct Markdown source-path/blob pairs with candidate lines have not all been individually reconciled to canonical IDs.
- **Gate B is partially closed by family.** F0–F12 audits contain independent derivations for scoped results, but unresolved numerical conditioning, trajectory-specific winding bounds, pathwise SU(2) coupling, global mode continuation and full path-space classification remain explicit. Standard baseline FLOW-001 is now recorded and correctly marked non-novel.
- **Gate C is partially closed.** Current CI has passed the new F5 edge-case, F6 tolerance/near-parallel, F12 serialization-boundary and AST-census tests. The active implementation does not contain the analytic F10 segment-orbit integrator or pathwise spinor accumulator.
- **Gate D is closed only for the restricted H1 pairwise theorem.** H2/H3 and global hybrid classification remain open. Internal proof review is not external specialist review.
- **Gate E is not closed.** The ledger, audit notes, candidate indexes and test evidence still need occurrence-level reconciliation and a final contradiction/staleness sweep.

Therefore Step 1 remains **INCOMPLETE**. Step 2 and Step 3 have not started.


## DYN-005 / TOP-002 formula-family reconciliation — 2026-12-08

A full read of the frozen reduced-Lagrangian source uncovered two scoped formula families that were implemented/tested but not separately indexed in the earlier family ledger:
- DYN-005: affine endpoint normal loads \(N_i=GA_i(\chi)+u^2B_i(\chi)\) and the resulting unilateral arc-speed interval for the extended two-contact branch;
- TOP-002: the signed extended-chart contact-axis turning density and its exact zero integral over one \(2\pi\) cycle.

Both are now derived and mapped in the F4/F8 audits and ledger. The zero integral is analytically evaluated; the active trapezoidal test is only regression evidence. Neither result extends to arbitrary hybrid paths.


## CONTACT-001 / IMP-002 / CONN-004 source-formula reconciliation — 2026-12-08

A full review of the frozen hybrid-contact/coupling source and preliminary manuscript identified three scoped mathematical results/limitations now assigned canonical IDs:
- CONTACT-001: conditional non-positive contact power under persistent contact and maximum-dissipation Coulomb traction;
- IMP-002: single frictionless normal restitution energy loss, separate in scope from the simultaneous multi-contact IMP-001 LCP;
- CONN-004: geometry/contact data alone do not select a unique internal SU(2) connection on a fixed principal bundle.

The independent proofs and limitations are in `INTERNAL_CONNECTION_AND_CONTACT_POWER_AUDIT_2026-12-08.md`. The audit explicitly separates the F9 translational rolling connection from any internal SU(2) gauge connection. No physical internal connection has been selected or implemented.


## Markdown mathematical-expression extraction — 2026-12-08

The new CI parser `scripts/markdown_math_census.py` processed all 275 frozen Markdown path occurrences (151 distinct Markdown blobs) and emitted 5,348 delimited math spans / 1,540 exact whitespace-normalized fingerprints. It reported zero unclosed display delimiters and zero control characters inside extracted math spans. The heuristic relation/operator subset contains 3,663 spans / 1,213 exact fingerprints. These are not formula counts; un-delimited mathematical prose and semantic equivalence remain open.


## LIFT-001 / LIFT-002 source-formula reconciliation — 2026-12-08

The continuous SU(2) path-lifting theorem and the unrestricted fixed-plane contact-pose topology are now recorded as standard results. \(\mathcal C_n\cong SO(3)\times\mathbb R^2\) gives \(\pi_1(\mathcal C_n)=\mathbb Z_2\), but this is not a classification of the no-slip constrained hybrid path space. The old frozen wording that the full constrained class is exactly \(\mathbb Z_2\) is superseded; only the specified winding-1/winding-3 pairwise homotopy is proved in the active theorem branch.


## ALG-005 / CONN-005 / CONN-006 / INV-001 / INV-002 reconciliation — 2026-12-08

The M1–M5 frozen resolution has been fully routed into the active internal-connection audit. It contributes:
- ALG-005: endpoint-factorized adjoint transport cannot retain closed-path history for the declared observable;
- CONN-005: conditional global well-posedness, unitarity and continuous dependence for a specified SU(2) connection along a prescribed regular path;
- CONN-006: curvature/small-loop holonomy criterion and a nonphysical existence example;
- INV-001/002: standard unitary-conjugation invariants and general co-moving trace/norm derivative identities.

These are standard conditional mathematical results. The physical connection-selection question remains open; no candidate connection is added to production code.


## Gate A — occurrence-level reconciliation status (2026-12-08)

The unified 33,933-row extractor index is generated and CI-verified (run `48043428052`), but it is a review queue, not a completed formula inventory. Hierarchical Markdown routing reduced unrouted delimited-math spans to 670 / 5,348. The line and Python AST passes still contain 6,201 and 5,966 unrouted rows. All rows remain explicitly unreviewed pending formula/non-formula disposition and semantic deduplication. Gate A is therefore **OPEN**; do not advance to Gate B as if inventory closure had been achieved.


## Gate A — updated unified route checkpoint (2026-12-08)

The latest CI run `48044089353` passed on the Python 3.10–3.13 matrix and generated the unified 33,933-row occurrence index. Heuristic family routing now covers 11,472/15,753 line rows, 10,667/12,832 Python AST rows and 4,710/5,348 Markdown-math spans. The remaining unrouted counts are 4,281, 2,165 and 638 respectively. All rows remain `UNREVIEWED`; the router does not assign canonical IDs or semantic equivalence. Gate A remains **OPEN**.


## Gate A — expanded source coverage and review queue (2026-12-08)

CI run `48046043184` succeeded on Python 3.10–3.13. The pipeline now accounts for all 500 frozen branch/path inventory rows and preserves 33,933 candidate extractor rows. It groups overlapping candidates into 7,226 source-location groups, and has a 1,540-expression unique Markdown review register. Markdown family routing has zero unhinted spans, but all 1,540 unique expressions and all 7,226 source-location groups remain unreviewed; 128 source-path occurrences have no extractor candidates and 2,029 source-location groups have no family hint. Line-level and Python-AST unhinted candidate rows remain 3,354 and 2,165. These are review queues, not formula classifications. Gate A is **OPEN**.


## Gate A — detector correction follow-up (2026-12-08)

The line-level TeX command detector was corrected after a frozen-source audit found a missed command boundary (backslash-times followed immediately by digits). CI run 48047441091 passed on Python 3.10–3.13. The refreshed census has 34,081 unified candidate rows, 7,317 overlapping source-location groups, 373/500 source-path occurrences with candidates, 127 without candidates, and 1,540 unique delimited Markdown expressions. Zero Markdown expressions remain unrouted. These are still candidate/review queues: every source-location group and no-candidate path requires disposition, and canonical IDs/semantic deduplication are not complete. Gate A remains **OPEN**.


## CRY-007 / NUM-001 — schema-quarantined attacks and adverse numerical observation

- **CRY-006:** the fixed-alphabet DP formal-state bound is independently re-derived for a fixed finite rational alphabet and the implemented coordinate-setting transition model. It is not uniform in alphabet size, does not decide real arctangent identities and is not a security theorem.
- **CRY-007:** Step 2, Step 3, Step 7 and Step 8 measured attack results use the retired 168-byte seven-integer quaternion endpoint. Rerun the state-aware DP census, scaling, generic preimage and reconstruction-scaling experiments against the active 298-byte versioned matrix endpoint. Keep historical collision/multiplicity and 88/88 reconstruction results quarantined.
- **NUM-001:** recover or reproduce the reported 4.6313% relative error for a rotated SPD inertia family at condition number \(10^8\). The available report omits the underlying matrices, error metric, solver configuration and raw artifact; do not claim the ill-conditioned numerical issue is resolved.
