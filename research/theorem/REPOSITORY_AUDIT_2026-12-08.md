# Repository-Wide Mathematical Audit — 2026-12-08

**Repository:** `AssayFlux/Sabnam`  
**Audit target:** all three pre-existing source branches, with the new theorem branch as the controlled destination  
**Audit type:** structural inventory + targeted mathematical source review + proof-programme design  
**Status:** first-pass audit complete; exhaustive formula-by-formula verification is NOT yet complete  
**No PR / no source-branch mutation:** maintained

## 1. Frozen source snapshots

| Branch | Exact head reviewed | Tracked files | Markdown | Python |
|---|---|---:|---:|---:|
| `Alpha` | `26d10410c1a5a51f8ca1a58b8d2a1ba42921ed1f` | 135 | 69 | 50 |
| `Publication/Mathmatics-Foundation/v0.1.0` | `f723ed17b3bcf7cd723f46123cf642fbcc4b31e7` | 127 | 66 | 42 |
| `Publication/Cryptographic-Capabilities/v0.1.1` | `482483f56dfe1ac756e8b1e6987c8b63e32e7830` | 240 | 140 | 65 |
| `Publication/Theorem/v0.1.2` (destination at audit start) | `92b0ec26b9a942544b13253eeadf100b7db78984` | 135 inherited + provenance + branch docs | — | — |

Counts are tracked-file counts, not formula counts. The source snapshots overlap substantially; do not add these counts and call the sum unique source files. The theorem branch already preserves the two publication snapshots under `provenance/`.

## 2. What was actually inspected

The first pass inspected the current mathematical proof audit and claim register, consolidated mathematical reference, contact-closure derivation, rolling-connection derivation, reduced-Lagrangian work, regularized-contact well-posedness record, Stage 2 global path model, pairwise hybrid homotopy proof, segment-stratum orbit and translation-holonomy derivations, independent rolling-connection verification, key implementation modules, and relevant tests.

Key inspected sources include:
- Alpha: `research/MATHEMATICAL_PROOF_AUDIT.md`, `research/PROOF_AND_CLAIM_REGISTER_v0.1.0.md`, `research/SABNAM_COMPLETE_MATHEMATICAL_REFERENCE.md`, `research/MATHEMATICAL_FOUNDATION_CONTACT_CLOSURE.md`, `research/MECHANICS_DERIVED_ROLLING_CONNECTION_ALPHA.md`, `research/SABNAM_OLOID_REDUCED_LAGRANGIAN.md`, `research/REGULARIZED_CONTACT_MODEL_AND_WELLPOSEDNESS.md`, `src/sabnam/rolling.py`, `src/sabnam/rolling_holonomy.py`, `src/sabnam/geometry.py`, `src/sabnam/dynamics.py`, `src/sabnam/rolling_path_words.py`, and their constraint/topology tests.
- Mathematical publication: `paper/SABNAM_Vancouver_Manuscript.md` and the published proof/claim register.
- Cryptographic publication: `research/FOUNDATION_STATUS_AND_DOCUMENT_CONTROL.md`, `research/STAGE_2_GLOBAL_CONTACT_PATH_MODEL.md`, `research/FULL_HYBRID_CONSTRAINED_HOMOTOPY_CLASSIFICATION.md`, `research/HYBRID_SEGMENT_STRATUM_ORBIT_AUDIT.md`, `research/HYBRID_SEGMENT_TRANSLATION_HOLONOMY_AUDIT.md`, `research/INDEPENDENT_ROLLING_CONNECTION_VERIFICATION_2026-12-07.md`, `research/ORIENTATION_ENDPOINT_CORRECTION_AND_REVALIDATION.md`, and relevant implementation/tests.

This was not a full manual transcription of every displayed equation in every Markdown file, every code expression, every generated figure, or every historical duplicate. It was not a fresh execution of the full test suite, a proof-assistant run, or external peer review. Those are explicitly scheduled below.

## 3. Important reconciliation: a restricted theorem already exists

The earlier v0.1.0 mathematical publication correctly states that no generally novel theorem had passed its review at that publication snapshot. The later v0.1.1 research record contains a positive, more recent result:

**Existing restricted result:** the specified strict point-mode loops with fibre winding 1 and 3 are homotopic through admissible piecewise-(C^1) hybrid contact paths while their complete (SE(3)) endpoint remains fixed, under the Stage 2 prescribed-control path model.

Its hypotheses include:
- continuous pose and piecewise-(C^1) paths;
- no-slip on every open mode interval;
- isolated transversal point-branch switches are allowed;
- a one-sided translational-velocity corner is allowed at such a switch;
- no pose reset at the switch.

Its exclusions include:
- no positive-duration segment-flow interval in the constructed homotopy;
- no globally (C^1) twist-continuity theorem;
- no force-driven or frictional reachability theorem;
- no classification of all admissible hybrid paths.

The proof is recorded in the v0.1.1 file `research/FULL_HYBRID_CONSTRAINED_HOMOTOPY_CLASSIFICATION.md`. This is the correct baseline to preserve and independently re-audit. It must not be replaced by a broader claim. The theorem branch's original plan must therefore be read as a programme to extend and classify the remaining path classes, not as though no related theorem exists.

## 4. Initial mathematical status map

The following is a first-pass status map, not the final formula ledger.

| Family | Existing content | Initial status / audit boundary |
|---|---|---|
| Oloid convex geometry | Convex-hull support values, point/segment exposed-face classification, tie condition, segment length `r√3` | Model-scoped derivations/propositions; constant segment length is known prior art, not novel. Recheck sign conventions, zero projected-radius cases, and all radius scalings. |
| Pose and no-slip kinematics | `SE(3)` pose, spatial twist, point-contact translation, segment compatibility `ω×d=0` | Basic kinematic identities; verify body/world frame conventions and signs against every implementation. |
| Contact state and hybrid modes | Support gap, discriminator `Δ`, point/segment strata, transition semantics | Prescribed-control kinematic model; do not infer force laws, impacts, Zeno exclusion, or arbitrary reachability. |
| Local rolling connection | Local one-form, gauge decomposition, curvature, rectangular holonomy | Independently re-derived on a declared chart; not a global connection across all support strata. External review remains open. |
| Segment-stratum orbit | Tie-curve parameterization, first integral `(dy/dτ)^2=2−7y²−4y⁴`, elliptic-integral period | Exact derivation is recorded; independently recheck each sign arc, parameter convention for `K), and endpoint/period logic. |
| Segment translational holonomy | Weighted line integral and exact one-cycle vector | Exact result is recorded in v0.1.1; audit its angular-rate identity, four-lobe symmetry, frame convention, and consistency with the stated magnitude. |
| Spinor lift | Continuous `SU(2)` lift and cycle sign `−I` | Standard covering/parallel-transport mathematics applied to the model; verify orientation and representation conventions. Not a new algebraic structure. |
| Pairwise hybrid homotopy | Winding-1/winding-3 endpoint-preserving construction | Existing restricted theorem; re-audit transversality, piecewise regularity, (L^1) continuity, correction-loop chart bounds, and endpoint closure. |
| Reduced mechanics | Thin-lamina and homogeneous-solid Lagrangians | Distinct mass distributions and inertia tensors; independently derive each. Never mix their equations or parameter domains. |
| Contact reactions | Normal reactions and friction-demand diagnostics | Branch/model-specific; verify force balance, sign conventions, unilateral admissibility and boundary cases. |
| Regularized compliant ODE | Finite-site penalty/contact vector field, dissipation and global existence/uniqueness | The theorem is only for the declared finite-site regularized ODE with positive-definite inertia and stated regularization assumptions. Not exact rigid Coulomb contact. |
| Impact model | Finite frictionless complementarity/LCP impact map | Finite implementation and selection convention; no universal existence/uniqueness or frictional impact theorem established. |
| Algebra and transport | Pauli algebra, `SU(2)` transport, conjugation, reversibility | Established mathematics; verify implementation and exact assumptions, but do not claim these structures as novel. |
| Winding | Contact-axis winding integral/degree | Standard degree theorem under closed, continuous, nondegenerate, fixed-plane hypotheses; discrete unwrapping is only a numerical estimator. |
| Cryptographic candidate | Finite encodings and attack campaigns | Existing candidate is NO-GO on documented tested families; this is not a universal impossibility theorem. Preserve negative results and do not revive security claims without a new formal problem and independent cryptanalysis. |

## 5. Priority issues to reconcile

1. **Publication chronology:** distinguish the v0.1.0 published foundation from later v0.1.1 results. A later theorem must not be retroactively attributed to the earlier publication.
2. **Theorem scope:** the existing winding-1/winding-3 theorem is pairwise and endpoint-preserving under isolated transversal point-to-point switches. It is not a complete classification theorem.
3. **Segment intervals:** positive-duration segment flow has its own tangent constraint and tie-stratum dynamics. It cannot be inserted into the pairwise proof without proving transition compatibility and regularity.
4. **Connection scope:** the local point-contact connection and its curvature are chart-specific. The segment-stratum connection is a separate object derived from the segment constraint. A global connection cannot be assumed.
5. **Holonomy conventions:** reconcile body/world frames, support normal, traversal orientation, radius scaling, and phase choice before comparing vectors.
6. **Mechanical model separation:** thin-lamina, homogeneous-solid, prescribed-wrench, finite-site compliant, and frictionless impact models answer different questions.
7. **Evidence labels:** tests, benchmarks, CI, and numerical agreement are not proofs; internal derivation is not external review.
8. **Security claims:** preserve the NO-GO record. A mechanics/topology theorem does not imply cryptographic hardness.

## 6. Audit conclusion

The repository contains a substantial body of explicit, model-scoped mathematics and a later restricted hybrid homotopy theorem. The main theorem opportunity is not to repackage standard (SE(3)), (SU(2)), oloid geometry, or the known contact-segment length. It is to determine whether the admissible hybrid path space—including positive-duration segment-flow arcs and carefully specified transitions—admits a stronger complete classification or whether a counterexample forces a narrower result.

No formula is certified by this first-pass report merely because an earlier document calls it proved. Every formula must pass the formula-level workflow in `FORMULA_VERIFICATION_MASTER_PLAN.md` and receive a row in `FORMULA_LEDGER.md`.


## 7. Branch rename addendum (2026-12-08)

The destination branch was renamed from `Publication/Theorem/v0.1.2` to `Publication/Novel-Theorem/v0.1.2`. The current branch head at the time of this addendum is `093e37513c3734c76b6d438743ee4d7f83c8f5f1`. This is a ref-name change only; the commit history and archived source snapshots are unchanged. The original destination name in the frozen snapshot table above records the name used when that audit was first assembled. The active destination is now `Publication/Novel-Theorem/v0.1.2`.
